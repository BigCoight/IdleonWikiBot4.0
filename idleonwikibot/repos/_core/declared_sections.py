"""A repository's sections, declared with the model they become: a repository reads typed models, never raw JSON.

    class FarmingMarketUpgradeRepo(Repository[FarmingMarketUpgrade]):
        upgrades = Section(FarmingMarketUpgrade, "MarketInfo")

        def build(self) -> None:
            for index, row in self.upgrades.items():
                self.add(str(row.name), row)

The declaration names the model, the section, and the entry of a ragged
section where the rows sit (``entry=BUILDING_ORDER``, a ``section_index`` name). Reading the
attribute reads the section once per repository: a row that does not fit its model is a problem
(``<Section> row <i>: <error>``) and is left out, as a malformed row always was; a section that is
not the shape declared (a map where rows are declared) refuses loudly.

- :class:`SectionRows` (`Section`, :mod:`~idleonwikibot.repos._core.section`): rows by position (``dict[int, M]``), each a list (:meth:`Model.from_row`) or a
  map (:meth:`Model.from_entry`).
- :class:`GroupedSection`: a list of groups of rows (``list[Group[M]]``), read row by row; a row that
  does not fit is ``<Section>[<group>] row <i>: <error>`` and its group stays.
- :class:`KeyedSection`: a map's entries by key (``dict[str, M]``).

``position="index"`` puts each row's position (its key, in a :class:`KeyedSection`) into that field,
counted from ``start``; ``group="tier"`` puts a grouped row's group position into that field.
- :class:`Entries`: several entries of a ragged section, in the order named, or ``None`` where the
  section stops short of one.
- :func:`rows_of`: a section's rows for a helper several repositories share, read as :class:`SectionRows` reads them;
  :func:`keyed_rows_of` the same for a map section; :func:`value_of` a section whole, by a name held in data; :func:`entry_of` one entry, for a base class;
  :func:`groups_of` a grouped section's groups.
- :class:`Value` (:class:`OptionalValue` for a section a later patch added): the whole section, or one
  entry, as one model; a list of plain values is a
  :class:`~idleonwikibot.models._core.plain_values.PlainValues` (``Texts``, ``Numbers``).

A required section is added to the repository's ``sections``; an ``optional`` one reads as empty
on a build without it.
"""

from __future__ import annotations

import weakref
from collections.abc import Mapping
from typing import Protocol, Self, overload

from idleonwikibot.core.extract.game_values import Json, listed, mapped
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.group import Group
from idleonwikibot.models._core.plain_values import PlainValues
from idleonwikibot.repos._core.version import Version


class Reads(Protocol):
    """What reads a declared section: a repository, with the build it reads."""

    version: Version


class PerKey(Protocol):
    """A value for each row of a section, by the row's key (a :class:`~idleonwikibot.repos._core.membership.Membership`)."""

    def value_of(self, key: str) -> Json: ...


class Joined(Protocol):
    """What a declared section joins onto each row: worked out once per read, from the repository reading it."""

    def __call__(self, reads: Reads) -> PerKey: ...


#: Each class's declared sections, by name, and whether each is optional.
_DECLARED: dict[type, list[tuple[str, bool]]] = {}
#: What joins a grouped row's group and position in its key (``"2:5"`` is group 2, row 5).
KEY_PARTS = ":"
#: Each class's declared sections of rows (a `Section`, a `KeyedSection` or a `GroupedSection`), in the
#: order declared.
_ROW_SECTIONS: dict[type, list[RowSection]] = {}


class RowSection(Protocol):
    """A declared section of rows, as the default build reads it: its rows by position or key."""

    @property
    def where(self) -> str: ...

    def rows_for(self, reads: Reads) -> Mapping[int, Model] | Mapping[str, Model]: ...


