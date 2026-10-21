"""Builds cut for the tests: what one test module reads of a build, kept with it.

A test that asserts a build's exact values reads them from a **cut**, never from
a build folder: `tests/fixtures/builds/<module>/<label>/` holds the sections
the module reads, the code facts among them trimmed to the facts it asks for,
and the build's manifest. The module asks for it with the ``cut`` fixture and
names no build; the folder says which build it was cut from.

A cut is written by running the module against a real build with
``--cut-fixtures`` (``pytest tests/test_x.py -n0 --cut-fixtures``): every read
the module makes through the ``extracted`` fixture is recorded and written when
the run ends. Cutting again is a deliberate act, after which the module's
assertions are checked against the build the cut now holds. What every build
must satisfy is not a cut's job: those are invariant tests over the newest
build and over the facts' histories.
"""

from __future__ import annotations

import gzip
import json
from collections.abc import Iterator
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot.core.extract.errors import SectionNotFound
from idleonwikibot.core.extract.fact_history import HISTORY_ROOT as HISTORY
from idleonwikibot.core.extract.fact_history import load
from idleonwikibot.core.extract.facts import FACTS_SECTION
from idleonwikibot.repos.version import Version

#: Every cut: one folder per build, shared by the modules that read it, and
#: which builds each module reads.
FIXTURES = Path(__file__).resolve().parent / "fixtures" / "builds"
MODULES = FIXTURES / "modules.json"

#: The manifest every cut carries whole: the update report reads refusals from it.
MANIFEST = "_manifest"
#: The build's section names, where a module listed them (a repository that
#: reads every section with a prefix): a list, not the sections.
AVAILABLE = "_available"


class _Facts(dict[str, Any]):
    """The code facts section, recording which facts are asked for by name."""

    def __init__(self, held: dict[str, Any], asked: Reads) -> None:
        super().__init__(held)
        self._asked = asked

    def get(self, key: str, default: Any = None) -> Any:
        self._asked.facts.add(key)
        return super().get(key, default)

    def __getitem__(self, key: str) -> Any:
        self._asked.facts.add(key)
        return super().__getitem__(key)

    def __contains__(self, key: object) -> bool:
        if isinstance(key, str):
            self._asked.facts.add(key)
        return super().__contains__(key)

    def _whole(self) -> None:
        self._asked.every_fact = True

    def __iter__(self) -> Iterator[str]:
        self._whole()
        return super().__iter__()

    def keys(self) -> Any:
        self._whole()
        return super().keys()

    def values(self) -> Any:
        self._whole()
        return super().values()

    def items(self) -> Any:
        self._whole()
        return super().items()


@dataclass
class Reads:
    """What the modules of a run read of one build."""

    sections: set[str] = field(default_factory=set)
    facts: set[str] = field(default_factory=set)
    every_fact: bool = False
    #: Set where a module listed the build's sections.
    listed: bool = False


@dataclass
class Recorder:
    """What each build was read for, and by which modules, while ``--cut-fixtures`` runs."""

    module: str = ""
    reads: dict[str, Reads] = field(default_factory=dict)
    modules: dict[str, set[str]] = field(default_factory=dict)

    def of(self, label: str) -> Reads:
        self.modules.setdefault(self.module, set()).add(label)
        return self.reads.setdefault(label, Reads())


#: The recorder of a cutting run, or None.
RECORDER: Recorder | None = None


class RecordingVersion(Version):
    """A build that records what the running module reads of it."""

    def _reads(self) -> Reads | None:
        return RECORDER.of(self.version) if RECORDER is not None else None

    def section(self, name: str) -> Any:
        reads = self._reads()
        value = super().section(name)
        if reads is None:
            return value
        reads.sections.add(name)
        if name == FACTS_SECTION and isinstance(value, dict):
            return _Facts(value, reads)
        return value

    def has_section(self, name: str) -> bool:
        reads = self._reads()
        held = super().has_section(name)
        if reads is not None and held:
            reads.sections.add(name)
        return held

    def available_sections(self) -> list[str]:
        reads = self._reads()
        if reads is not None:
            reads.listed = True
        return super().available_sections()


