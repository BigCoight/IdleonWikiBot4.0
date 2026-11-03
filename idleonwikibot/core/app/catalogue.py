"""The data catalogue: one entry per repository, read from the declarations.

Nothing here is written by hand. An entry's name, category, source stamp,
sections, model fields and files come from the repository class; the wiki code
that reads it is found by scanning the wiki's Python for the class name or, for
a repository a fact publishes, for the declaration's name; the rules and
handlers that read it are the ones whose sections or table columns name one of
its sections. Its health is its row count in each exported build.

A repository added under ``repos/`` or published by a fact is in the catalogue
with the next build of the app, with no entry to write.
"""

from __future__ import annotations

import contextlib
import inspect
import json
import re
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from functools import cache
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.core.export.find_index import INDEX_FILE
from idleonwikibot.core.store import generated_files
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.places import folder_of
from idleonwikibot.repos._core.published import OneRowFacts
from idleonwikibot.repos._core.registry import all_repositories

#: Where the wiki's Python lives; a file here that names a repository reads it.
WIKI_SOURCES = ("subjects", "core/wiki", "core/tools")

_WORD = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
_CAMEL = re.compile(r"[A-Z]+(?![a-z])|[A-Z]?[a-z]+|\d+")


@dataclass(frozen=True, slots=True)
class Field:
    """One field of a repository's row model."""

    name: str
    type: str


@dataclass(slots=True)
class Entry:
    """One repository, as the catalogue shows it."""

    name: str
    category: str
    source: str
    about: str
    description: str
    sections: list[str]
    fields: list[Field]
    files: list[str]
    #: Wiki Python files that name the repository, or the fact it publishes.
    wiki: list[str] = field(default_factory=list)
    #: The declaration a published repository is read through, if it is one.
    declared_as: str | None = None
    #: The fact a published repository is read through, for its view on the code.
    fact: str | None = None

    @property
    def readers(self) -> int:
        return len(self.wiki)


@dataclass(frozen=True, slots=True)
class Health:
    """A repository's rows in one build; None where the build has none."""

    label: str
    rows: int | None


def _relative(path: str | None) -> str | None:
    if path is None:
        return None
    try:
        return Path(path).resolve().relative_to(paths.REPO_ROOT).as_posix()
    except ValueError:
        return None


def _files_of(cls: type[AnyRepository]) -> list[str]:
    found: list[str] = []
    modules = [cls.__module__]
    with contextlib.suppress(Exception):  # a repository with no resolvable model has no model file
        modules.append(cls.model_class().__module__)
    for name in modules:
        module = sys.modules.get(name)
        relative = _relative(getattr(module, "__file__", None))
        if relative and relative not in found:
            found.append(relative)
    return found


def _fields_of(cls: type[AnyRepository]) -> list[Field]:
    try:
        model = cls.model_class()
    except Exception:  # noqa: BLE001 - see `_files_of`
        return []
    return [
        Field(name, getattr(info.annotation, "__name__", str(info.annotation)).replace("typing.", ""))
        for name, info in model.model_fields.items()
    ]


def _sections_of(cls: type[AnyRepository]) -> list[str]:
    if cls.section_prefix is not None:
        return [f"{cls.section_prefix}*"]
    return list(cls.sections)


def _wiki_identifiers(root: Path) -> dict[str, set[str]]:
    """``wiki file -> every identifier it uses``."""
    found: dict[str, set[str]] = {}
    for base in WIKI_SOURCES:
        for path in sorted((root / base).rglob("*.py")):
            relative = path.relative_to(root).as_posix()
            found[relative] = set(_WORD.findall(path.read_text(encoding="utf-8")))
    return found


def _declarations() -> dict[str, str]:
    """``a fact's repository's name -> the name its module imports the fact by``."""
    named: dict[str, str] = {}
    for cls in all_repositories():
        if issubclass(cls, OneRowFacts):
            module = sys.modules[cls.__module__]
            named[cls.__name__] = next(name for name, value in vars(module).items() if value is cls.source_fact)
    return named


@cache
def entries() -> dict[str, Entry]:
    """Every repository, by class name."""
    declared = _declarations()
    facts = {cls.__name__: cls.source_fact.name for cls in all_repositories() if issubclass(cls, OneRowFacts)}
    identifiers = _wiki_identifiers(paths.REPO_ROOT / "idleonwikibot")
    found: dict[str, Entry] = {}
    for cls in all_repositories():
        name = cls.__name__
        description = inspect.getdoc(cls) or ""
        about = description.split("\n\n", 1)[0].replace("\n", " ")
        words = {name} | ({declared[name]} if name in declared else set())
        found[name] = Entry(
            name=name,
            category=folder_of(cls),
            source=cls.data_source(),
            about=about,
            description=description,
            sections=_sections_of(cls),
            fields=_fields_of(cls),
            files=_files_of(cls),
            wiki=[file for file, used in identifiers.items() if words & used],
            declared_as=declared.get(name),
            fact=facts.get(name),
        )
    return found