class DeclaredSection[M: Model]:
    """What every declared section holds: its model, the section's name and the entry the rows sit in."""

    def __init__(self, model: type[M], name: str, entry: int | str | None = None, optional: bool = False,
                 position: str | None = None, start: int = 0) -> None:
        self.model = model
        self.name = name
        self.entry = entry
        self.optional = optional
        self.position = position
        self.start = start
        self.attribute = ""

    def __set_name__(self, owner: type, attribute: str) -> None:
        self.attribute = attribute
        _DECLARED.setdefault(owner, []).append((self.name, self.optional))
        if isinstance(self, (PositionalSection, KeyedSection, GroupedSection)):
            _ROW_SECTIONS.setdefault(owner, []).append(self)

    @property
    def where(self) -> str:
        """The section, and its entry where one is declared, as a problem names it."""
        return self.name if self.entry is None else f"{self.name}[{self.entry}]"

    def value(self, version: Version) -> Json:
        """The section, or its declared entry, as the game ships it."""
        held = version.section(self.name)
        if isinstance(self.entry, str):
            return mapped(held, f"{version.version} section {self.name}").get(self.entry)
        if isinstance(self.entry, int):
            rows = listed(held, f"{version.version} section {self.name}")
            return rows[self.entry] if 0 <= self.entry < len(rows) else None
        return held

    def placed(self, at: int | str) -> dict[str, Json]:
        """The row's position as its declared field holds it; nothing where no field is declared."""
        if self.position is None:
            return {}
        return {self.position: at + self.start if isinstance(at, int) else at}

    def absent(self, version: Version) -> bool:
        """Whether an optional section is missing from this build."""
        return self.optional and not version.has_section(self.name)


def _one[M: Model](model: type[M], raw: Json, where: str, extra: dict[str, Json] | None = None) -> M:
    """``raw`` as ``model``: a list as a row, a map as an entry, a list of plain values as one."""
    if issubclass(model, PlainValues):
        return model.of(raw, where)
    if isinstance(raw, dict):
        return model.from_entry({**raw, **(extra or {})})
    return model.from_row(listed(raw, where), **(extra or {}))


class PositionalSection[M: Model](DeclaredSection[M]):
    """A declared section of rows by position, read once per repository: a kind says how in ``_rows``."""

    def __init__(self, model: type[M], name: str, entry: int | str | None = None, optional: bool = False,
                 position: str | None = None, start: int = 0) -> None:
        super().__init__(model, name, entry, optional, position, start)
        self._read: weakref.WeakKeyDictionary[Reads, dict[int, M]] = weakref.WeakKeyDictionary()

    @overload
    def __get__(self, instance: None, owner: type) -> Self: ...
    @overload
    def __get__(self, instance: Reads, owner: type) -> dict[int, M]: ...
    def __get__(self, instance: Reads | None, owner: type) -> Self | dict[int, M]:
        if instance is None:
            return self
        held = self._read.get(instance)
        if held is None:
            held = self._read[instance] = {} if self.absent(instance.version) else self._rows(instance.version)
        return held

    def rows_for(self, reads: Reads) -> Mapping[int, M]:
        """This section's rows as ``reads`` reads them."""
        return self.__get__(reads, type(reads))

    def _rows(self, version: Version) -> dict[int, M]:
        raise NotImplementedError


class SectionRows[M: Model](PositionalSection[M]):
    """A section's rows by position, each read into ``M``; a row that does not fit is reported and left out.

    Fits a list of rows, each a list (``AtomInfo``: ``[["Hydrogen_-_Stamp_Decreaser", "1", "1.35", ...], ...]``)
    or a map (``_assets``: ``[{"id": ..., "kind": ..., ...}, ...]``); with ``entry=``, the list one entry of a
    ragged section or a map's payload holds. :mod:`~idleonwikibot.repos._core.section_kinds` says which fits.
    """

    def _rows(self, version: Version) -> dict[int, M]:
        found: dict[int, M] = {}
        for index, raw in enumerate(listed(self.value(version), f"{version.version} section {self.where}")):
            try:
                found[index] = _one(self.model, raw, f"{self.where} row {index}", self.placed(index))
            except ValueError as error:
                version.problem(f"{self.where} row {index}: {error}")
        return found


class KeyedSection[M: Model](DeclaredSection[M]):
    """A map section's entries by key, each read into ``M``; an entry that does not fit is reported and left out.

    Fits a map of rows, each a list or a map (``AccountWideQuests``: ``{"Obol_Altar1": ["Obol_Altar", "1", "0"],
    ...}``).
    """

    def __init__(self, model: type[M], name: str, entry: int | str | None = None, optional: bool = False,
                 position: str | None = None, joined: Mapping[str, Joined] | None = None) -> None:
        super().__init__(model, name, entry, optional, position)
        #: Fields each row takes from elsewhere, by field: merged into the entry before it is validated.
        self.joined = dict(joined or {})
        self._read: weakref.WeakKeyDictionary[Reads, dict[str, M]] = weakref.WeakKeyDictionary()

    @overload
    def __get__(self, instance: None, owner: type) -> Self: ...
    @overload
    def __get__(self, instance: Reads, owner: type) -> dict[str, M]: ...
    def __get__(self, instance: Reads | None, owner: type) -> Self | dict[str, M]:
        if instance is None:
            return self
        held = self._read.get(instance)
        if held is not None:
            return held
        version = instance.version
        model = self.model
        found: dict[str, M] = {}
        if not self.absent(version):
            readers = {field: join(instance) for field, join in self.joined.items()}
            for key, raw in mapped(self.value(version), f"{version.version} section {self.where}").items():
                extra = self.placed(key) | {field: reader.value_of(key) for field, reader in readers.items()}
                try:
                    found[key] = _one(model, raw, f"{self.where} row {key}", extra)
                except ValueError as error:
                    version.problem(f"{self.where} row {key}: {error}")
        self._read[instance] = found
        return found

    def rows_for(self, reads: Reads) -> Mapping[str, M]:
        """This section's rows as ``reads`` reads them."""
        return self.__get__(reads, type(reads))