def _write(path: Path, value: Any) -> None:
    path.write_bytes(gzip.compress(json.dumps(value, ensure_ascii=False, sort_keys=True).encode(), mtime=0))


def _read(path: Path) -> Any:
    return json.loads(gzip.decompress(path.read_bytes()))


def write(recorder: Recorder, sections_root: Path) -> list[Path]:
    """Add what the run read to each build's cut, and the modules' builds; the cuts written.

    A cut only grows: a section or fact another module needs is never dropped.
    """
    written = []
    for label, reads in sorted(recorder.reads.items()):
        source, target = sections_root / label, FIXTURES / label
        target.mkdir(parents=True, exist_ok=True)
        if reads.listed:
            _write(target / f"{AVAILABLE}.json.gz", Version(label, sections_root).available_sections())
        for name in sorted(reads.sections | {MANIFEST}):
            held = source / f"{name}.json"
            if not held.is_file():
                continue
            value = json.loads(held.read_text(encoding="utf-8"))
            kept = target / f"{name}.json.gz"
            if name == FACTS_SECTION:
                value = _facts(label, value)
                if not reads.every_fact:
                    before = _read(kept) if kept.is_file() else {}
                    value = {one: value[one] for one in sorted(reads.facts | set(before)) if one in value}
            _write(kept, value)
        written.append(target)
    held = json.loads(MODULES.read_text(encoding="utf-8")) if MODULES.is_file() else {}
    held.update({module: sorted(labels) for module, labels in recorder.modules.items()})
    MODULES.write_text(json.dumps(dict(sorted(held.items())), indent=1) + "\n", encoding="utf-8")
    return written


def _facts(label: str, extracted: dict[str, Any]) -> dict[str, Any]:
    """The build's code facts as this checkout's declarations read them: each
    fact's history (``facts-history``) where it holds the build, the extraction
    otherwise. A cut then holds what the code under test reads, not what an
    older checkout extracted."""
    facts = dict(extracted)
    for name in sorted(set(facts) | {path.stem for path in HISTORY.glob("*.json")}):
        history = load(name)
        if history is None:
            continue
        read = next((one for one in history.builds if one.label == label), None)
        if read is None:
            continue
        if read.value is None:
            facts.pop(name, None)
        else:
            facts[name] = history.values[read.value]
    return facts


class CutVersion(Version):
    """A build's cut: its sections gzipped, and its section names where a module listed them."""

    def section(self, name: str) -> Any:
        if name not in self._cache:
            path = self.directory / f"{name}.json.gz"
            if not path.is_file():
                raise SectionNotFound(name, self.version)
            self._cache[name] = _read(path)
        return self._cache[name]

    def has_section(self, name: str) -> bool:
        return (self.directory / f"{name}.json.gz").is_file()

    def available_sections(self) -> list[str]:
        listed = self.directory / f"{AVAILABLE}.json.gz"
        if listed.is_file():
            return list(_read(listed))
        return sorted(path.name.removesuffix(".json.gz") for path in self.directory.glob("[!_]*.json.gz"))

    def manifest(self) -> dict[str, Any]:
        held: dict[str, Any] = self.section(MANIFEST)
        return held


def cut(module: str, nth: int | str | None = None) -> Version:
    """The build ``module`` reads, cut; where it reads several, the ``nth`` in
    build order (0 the oldest, -1 the newest), or the one a row of data names
    (an event's edition): never a number written in the test.

    Raises:
        LookupError: If the module has no cut, or several and ``nth`` is not given.
    """
    held = json.loads(MODULES.read_text(encoding="utf-8")).get(module, []) if MODULES.is_file() else []
    if not held:
        raise LookupError(f"{module} reads no cut: run it with --cut-fixtures against a build")
    if nth is None and len(held) != 1:
        raise LookupError(f"{module} reads cuts of {len(held)} builds: say which, oldest 0")
    if isinstance(nth, str):
        if nth not in held:
            raise LookupError(f"{module} reads no cut of {nth}: cut it with --cut-fixtures")
        return CutVersion(nth, FIXTURES)
    return CutVersion(held[0 if nth is None else nth], FIXTURES)
