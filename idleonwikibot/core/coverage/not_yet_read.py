"""The two lists of what a build holds that the bot does not read, and what is new.

**"Not yet read: tables"** has three parts: sections no repository reads;
columns the game's handlers read in a section a repository reads, where no
repository reads that column; and columns a repository exports under a name
nothing the game does settles (``asked=True``). **"Not yet read: code"** lists
literal data written into rules and handlers that no fact reads, as the
structures :mod:`core.coverage.structures` finds.

Both are written once per build, as ``not_yet_read.json`` beside the export,
because building them takes the bundle's parse, a facts pass and a build of
every repository: minutes, which a page cannot spend per request.

**Every entry says whether it is new in this build**, against the capture before
it in build order: a section the previous build did not ship, a column no
handler of the previous build read, a structure in a rule or handler the
previous build did not have or wrote differently. Where the previous build's
handlers were never exported, a handler cannot be compared and its entries are
not marked new; :attr:`NotYetRead.compared` says which comparisons were made.
"""

from __future__ import annotations

import json
import re
from collections import defaultdict
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot.core.coverage.changed_unread import between
from idleonwikibot.core.coverage.column_reads import ColumnReads, record_reads
from idleonwikibot.core.coverage.fact_reads import trace_facts
from idleonwikibot.core.coverage.not_data import listed
from idleonwikibot.core.coverage.structures import Structure, find_structures
from idleonwikibot.core.logic.handlers import (
    HANDLERS_FILE,
    find_handlers,
    load_handlers,
    ruled_blocks,
)
from idleonwikibot.core.logic.report import Decipherer
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.models._core.plain_values import Shipped
from idleonwikibot.models._core.rule_branches import RuleBranches
from idleonwikibot.repos._core.declared_sections import value_of
from idleonwikibot.repos._core.version import Version

#: Written beside a build's export, read by the app's two pages and the report.
NOT_YET_READ_FILE = "not_yet_read.json"

#: How the rules are written in the logic export.
RULES_FILE = "_rules.json"

#: A rule's read of a shipped table, as the rendered formula spells it.
_TABLE_READ = re.compile(r"CustomLists\.([A-Za-z0-9_]+)")

#: A handler's read of a column, ``Section[*][5]``.
_COLUMN_READ = re.compile(r"^([A-Za-z0-9_]+)((?:\[[^\]]*\])+)$")


@dataclass(frozen=True, slots=True)
class UnreadSection:
    """A section no repository reads."""

    name: str
    rows: int
    #: The row width, where every row has the same one.
    width: int | None
    #: Handlers and rules that read it, by name.
    handlers: list[str]
    rules: list[str]
    new: bool


@dataclass(frozen=True, slots=True)
class UnreadColumn:
    """A column the game reads in a section that repositories read, but not this column."""

    section: str
    #: ``IslandInfobox[*][5]``: the rows above, then the column.
    spelling: str
    depth: int
    index: int
    rows: int
    handlers: list[str]
    #: The repositories that read the section.
    repositories: list[str]
    new: bool


@dataclass(frozen=True, slots=True)
class UnnamedColumn:
    """An exported column whose name nothing the game does settles."""

    repository: str
    model: str
    field: str
    index: int | None
    rows: int
    sections: list[str]
    new: bool


@dataclass(frozen=True, slots=True)
class CodeEntry:
    """Literal data in the game's code that no fact reads."""

    kind: str
    literals: int
    sample: str
    #: Where it is written: ``rule`` or ``handler`` names, one or more when the
    #: same structure is written in several bodies.
    rules: list[str]
    handlers: list[str]
    new: bool