class GroupedSection[M: Model](DeclaredSection[M]):
    """A section of groups of rows, each row read into ``M``: a row that does not fit is reported and left
    out, and its group stays.

    Fits a list of groups, each a list of rows (``CardStuff``: ``[[["mushG", "A0", "5", "+{_Base_HP"], ...],
    ...]``).
    """

    def __init__(self, model: type[M], name: str, entry: int | str | None = None, optional: bool = False,
                 position: str | None = None, start: int = 0, group: str | None = None,
                 joined: Mapping[str, Joined] | None = None) -> None:
        super().__init__(model, name, entry, optional, position, start)
        self.group = group
        #: Fields each row takes from elsewhere, by field, looked up by the row's ``<group>:<position>``.
        self.joined = dict(joined or {})
        self._read: weakref.WeakKeyDictionary[Reads, list[Group[M]]] = weakref.WeakKeyDictionary()

    @overload
    def __get__(self, instance: None, owner: type) -> Self: ...
    @overload
    def __get__(self, instance: Reads, owner: type) -> list[Group[M]]: ...
    def __get__(self, instance: Reads | None, owner: type) -> Self | list[Group[M]]:
        if instance is None:
            return self
        held = self._read.get(instance)
        if held is not None:
            return held
        version = instance.version
        found: list[Group[M]] = []
        if not self.absent(version):
            readers = {field: join(instance) for field, join in self.joined.items()}
            for at, raw in enumerate(listed(self.value(version), f"{version.version} section {self.where}")):
                found.append(Group(at, self._rows(version, at, listed(raw, f"{self.where}[{at}]"), readers)))
        self._read[instance] = found
        return found

    def rows_for(self, reads: Reads) -> Mapping[str, M]:
        """Every group's rows in order, each under ``<group>:<position in it>``: a row key's pattern names the
        group by its declared field."""
        return {f"{group.position}:{index}": row for group in self.__get__(reads, type(reads)) for index, row in group.rows.items()}

    def _rows(self, version: Version, at: int, raws: list[Json], readers: Mapping[str, PerKey]) -> dict[int, M]:
        """Group ``at``'s rows, each with its position, the group's and its joined fields where declared."""
        rows: dict[int, M] = {}
        for index, raw in enumerate(raws):
            where = f"{self.where}[{at}] row {index}"
            extra = (self.placed(index) | ({} if self.group is None else {self.group: at})
                     | {field: reader.value_of(f"{at}:{index}") for field, reader in readers.items()})
            try:
                rows[index] = _one(self.model, raw, where, extra)
            except ValueError as error:
                version.problem(f"{where}: {error}")
        return rows


class Value[M: Model](DeclaredSection[M]):
    """The whole section, or its entry, as one ``M``.

    Fits a list of plain values (``ClassNames``: ``["0", "BEGINNER", ...]``, as ``Texts``), a map of them
    (``IDforCardBonus``: ``{"1": "+{_Base_HP", ...}``, as ``TextsByKey``), a map nesting deeper (``Document``)
    or one plain value (``get_platformName``: ``"HTML5"``, as ``Single``).

    Raises:
        ValueError: On reading, if the value does not fit: the repository cannot build without it.
    """

    def __init__(self, model: type[M], name: str, entry: int | str | None = None) -> None:
        super().__init__(model, name, entry)
        self._read: weakref.WeakKeyDictionary[Reads, M] = weakref.WeakKeyDictionary()

    @overload
    def __get__(self, instance: None, owner: type) -> Self: ...
    @overload
    def __get__(self, instance: Reads, owner: type) -> M: ...
    def __get__(self, instance: Reads | None, owner: type) -> Self | M:
        if instance is None:
            return self
        held = self._read.get(instance)
        if held is None:
            held = self._read[instance] = _one(self.model, self.value(instance.version), self.where)
        return held