def words(name: str) -> list[str]:
    """``StatBonusRepo`` as ``["stat", "bonus", "repo"]``."""
    return [word.lower() for word in _CAMEL.findall(name)]


def search(query: str) -> list[Entry]:
    """The repositories a query names, best first.

    A repository ranks by where the query is found -- every word a word of its
    name, then in its name, then in its description -- and, within a rank, by how
    many wiki files read it, then by the shorter name. Nothing else is a signal.
    """
    wanted = [word.lower() for word in query.split() if word]
    if not wanted:
        return sorted(entries().values(), key=lambda entry: entry.name)
    ranked: list[tuple[int, int, int, Entry]] = []
    for entry in entries().values():
        in_name = words(entry.name)
        lowered = entry.name.lower()
        text = entry.description.lower()
        if all(word in in_name for word in wanted):
            tier = 3
        elif all(word in lowered for word in wanted):
            tier = 2
        elif all(word in text or word in lowered for word in wanted):
            tier = 1
        else:
            continue
        ranked.append((tier, entry.readers, -len(entry.name), entry))
    ranked.sort(key=lambda item: (-item[0], -item[1], -item[2], item[3].name))
    return [item[3] for item in ranked]


def counts(exported: Path, label: str) -> dict[str, int]:
    """``repository -> rows`` for one build: from its index, else counted."""
    index = generated_files.place(exported / label / INDEX_FILE)
    if index.is_file():
        import sqlite3

        db = sqlite3.connect(f"file:{index.as_posix()}?mode=ro", uri=True)
        try:
            return dict(db.execute("SELECT name, rows FROM repo"))
        finally:
            db.close()
    found: dict[str, int] = {}
    for path in generated_files.json_files(exported / label / "repo", recursive=True):
        found[path.stem] = len(json.loads(generated_files.read_bytes(path)))
    return found


@cache
def _counts_cached(exported: Path, label: str, stamp: float) -> dict[str, int]:
    return counts(exported, label)


def builds(exported: Path) -> list[str]:
    """The builds with an export, by directory name; ``latest`` is a copy of one."""
    if not exported.is_dir():
        return []
    return sorted(
        path.name
        for path in paths.listing(exported)
        if path.name != "latest" and (path / "repo").is_dir()
    )


def health(exported: Path, name: str) -> list[Health]:
    """One repository's row count in every exported build."""
    found = []
    for label in builds(exported):
        stamp = generated_files.place(exported / label / "repo").stat().st_mtime
        rows = _counts_cached(exported, label, stamp)
        found.append(Health(label, rows.get(name)))
    return found


def reading_rules(exported: Path, label: str, entry: Entry) -> dict[str, list[str]]:
    """The rules and handlers of one build that read this repository's sections.

    Returns:
        ``{"rules": [...], "handlers": [...]}``; a file the build lacks gives
        an empty list, and ``"handlers"`` carries each handler with the
        columns it reads (``Section[column]``).
    """
    from idleonwikibot.core.app.crossref import sections_of
    from idleonwikibot.core.logic.rules import RuleRecord

    wanted = {section.removesuffix("*") for section in entry.sections}
    prefixes = [section.removesuffix("*") for section in entry.sections if section.endswith("*")]

    def mine(section: str) -> bool:
        return section in wanted or any(section.startswith(prefix) for prefix in prefixes)

    found: dict[str, list[str]] = {"rules": [], "handlers": []}
    logic = exported / label / "logic"
    rules = logic / "_rules.json"
    if generated_files.exists(rules):
        everything = frozenset(wanted)
        for rule, payload in json.loads(generated_files.read_bytes(rules)).items():
            record = RuleRecord.from_json(payload)
            if any(mine(section) for section in sections_of(record, everything)):
                found["rules"].append(rule)
    handlers = logic / "_handlers.json"
    if generated_files.exists(handlers):
        for handler, payload in json.loads(generated_files.read_bytes(handlers)).items():
            reads = [table for table in payload.get("tables", []) if mine(table.split("[", 1)[0])]
            if reads:
                found["handlers"].append(f"{handler}: {', '.join(reads)}")
    return found


def by_category() -> dict[str, list[Entry]]:
    grouped: dict[str, list[Entry]] = defaultdict(list)
    for entry in entries().values():
        grouped[entry.category].append(entry)
    return dict(sorted(grouped.items()))
