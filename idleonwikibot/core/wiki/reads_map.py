"""Which pages a change can reach: what each data page read while it was built.

Each data page is built inside a recorder (``repos.reads``), which notes the
repositories it asked for, the sections it read itself and the code facts it
used. A repository records its own asks the same way, so a page's reads are
followed through its repositories to the sections and facts underneath.

**The map is traced, not declared.** A subject that reads something new is
recorded the next time it builds; nothing is listed by hand and nothing can be
forgotten.

**A page is left alone only when nothing it depends on changed.** That is: none
of its repositories, sections or facts changed between the two builds, its own
module and the repository modules it reads are byte-identical to the ones the map
was recorded with, and neither the shared page-writing code nor the overrides
changed. Anything else rebuilds the page, and a map recorded for other code than
the checkout's rebuilds every page rather than trust it.

**A page that read a fact the build lacks is refused** (:func:`broken_facts`),
naming the fact: it would be built with nulls where the fact's values go.
"""

from __future__ import annotations

import hashlib
import importlib
import inspect
import json
import re
import sys
from collections.abc import Collection, Iterable, Mapping
from dataclasses import dataclass, field
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.repos._core.reads import Reads

#: Beside a build's data pages (``write_local``).
MAP_FILE = "_reads.json"

#: The file's shape; bumped when it changes.
FORMAT = 1

#: Files of ``core/wiki`` that decide nothing about a page's rows; every other file
#: there is part of the shared page-writing code whose change rebuilds every page.
NOT_PAGE_CODE = frozenset(
    ["client", "files", "files_client", "ledger", "upload", "update_checks", "update_plan", "handover", "sandbox", "sandbox_client", "sandbox_write", "maintenance", "help_check", "help_index", "card_check", "changes", "scrape", "errors", "settle", "reads_map", "module_layout", "draft_guess", "draft_schema", "draft_source", "subject_draft", "parse", "template"]
)


def files_digest(files: Iterable[Path]) -> str:
    """One hash of these files' text, line endings ignored, in path order."""
    whole = hashlib.sha1()
    for path in sorted(files):
        whole.update(path.name.encode())
        whole.update(path.read_bytes().replace(b"\r\n", b"\n"))
    return whole.hexdigest()[:16]


def _py_under(root: Path) -> list[Path]:
    return [one for one in root.rglob("*.py") if "__pycache__" not in one.parts]


def framework_hash() -> str:
    """The shared page-writing code: ``core/wiki`` outside the sending side, the models and the shared subject helpers (``subjects/_core``)."""
    wiki = [one for one in (paths.PACKAGE_ROOT / "core" / "wiki").glob("*.py") if one.stem not in NOT_PAGE_CODE]
    others = _py_under(paths.PACKAGE_ROOT / "models") + _py_under(paths.PACKAGE_ROOT / "subjects" / "_core")
    return files_digest(wiki + others)


def overrides_hash() -> str:
    """Everything under ``overrides/``, which decides names, notes and rules for any page."""
    return files_digest([one for one in paths.OVERRIDES_DIR.rglob("*") if one.is_file()])


def _module_file(module_name: str) -> Path | None:
    """The file a module is loaded from, or None when it cannot be imported or has none."""
    try:
        module = sys.modules.get(module_name) or importlib.import_module(module_name)
    except ImportError:
        return None
    file = getattr(module, "__file__", None)
    return Path(file) if file else None


def module_hash(module_name: str) -> str:
    """The code of one subject or repository module: its file, or its package's files."""
    path = _module_file(module_name)
    if path is None:
        return ""
    return files_digest(_py_under(path.parent) if path.name == "__init__.py" else [path])


def subject_hash(module_name: str) -> str:
    """The code a subject's page is built by: its module and the modules beside it in its folder
    (the helpers it keeps there), or its package's files when the subject is a package."""
    path = _module_file(module_name)
    if path is None or path.name == "__init__.py":
        return module_hash(module_name) if path else ""
    return files_digest(sorted(path.parent.glob("*.py")))


