"""Which columns of the game's tables the repositories read, recorded as they build.

A model's declared columns cannot answer this. Most repositories index rows in
code, and a declared ``at(N)`` does not say which of a repository's sections the
index belongs to: ``SailingIsland`` declares ``at(1)`` to ``at(4)`` for
``IslandInfo`` and reads ``IslandInfobox`` in code. So every repository is built
against a :class:`RecordingVersion`, whose sections note each index read.

**A column is identified by its depth and its index.** ``IslandInfobox[*][5]``
is depth 1, index 5: the ``*`` levels are the rows above it, the same spelling
the handler export uses. A level iterated or sliced is recorded as read whole,
because a row walked by a loop or unpacked into a model reaches every column.
That over-counts a repository that walks a row and keeps two values, and never
under-counts one that keeps them all.

**The reader is the repository being built**, the innermost one on the loader's
stack, so a dependency built inside another is credited to itself.
"""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterator
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot.core.export.kept_work import Asked, Beneath, KeptWork, Work
from idleonwikibot.core.extract.workers import worker_count
from idleonwikibot.paths import CACHE_ROOT
from idleonwikibot.repos._core.reads import Reads
from idleonwikibot.repos._core.version import Version

#: How a level read whole is spelt in place of an index.
WHOLE = "*"


@dataclass
class ColumnReads:
    """Every ``(section, depth, index)`` some repository read, and who read it."""

    #: ``{section: {depth: {index or WHOLE: {repository}}}}``.
    read: dict[str, dict[int, dict[str, set[str]]]] = field(
        default_factory=lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(set)))
    )
    #: Repositories that raised while building, and the error.
    failed: dict[str, str] = field(default_factory=dict)
    #: How many rows each repository built, by class name.
    rows: dict[str, int] = field(default_factory=dict)

    def note(self, section: str, depth: int, index: str, reader: str) -> None:
        self.read[section][depth][index].add(reader)

    def by_reader(self) -> dict[str, dict[str, dict[int, list[str]]]]:
        """What each repository read: ``{repository: {section: {depth: [index or WHOLE]}}}``."""
        found: dict[str, dict[str, dict[int, list[str]]]] = {}
        for section, levels in self.read.items():
            for depth, indexes in levels.items():
                for index, readers in indexes.items():
                    for reader in readers:
                        found.setdefault(reader, {}).setdefault(section, {}).setdefault(depth, []).append(index)
        return found

    def sections(self) -> set[str]:
        """Every section some repository read at least once."""
        return set(self.read)

    def reads_column(self, section: str, depth: int, index: int) -> bool:
        """Whether a repository read this column, or read its level whole."""
        level = self.read.get(section, {}).get(depth, {})
        return WHOLE in level or str(index) in level

    def readers(self, section: str) -> list[str]:
        """The repositories that read ``section`` at all, sorted."""
        return sorted(
            {reader for level in self.read.get(section, {}).values()
             for readers in level.values() for reader in readers}
        )


class _Rows(list[Any]):
    """A list that notes each read of it before handing the value on, wrapped."""

    __slots__ = ("_depth", "_section", "_version")
    _depth: int
    _section: str
    _version: RecordingVersion

    def __getitem__(self, index: Any) -> Any:
        value = super().__getitem__(index)
        if not isinstance(index, slice):
            position = index.__index__()
            if position < 0:
                position += len(self)
            self._note(str(position))
            return self._version.wrap(value, self._section, self._depth + 1)
        self._note(WHOLE)
        return [self._version.wrap(one, self._section, self._depth + 1) for one in value]

    def __iter__(self) -> Iterator[Any]:
        self._note(WHOLE)
        for one in super().__iter__():
            yield self._version.wrap(one, self._section, self._depth + 1)

    def _note(self, index: str) -> None:
        self._version.reads.note(self._section, self._depth, index, self._version.reader())

    def recording(self, values: object) -> object:
        """``values``, a model's copy of this list, read through a recording list at this list's depth."""
        return self._version.wrap(values, self._section, self._depth)


class _Keyed(dict[str, Any]):
    """A mapping whose values are wrapped one level down; keys are not columns."""

    __slots__ = ("_depth", "_section", "_version")
    _depth: int
    _section: str
    _version: RecordingVersion

    def __getitem__(self, key: str) -> Any:
        return self._version.wrap(super().__getitem__(key), self._section, self._depth + 1)

    def get(self, key: str, default: Any = None) -> Any:
        if key not in self:
            return default
        return self[key]

    def values(self) -> Any:
        return [self[key] for key in self]

    def items(self) -> Any:
        return [(key, self[key]) for key in self]


