"""Builds cut for the tests: what one test module reads of a build, kept with it.

A test that asserts a build's exact values reads them from a **cut**, never from
a build folder: `tests/fixtures/builds/<label>/` holds, gzipped, the sections
the modules read of that build, every code fact as this checkout's histories
read it, and the build's manifest; `modules.json` says which builds each module
reads. A module asks with the ``cut`` fixture and names no build.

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
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot.core.extract.errors import SectionNotFound
from idleonwikibot.core.extract.game_values import mapped
from idleonwikibot.core.store import generated_files
from idleonwikibot.repos._core.version import Version

#: Every cut: one folder per build, shared by the modules that read it, and
#: which builds each module reads. The rows and files the tests look up in a
#: build's picture index sit in ``exported/<build>/pictures.json`` beside them,
#: where the code looks for the index: a cut of it, not the generated index.
FIXTURES = Path(__file__).resolve().parent / "fixtures" / "builds"
EXPORTED = FIXTURES.parent / "exported"
MODULES = FIXTURES / "modules.json"

#: The manifest every cut carries whole: the update report reads refusals from it.
MANIFEST = "_manifest"
#: The build's section names, where a module listed them (a repository that
#: reads every section with a prefix): a list, not the sections.
AVAILABLE = "_available"


@dataclass
class Reads:
    """What the modules of a run read of one build."""

    sections: set[str] = field(default_factory=set)
    #: Set where a module listed the build's sections.
    listed: bool = False


@dataclass
class Pictures:
    """What the tests looked up in one build's picture index: rows by repository, and wiki files."""

    rows: dict[str, set[str]] = field(default_factory=dict)
    files: set[str] = field(default_factory=set)


@dataclass
class Recorder:
    """What each build was read for, and by which modules, while ``--cut-fixtures`` runs."""

    module: str = ""
    reads: dict[str, Reads] = field(default_factory=dict)
    modules: dict[str, set[str]] = field(default_factory=dict)
    #: What the tests looked up in each build's picture index.
    pictures: dict[str, Pictures] = field(default_factory=dict)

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


def watch_pictures() -> None:
    """While cutting, note each picture index row and wiki file a test looks up.

    The index is read by path, not through a build, so its loader and lookups
    are wrapped for the run; ``write`` keeps only what they were asked.
    """
    from idleonwikibot.views import picture_index

    built: dict[int, str] = {}
    loaded, of, named = picture_index._loaded, picture_index.PictureIndex.of, picture_index.PictureIndex.named

    def _asked(index: picture_index.PictureIndex) -> Pictures | None:
        label = built.get(id(index))
        if RECORDER is None or label is None:
            return None
        RECORDER.of(label)
        return RECORDER.pictures.setdefault(label, Pictures())

    def noted_load(label: str, exported_root: Path) -> picture_index.PictureIndex:
        found = loaded(label, exported_root)
        built[id(found)] = label
        return found

    def noted_of(self: picture_index.PictureIndex, repository: str, key: str) -> picture_index.RowPicture:
        asked = _asked(self)
        if asked is not None:
            asked.rows.setdefault(repository, set()).add(str(key))
        return of(self, repository, key)

    def noted_named(self: picture_index.PictureIndex, repository: str, name: str) -> picture_index.RowPicture:
        found = named(self, repository, name)
        asked = _asked(self)
        if asked is not None and found.file:
            asked.files.add(found.file)
        return found

    picture_index._loaded = noted_load  # type: ignore[assignment]
    picture_index.PictureIndex.of = noted_of  # type: ignore[method-assign]
    picture_index.PictureIndex.named = noted_named  # type: ignore[method-assign]


def _cut_pictures(label: str, asked: Pictures, exported_root: Path) -> Path:
    """The rows and files asked of a build's index, added to its cut."""
    from idleonwikibot.views.picture_index import INDEX

    whole = json.loads((exported_root / label / INDEX).read_text(encoding="utf-8"))
    target = EXPORTED / label / INDEX
    held = json.loads(target.read_text(encoding="utf-8")) if target.is_file() else {"rows": {}, "files": []}
    rows: dict[str, dict[str, Any]] = held["rows"]
    for repository, keys in asked.rows.items():
        entries = whole["rows"].get(repository, {})
        rows.setdefault(repository, {}).update({key: entries[key] for key in keys if key in entries})
    cut_index = {"rows": {name: entries for name, entries in sorted(rows.items()) if entries},
                 "problems": [], "files": sorted(set(held["files"]) | asked.files)}
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(cut_index, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    return target


def _write(path: Path, value: Any) -> None:
    # In the build's own key order: rows read from a mapping keep their order.
    path.write_bytes(gzip.compress(json.dumps(value, ensure_ascii=False).encode(), mtime=0))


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
            if not generated_files.exists(held):
                continue
            value = generated_files.read_json(held)
            kept = target / f"{name}.json.gz"
            if name == _facts_section():
                # Every fact, whichever the run asked for: a fact asked through a
                # cached repository is not seen asked, and the section is small.
                value = _facts(label, mapped(value, name))
            _write(kept, value)
        written.append(target)
    for label, asked in sorted(recorder.pictures.items()):
        written.append(_cut_pictures(label, asked, sections_root.parent / "exported"))
    held = json.loads(MODULES.read_text(encoding="utf-8")) if MODULES.is_file() else {}
    held.update({module: sorted(labels) for module, labels in recorder.modules.items()})
    MODULES.write_text(json.dumps(dict(sorted(held.items())), indent=1) + "\n", encoding="utf-8")
    return written


def _facts_section() -> str:
    from idleonwikibot.core.extract.facts import FACTS_SECTION

    return FACTS_SECTION


def _facts(label: str, extracted: dict[str, Any]) -> dict[str, Any]:
    """The build's code facts as this checkout's declarations read them: each
    fact's history (``facts-history``) where it holds the build, the extraction
    otherwise. A cut then holds what the code under test reads, not what an
    older checkout extracted."""
    from idleonwikibot.core.extract.fact_history import HISTORY_ROOT, load

    facts = dict(extracted)
    for name in sorted(set(facts) | {path.stem for path in HISTORY_ROOT.glob("*.json")}):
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
            self._cache[name] = self._read_by_rules[name] = _read(path)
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