@dataclass
class ReadsMap:
    """What each page and repository read, with the code it was recorded against."""

    framework: str = ""
    overrides: str = ""
    #: A page's title to the subject module it was built by (its own module, not its folder).
    modules: dict[str, str] = field(default_factory=dict)
    #: A module's name to its hash, for the subjects' modules and the repositories' alike.
    hashes: dict[str, str] = field(default_factory=dict)
    pages: dict[str, Reads] = field(default_factory=dict)
    repositories: dict[str, Reads] = field(default_factory=dict)
    #: A repository's name to the module that defines it.
    repository_modules: dict[str, str] = field(default_factory=dict)
    #: A page's title to the hash of its rows the last time they were seen equal to the live page's.
    synced: dict[str, str] = field(default_factory=dict)

    def closure(self, title: str) -> Reads:
        """Everything a page depends on: its own asks and those of every repository beneath it."""
        direct = self.pages.get(title, Reads())
        found = Reads(set(direct.repositories), set(direct.sections), dict(direct.facts))
        queue = list(direct.repositories)
        while queue:
            below = self.repositories.get(queue.pop())
            if below is None:
                continue
            found.sections |= below.sections
            for fact, there in below.facts.items():
                found.facts[fact] = found.facts.get(fact, True) and there
            for one in below.repositories - found.repositories:
                found.repositories.add(one)
                queue.append(one)
        return found

    def as_json(self) -> dict[str, object]:
        return {
            "format": FORMAT,
            "framework": self.framework,
            "overrides": self.overrides,
            "modules": dict(sorted(self.modules.items())),
            "hashes": dict(sorted(self.hashes.items())),
            "repository_modules": dict(sorted(self.repository_modules.items())),
            "synced": dict(sorted(self.synced.items())),
            "pages": {k: v.as_json() for k, v in sorted(self.pages.items())},
            "repositories": {k: v.as_json() for k, v in sorted(self.repositories.items())},
        }

    @classmethod
    def from_json(cls, data: Mapping[str, object]) -> ReadsMap:
        def reads(of: object) -> dict[str, Reads]:
            if not isinstance(of, dict):
                return {}
            return {str(k): Reads.from_json(v) for k, v in of.items() if isinstance(v, dict)}

        def strings(of: object) -> dict[str, str]:
            return {str(k): str(v) for k, v in of.items()} if isinstance(of, dict) else {}

        return cls(
            framework=str(data.get("framework", "")),
            overrides=str(data.get("overrides", "")),
            modules=strings(data.get("modules")),
            hashes=strings(data.get("hashes")),
            pages=reads(data.get("pages")),
            repositories=reads(data.get("repositories")),
            repository_modules=strings(data.get("repository_modules")),
            synced=strings(data.get("synced")),
        )

    def merged(self, newer: ReadsMap) -> ReadsMap:
        """This map with the pages ``newer`` rebuilt replaced; the rest stay as recorded."""
        return ReadsMap(
            newer.framework,
            newer.overrides,
            {**self.modules, **newer.modules},
            {**self.hashes, **newer.hashes},
            {**self.pages, **newer.pages},
            {**self.repositories, **newer.repositories},
            {**self.repository_modules, **newer.repository_modules},
            {k: v for k, v in {**self.synced, **newer.synced}.items() if k not in newer.pages or k in newer.synced},
        )


def record_code(map_: ReadsMap, title: str, build: object, repository_classes: Mapping[str, type]) -> None:
    """Note the code that built a page and the modules of the repositories it touched."""
    module = getattr(build, "__module__", "")
    map_.modules[title] = module
    map_.hashes[module] = subject_hash(module)
    for name, cls in repository_classes.items():
        map_.repository_modules[name] = cls.__module__
        map_.hashes[cls.__module__] = module_hash(cls.__module__)


def save(map_: ReadsMap, folder: Path) -> Path:
    path = folder / MAP_FILE
    path.write_text(json.dumps(map_.as_json(), indent=1) + "\n", encoding="utf-8", newline="\n")
    return path


def load(folder: Path) -> ReadsMap | None:
    """The map recorded in ``folder``, or None when there is none or it is of another shape."""
    path = folder / MAP_FILE
    if not path.is_file():
        return None
    data = json.loads(path.read_text(encoding="utf-8"))
    return ReadsMap.from_json(data) if data.get("format") == FORMAT else None


@dataclass(frozen=True)
class Changed:
    """What differs between the two builds, from the update report and the sections."""

    repositories: frozenset[str]
    facts: frozenset[str]
    sections: frozenset[str] = frozenset()


def stale_everywhere(map_: ReadsMap) -> str | None:
    """Why no page can be left alone: the shared code or the overrides differ from the recorded ones."""
    if map_.framework != framework_hash():
        return "the shared page-writing code differs from the code the reads were recorded with"
    if map_.overrides != overrides_hash():
        return "the overrides differ from the ones the reads were recorded with"
    return None


def must_build(map_: ReadsMap, titles: Collection[str], changed: Changed) -> dict[str, str]:
    """The pages to build, each with the reason, out of ``titles``.

    A page missing from the map is built; so is one whose own module, or a repository
    module it reads, differs from the recorded hash.
    """
    why: dict[str, str] = {}
    for title in sorted(titles):
        if title not in map_.pages:
            why[title] = "not in the recorded reads"
            continue
        if title not in map_.synced:
            why[title] = "never confirmed equal to the live page"
            continue
        reason = _reason(map_, title, map_.closure(title), changed)
        if reason:
            why[title] = reason
    return why


def _reason(map_: ReadsMap, title: str, deep: Reads, changed: Changed) -> str:
    unit = map_.modules.get(title, "")
    if unit and map_.hashes.get(unit) != subject_hash(unit):
        return f"its own code ({unit.rsplit('.', 1)[-1]}) changed"
    for name in sorted(deep.repositories):
        owner = map_.repository_modules.get(name, "")
        if owner and map_.hashes.get(owner) != module_hash(owner):
            return f"{name}'s code changed"
    hit = sorted(deep.repositories & changed.repositories)
    if hit:
        more = f" and {len(hit) - 1} more" if len(hit) > 1 else ""
        return f"reads {hit[0]}{more} (changed)"
    fact = sorted(set(deep.facts) & changed.facts)
    if fact:
        return f"reads the fact {fact[0]} (changed)"
    section = sorted(deep.sections & changed.sections)
    if section:
        return f"reads the section {section[0]} (changed)"
    return ""


def broken_facts(reads: Reads) -> list[str]:
    """The facts a page read that the build holds no record of."""
    return sorted(name for name, found in reads.facts.items() if not found)


_TITLE = re.compile(r'title="(Module:[^"]+/data\.json)"')


def builder_title(build: object) -> str | None:
    """The page a builder function writes, from the literal in its module (None when it has none)."""
    module = sys.modules.get(getattr(build, "__module__", ""))
    if module is None:
        return None
    try:
        found = _TITLE.findall(inspect.getsource(module))
    except OSError:
        return None
    return found[0] if len(found) == 1 else None