class OptionalValue[M: Model](DeclaredSection[M]):
    """As :class:`Value`, for a section or an entry a later patch added: ``None`` on a build without it."""

    def __init__(self, model: type[M], name: str, entry: int | str | None = None) -> None:
        super().__init__(model, name, entry, optional=True)
        self._read: weakref.WeakKeyDictionary[Reads, M | None] = weakref.WeakKeyDictionary()

    @overload
    def __get__(self, instance: None, owner: type) -> Self: ...
    @overload
    def __get__(self, instance: Reads, owner: type) -> M | None: ...
    def __get__(self, instance: Reads | None, owner: type) -> Self | M | None:
        if instance is None:
            return self
        if instance not in self._read:
            version = instance.version
            raw = None if self.absent(version) else self.value(version)
            self._read[instance] = None if raw is None else _one(self.model, raw, self.where)
        return self._read[instance]


class Entries[M: Model](DeclaredSection[M]):
    """Several entries of a ragged section, in the order named, each one ``M``: ``None`` on a build whose
    section stops short of one (the repository reports it in its own words).

    Raises:
        ValueError: On reading, if an entry does not fit.
    """

    def __init__(self, model: type[M], name: str, *entries: int) -> None:
        super().__init__(model, name)
        self.entries = entries
        self._read: weakref.WeakKeyDictionary[Reads, list[M] | None] = weakref.WeakKeyDictionary()

    @overload
    def __get__(self, instance: None, owner: type) -> Self: ...
    @overload
    def __get__(self, instance: Reads, owner: type) -> list[M] | None: ...
    def __get__(self, instance: Reads | None, owner: type) -> Self | list[M] | None:
        if instance is None:
            return self
        if instance not in self._read:
            version = instance.version
            rows = listed(version.section(self.name), f"{version.version} section {self.name}")
            self._read[instance] = None if max(self.entries) >= len(rows) else [
                _one(self.model, rows[at], f"{self.name}[{at}]") for at in self.entries]
        return self._read[instance]


class _Build:
    """A build read by a shared helper rather than by one repository."""

    def __init__(self, version: Version) -> None:
        self.version = version


def rows_of[M: Model](version: Version, model: type[M], name: str) -> dict[int, M]:
    """``name``'s rows read into ``model``, as a declared :class:`SectionRows` reads them, for a helper several
    repositories share (each still lists the section it reads)."""
    return SectionRows(model, name).__get__(_Build(version), _Build)


def groups_of[M: Model](version: Version, model: type[M], name: str) -> list[Group[M]]:
    """``name``'s groups of rows read into ``model``, as a declared :class:`GroupedSection` reads them, for a
    check outside the repositories."""
    return GroupedSection(model, name).__get__(_Build(version), _Build)


def keyed_rows_of[M: Model](version: Version, model: type[M], name: str) -> dict[str, M]:
    """A map section's entries read into ``model``, as a declared :class:`KeyedSection` reads them, for a
    repository that reads every section of a prefix (``ItemDefinitions1`` on)."""
    return KeyedSection(model, name).__get__(_Build(version), _Build)


def value_of[M: Model](version: Version, model: type[M], name: str) -> M:
    """``name`` whole as ``model``, as a declared :class:`Value` reads it, for a repository that reads
    sections named in data rather than declared (each still lists the sections it reads)."""
    return Value(model, name).__get__(_Build(version), _Build)


def entry_of[M: Model](version: Version, model: type[M], name: str, entry: int) -> M | None:
    """Entry ``entry`` of ``name`` as ``model``, as a declared :class:`OptionalValue` reads it: ``None`` where
    the section stops short of it. For a base class whose subclasses name the entries they read."""
    return OptionalValue(model, name, entry).__get__(_Build(version), _Build)


def declared_sections(owner: type) -> list[tuple[str, bool]]:
    """Every section ``owner`` declares, its ancestors' first: each name, and whether it is optional."""
    return [one for klass in reversed(owner.__mro__) for one in _DECLARED.get(klass, [])]


def declare_rows(owner: type, section: RowSection) -> None:
    """Name ``section`` as one of ``owner``'s declared sections of rows, for the default build: a
    declaration that is not a game section (a fact's rows) joins the list this way."""
    _ROW_SECTIONS.setdefault(owner, []).append(section)


def row_sections(owner: type) -> list[RowSection]:
    """``owner``'s declared sections of rows, its bases' first."""
    return [one for klass in reversed(owner.__mro__) for one in _ROW_SECTIONS.get(klass, [])]
