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
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot.repos.version import Version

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
        value = list.__getitem__(self, index)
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
        for one in list.__iter__(self):
            yield self._version.wrap(one, self._section, self._depth + 1)

    def _note(self, index: str) -> None:
        self._version.reads.note(self._section, self._depth, index, self._version.reader())


class _Keyed(dict[str, Any]):
    """A mapping whose values are wrapped one level down; keys are not columns."""

    __slots__ = ("_depth", "_section", "_version")
    _depth: int
    _section: str
    _version: RecordingVersion

    def __getitem__(self, key: str) -> Any:
        return self._version.wrap(dict.__getitem__(self, key), self._section, self._depth + 1)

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
        loader = getattr(self, "_loader", None)
        building: list[str] = getattr(loader, "building", [])
        return building[-1] if building else ""

    def wrap(self, value: Any, section: str, depth: int) -> Any:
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


def record_reads(label: str, sections_root: Path | None = None) -> ColumnReads:
    """Build every repository this build has the sections for, noting its reads.

    A repository that raises is recorded in :attr:`ColumnReads.failed` rather
    than stopping the rest: the export reports it as a failure in its own right.
    """
    from idleonwikibot.repos.base import Loader
    from idleonwikibot.repos.registry import all_repositories

    version = RecordingVersion(label, sections_root)
    for repo_class in all_repositories():
        if repo_class(version).missing_section() is not None:
            continue
        try:
            repo_class.load(version)
        except Exception as error:  # noqa: BLE001 - recorded, see the docstring
            version.reads.failed[repo_class.__name__] = f"{type(error).__name__}: {error}"
    for built in Loader.for_version(version).built():
        version.reads.rows[type(built).__name__] = len(built)
    return version.reads