@dataclass
class NotYetRead:
    """Both lists for one build."""

    label: str
    #: The build compared against for "new", or None for the earliest capture.
    previous: str | None
    #: Which comparisons were made: ``sections``, ``columns``, ``rules``,
    #: ``handlers``. One absent means its entries are never marked new.
    compared: list[str] = field(default_factory=list)
    sections: list[UnreadSection] = field(default_factory=list)
    columns: list[UnreadColumn] = field(default_factory=list)
    unnamed: list[UnnamedColumn] = field(default_factory=list)
    code: list[CodeEntry] = field(default_factory=list)
    #: Structures found and set aside: read by a fact, or screen positions.
    read_by_facts: int = 0
    positions: int = 0
    #: Sections and code entries ``overrides/names/not_data.toml`` sets aside.
    not_data: int = 0
    #: Facts that refused while being traced.
    refused: dict[str, str] = field(default_factory=dict)
    #: Repositories that raised while their reads were recorded.
    failed: dict[str, str] = field(default_factory=dict)
    #: Entries of the sections repositories read whose raw value differs from the previous build's,
    #: each to its readers: what the update report sorts into read and unread. Not read back.
    changed: dict[str, list[str]] = field(default_factory=dict)

    def to_json(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_json(cls, payload: dict[str, Any]) -> NotYetRead:
        return cls(
            label=payload["label"],
            previous=payload.get("previous"),
            compared=list(payload.get("compared", [])),
            sections=[UnreadSection(**one) for one in payload.get("sections", [])],
            columns=[UnreadColumn(**one) for one in payload.get("columns", [])],
            unnamed=[UnnamedColumn(**one) for one in payload.get("unnamed", [])],
            code=[CodeEntry(**one) for one in payload.get("code", [])],
            read_by_facts=int(payload.get("read_by_facts", 0)),
            positions=int(payload.get("positions", 0)),
            not_data=int(payload.get("not_data", 0)),
            refused=dict(payload.get("refused", {})),
            failed=dict(payload.get("failed", {})),
        )


@dataclass(frozen=True, slots=True)
class _Previous:
    """What the build before this one shipped, as far as it can be known."""

    label: str | None
    sections: set[str] | None
    rules: dict[str, str] | None
    handlers: dict[str, str] | None

    @property
    def columns(self) -> set[tuple[str, int, int]] | None:
        return None if self.handlers is None else self._columns

    _columns: set[tuple[str, int, int]] = field(default_factory=set)


def gather(
    label: str,
    archive: Archive,
    sections_root: Path,
    exported_root: Path,
    decipherer: Decipherer,
    workers: int | None = 1,
) -> NotYetRead:
    """Both lists for ``label``, compared against the build before it.

    Args:
        decipherer: This build's, holding its bundle's parse and rule branches.
        workers: Processes building repositories and tracing facts; ``1`` does
            all of it here, ``None`` as many as cores and memory allow.

    Raises:
        FileNotFoundError: If this build's handlers or rules were never
            exported, naming the command that writes them.
    """
    version = Version(label, sections_root)
    handlers = _formulas_and_tables(load_handlers(label, exported_root))
    rules = _rules(exported_root / label / "logic" / RULES_FILE)
    previous = _previous(label, archive, exported_root)
    reads = record_reads(label, sections_root, workers)
    result = NotYetRead(label=label, previous=previous.label, failed=reads.failed)
    held = {"sections": previous.sections, "columns": previous.columns, "rules": previous.rules, "handlers": previous.handlers}
    result.compared = [name for name, one in held.items() if one is not None]
    result.changed = between(previous.label, version, reads)
    result.sections = _unread_sections(version, reads, handlers, rules, previous)
    kept = [one for one in result.sections if not listed().section(one.name)]
    result.not_data = len(result.sections) - len(kept)
    result.sections = kept
    result.columns = _unread_columns(version, reads, handlers, previous)
    result.unnamed = _unnamed_columns(version, reads, previous)
    _code(result, decipherer, version, rules, handlers, previous, workers)
    return result


def write(result: NotYetRead, exported_root: Path) -> Path:
    """Write ``result`` beside its build's export."""
    path = exported_root / result.label / NOT_YET_READ_FILE
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(result.to_json(), indent=1, ensure_ascii=False)
    path.write_text(f"{text}\n", encoding="utf-8")
    return path


def load(label: str, exported_root: Path) -> NotYetRead:
    """The lists written for ``label``.

    Raises:
        FileNotFoundError: If they were never written, with the command that
            writes them.
    """
    path = exported_root / label / NOT_YET_READ_FILE
    if not generated_files.exists(path):
        raise FileNotFoundError(
            f"No {NOT_YET_READ_FILE} for {label}. It is written by `update`, or by:\n"
            f"    python -m idleonwikibot not-yet-read --version {label}"
        )
    return NotYetRead.from_json(json.loads(generated_files.read_bytes(path)))


# ----------------------------------------------------------------------
# tables
# ----------------------------------------------------------------------


@dataclass(frozen=True, slots=True)
class _Handler:
    formula: str
    tables: list[str]


def _formulas_and_tables(records: dict[str, Any]) -> dict[str, _Handler]:
    return {name: _Handler(one.formula, list(one.tables)) for name, one in records.items()}


def _rules(path: Path) -> dict[str, str]:
    if not generated_files.exists(path):
        raise FileNotFoundError(
            f"No {path}. It is written by:\n"
            f"    python -m idleonwikibot logic --version {path.parent.parent.name} --markdown"
        )
    raw: dict[str, Any] = json.loads(generated_files.read_bytes(path))
    return {name: str(one["formula"]) for name, one in raw.items()}


def _parsed(spelling: str) -> tuple[str, int, int] | None:
    """``Section[*][5]`` as ``(section, depth, index)``; None for a computed column."""
    found = _COLUMN_READ.match(spelling)
    if found is None:
        return None
    indexes = re.findall(r"\[([^\]]*)\]", found.group(2))
    if not indexes[-1].isdigit():
        return None
    return found.group(1), len(indexes) - 1, int(indexes[-1])


def _column_readers(handlers: dict[str, _Handler]) -> dict[tuple[str, int, int], list[str]]:
    found: dict[tuple[str, int, int], set[str]] = defaultdict(set)
    for name, handler in handlers.items():
        for spelling in handler.tables:
            column = _parsed(spelling)
            if column is not None:
                found[column].add(name)
    return {column: sorted(names) for column, names in found.items()}


def _section_readers(handlers: dict[str, _Handler]) -> dict[str, list[str]]:
    found: dict[str, set[str]] = defaultdict(set)
    for name, handler in handlers.items():
        for spelling in handler.tables:
            found[spelling.split("[", 1)[0]].add(name)
    return {section: sorted(names) for section, names in found.items()}


def _rule_readers(rules: dict[str, str]) -> dict[str, list[str]]:
    found: dict[str, set[str]] = defaultdict(set)
    for name, formula in rules.items():
        for section in _TABLE_READ.findall(formula):
            found[section].add(name)
    return {section: sorted(names) for section, names in found.items()}


def _shape(version: Version, name: str) -> tuple[int, int | None]:
    """A section's row count, and its width where every row shares one."""
    data = value_of(version, Shipped, name).values
    rows = list(data.values()) if isinstance(data, dict) else data
    if not isinstance(rows, list):
        return 1, None
    widths = {len(row) for row in rows if isinstance(row, list)}
    width = next(iter(widths)) if len(widths) == 1 and all(isinstance(r, list) for r in rows) else None
    return len(rows), width


def _unread_sections(
    version: Version,
    reads: ColumnReads,
    handlers: dict[str, _Handler],
    rules: dict[str, str],
    previous: _Previous,
) -> list[UnreadSection]:
    declared = _declared(version)
    by_handler = _section_readers(handlers)
    by_rule = _rule_readers(rules)
    found = []
    for name in version.available_sections():
        if name in declared or name in reads.sections():
            continue
        rows, width = _shape(version, name)
        found.append(
            UnreadSection(
                name=name,
                rows=rows,
                width=width,
                handlers=by_handler.get(name, []),
                rules=by_rule.get(name, []),
                new=previous.sections is not None and name not in previous.sections,
            )
        )
    # The tables the game reads most first: that is where a reader of the page
    # finds data that shows on a screen.
    return sorted(found, key=lambda one: (-(len(one.handlers) + len(one.rules)), one.name))


def _declared(version: Version) -> set[str]:
    """Every section of this build some repository declares, prefixes expanded."""
    from idleonwikibot.repos._core.registry import all_repositories

    found: set[str] = set()
    prefixes: list[str] = []
    for repo in all_repositories():
        found.update(repo.sections)
        prefix = getattr(repo, "section_prefix", None)
        if prefix:
            prefixes.append(str(prefix))
    found.update(
        name for name in version.available_sections() if name.startswith(tuple(prefixes))
    )
    return found


def _unread_columns(
    version: Version,
    reads: ColumnReads,
    handlers: dict[str, _Handler],
    previous: _Previous,
) -> list[UnreadColumn]:
    found = []
    held = reads.sections()
    for (section, depth, index), names in sorted(_column_readers(handlers).items()):
        if section not in held or reads.reads_column(section, depth, index):
            continue
        rows, _ = _shape(version, section)
        new_section = previous.sections is not None and section not in previous.sections
        new_column = previous.columns is not None and (section, depth, index) not in previous.columns
        found.append(
            UnreadColumn(
                section=section,
                spelling=section + "[*]" * depth + f"[{index}]",
                depth=depth,
                index=index,
                rows=rows,
                handlers=names,
                repositories=reads.readers(section),
                new=new_section or new_column,
            )
        )
    return sorted(found, key=lambda one: (-len(one.handlers), one.spelling))


def _unnamed_columns(
    version: Version, reads: ColumnReads, previous: _Previous
) -> list[UnnamedColumn]:
    from idleonwikibot.models._core.columns import ASKED_KEY, COLUMN_KEY
    from idleonwikibot.repos._core.registry import all_repositories

    found = []
    for repo_class in all_repositories():
        model = repo_class.model_class()
        for name, info in model.model_fields.items():
            extra = info.json_schema_extra
            if not isinstance(extra, dict) or not extra.get(ASKED_KEY):
                continue
            index = extra.get(COLUMN_KEY)
            sections = list(repo_class.sections)
            found.append(
                UnnamedColumn(
                    repository=repo_class.__name__,
                    model=model.__name__,
                    field=name,
                    index=index if isinstance(index, int) else None,
                    rows=reads.rows.get(repo_class.__name__, 0),
                    sections=sections,
                    new=previous.sections is not None
                    and any(one not in previous.sections for one in sections),
                )
            )
    return found


# ----------------------------------------------------------------------
# code
# ----------------------------------------------------------------------


@dataclass
class _Found:
    structure: Structure
    rules: set[str] = field(default_factory=set)
    handlers: set[str] = field(default_factory=set)
    new: bool = False


def _code(
    result: NotYetRead,
    decipherer: Decipherer,
    version: Version,
    rules: dict[str, str],
    handlers: dict[str, _Handler],
    previous: _Previous,
    workers: int | None = 1,
) -> None:
    traced = trace_facts(decipherer.source, workers=workers, tree=decipherer.tree)
    result.refused = traced.refused
    ruled = _ruled_branches(version)
    bodies: list[tuple[str, str, Any]] = [
        ("rule", f"{branch.function}.{branch.key}", branch.body)
        for branches in decipherer.functions.values()
        for branch in branches
    ]
    bodies += [
        ("handler", one.name, one.body)
        for one in find_handlers(decipherer.tree, decipherer.source, ruled_blocks(decipherer))
    ]
    kept: dict[tuple[str, str], _Found] = {}
    for kind, name, body in bodies:
        if kind == "rule" and name in ruled:
            continue
        for structure in find_structures(body, decipherer.source, kind == "handler", kind == "rule"):
            if structure.positions:
                result.positions += 1
                continue
            if traced.reader_of(list(structure.spans), decipherer.source) is not None:
                result.read_by_facts += 1
                continue
            if listed().entry(structure.kind, structure.sample):
                result.not_data += 1
                continue
            text = decipherer.source[structure.start : structure.end]
            key = (structure.kind, " ".join(text.decode("utf-8", "replace").split()))
            entry = kept.setdefault(key, _Found(structure))
            (entry.rules if kind == "rule" else entry.handlers).add(name)
            entry.new = entry.new or _changed(kind, name, rules, handlers, previous)
    result.code = sorted(
        (
            CodeEntry(
                kind=one.structure.kind,
                literals=one.structure.literals,
                sample=one.structure.sample,
                rules=sorted(one.rules),
                handlers=sorted(one.handlers),
                new=one.new,
            )
            for one in kept.values()
        ),
        key=lambda one: (-one.literals, one.kind, one.sample),
    )


def _ruled_branches(version: Version) -> set[str]:
    """The rule branches a ``Rules`` fact holds, as ``Block.key``."""
    found: set[str] = set()
    for record in version.fact_records().values():
        if isinstance(record, dict) and "block" in record and "rules" in record:
            found |= {f"{record['block']}.{key}" for key in RuleBranches.from_entry(record).rules}
    return found


def _changed(
    kind: str,
    name: str,
    rules: dict[str, str],
    handlers: dict[str, _Handler],
    previous: _Previous,
) -> bool:
    if kind == "rule":
        return previous.rules is not None and previous.rules.get(name) != rules.get(name)
    if previous.handlers is None:
        return False
    held = handlers.get(name)
    return held is None or previous.handlers.get(name) != held.formula


# ----------------------------------------------------------------------
# the previous build
# ----------------------------------------------------------------------


def _previous(label: str, archive: Archive, exported_root: Path) -> _Previous:
    """What the capture before ``label`` in build order shipped."""
    order = [entry.label for entry in archive.in_build_order()]
    if label not in order or order.index(label) == 0:
        return _Previous(None, None, None, None)
    before = order[order.index(label) - 1]
    archived = archive.by_label(before)
    try:
        sections: set[str] | None = set(archived.manifest().extracted_sections())
    except MissingArtefact:
        sections = None
    try:
        rules: dict[str, str] | None = {name: one.formula for name, one in archived.rules().records.items()}
    except MissingArtefact:
        rules = None
    handlers: dict[str, str] | None = None
    columns: set[tuple[str, int, int]] = set()
    if generated_files.exists(exported_root / before / "logic" / HANDLERS_FILE):
        records = load_handlers(before, exported_root)
        handlers = {name: one.formula for name, one in records.items()}
        columns = set(_column_readers(_formulas_and_tables(records)))
    return _Previous(before, sections, rules, handlers, columns)