class RecordingVersion(Version):
    """A build whose sections note every column a repository reads."""

    def __init__(self, version: str, sections_root: Path | None = None) -> None:
        super().__init__(version, sections_root)
        self.reads = ColumnReads()

    def section(self, name: str) -> Any:
        return self.wrap(super().section(name), name, 0)

    def reader(self) -> str:
        """The repository being built now, or empty outside a build."""
        building = self.loader.building if self.loader is not None else []
        return building[-1] if building else ""

    def wrap(self, value: object, section: str, depth: int) -> Any:
        """``value`` as a recording list or mapping; anything else as it is."""
        if type(value) is list:
            rows = _Rows(value)
        elif type(value) is dict:
            keyed = _Keyed(value)
            keyed._version, keyed._section, keyed._depth = self, section, depth
            return keyed
        else:
            return value
        rows._version, rows._section, rows._depth = self, section, depth
        return rows


#: Where each repository's reads are kept between runs.
KEPT = CACHE_ROOT / "column-reads"

#: What one process building repositories peaks at.
PER_WORKER = 1_500 * 2**20


def record_reads(label: str, sections_root: Path | None = None, workers: int | None = 1) -> ColumnReads:
    """Build every repository this build has the sections for, noting its reads.

    A repository that raises is recorded in :attr:`ColumnReads.failed` rather
    than stopping the rest: the export reports it as a failure in its own right.
    A repository's reads are kept (:mod:`core.export.kept_work`), so only those
    whose code or inputs changed since are built. With ``workers`` other than
    ``1`` they are shared among processes, every ``count``-th to one; a reading
    is noted against the repository being built, so the reads are the same
    however they are shared.
    """
    from idleonwikibot.repos._core.registry import all_repositories

    version = Version(label, sections_root)
    classes = [one for one in all_repositories() if one(version).missing_section() is None]
    kept = KeptWork(version, KEPT, RepositoryColumns, (__name__,))
    found: dict[str, RepositoryColumns] = {}
    for one in classes:
        held = kept.find(one.__name__, one.__module__)
        if held is not None:
            found[one.__name__] = held
    modules = {one.__name__: one.__module__ for one in classes if one.__name__ not in found}
    for name, result in _built(label, sections_root, list(modules), workers).items():
        found[name] = result
        if not result.failed:
            kept.keep(name, modules[name], result)
    return _together([found[one.__name__] for one in classes])


class RepositoryColumns(Work):
    """What one repository read, column by column, and how many rows it and those beneath it built."""

    #: ``{section: {depth: [index or WHOLE]}}``.
    read: dict[str, dict[int, list[str]]]
    rows: dict[str, int]
    #: The error it raised, or ``""``.
    failed: str = ""
    name: str


def _together(found: list[RepositoryColumns]) -> ColumnReads:
    reads = ColumnReads()
    for one in found:
        for section, levels in one.read.items():
            for depth, indexes in levels.items():
                for index in indexes:
                    reads.note(section, depth, index, one.name)
        if one.failed:
            reads.failed[one.name] = one.failed
        reads.rows.update(one.rows)
    return reads


def _built(label: str, sections_root: Path | None, names: list[str], workers: int | None) -> dict[str, RepositoryColumns]:
    if not names:
        return {}
    count = worker_count(PER_WORKER, len(names), workers)
    if count == 1:
        return _record(label, sections_root, names)
    with ProcessPoolExecutor(count - 1) as pool:
        jobs = [pool.submit(_record, label, sections_root, names[at::count]) for at in range(1, count)]
        found = _record(label, sections_root, names[::count])
        for job in jobs:
            found |= job.result()
    return found


def _record(label: str, sections_root: Path | None, names: list[str]) -> dict[str, RepositoryColumns]:
    """Build the repositories named, noting what each reads."""
    from idleonwikibot.repos._core.loader import Loader
    from idleonwikibot.repos._core.registry import all_repositories

    wanted = set(names)
    version = RecordingVersion(label, sections_root)
    loader = Loader.for_version(version)
    failed: dict[str, str] = {}
    for repo_class in [one for one in all_repositories() if one.__name__ in wanted]:
        try:
            repo_class.load(version)
        except Exception as error:  # noqa: BLE001 - recorded, see :func:`record_reads`
            failed[repo_class.__name__] = f"{type(error).__name__}: {error}"
    beneath = Beneath(loader)
    columns = version.reads.by_reader()
    found: dict[str, RepositoryColumns] = {}
    for name in names:
        below = beneath.reads([name])
        built = beneath.built(below)
        found[name] = RepositoryColumns(
            name=name, read=columns.get(name, {}), rows={one: len(repo) for one, repo in built.items()},
            failed=failed.get(name, ""), asked=Asked.of(loader.repo_reads.get(name, Reads())),
            repositories={one: Asked.of(reads) for one, reads in below.items()},
            modules={one: type(repo).__module__ for one, repo in built.items()},
            models=sorted({module for repo in built.values() for module in beneath.models(repo)}),
        )
    return found
