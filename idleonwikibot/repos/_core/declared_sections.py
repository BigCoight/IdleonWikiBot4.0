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

- :class:`Section`: rows by position (``dict[int, M]``), each a list (:meth:`Model.from_row`) or a
  map (:meth:`Model.from_entry`).
- :class:`KeyedSection`: a map's entries by key (``dict[str, M]``).
- :class:`Value` (:class:`OptionalValue` for a section a later patch added): the whole section, or one
  entry, as one model; a list of plain values is a
  :class:`~idleonwikibot.models._core.plain_values.PlainValues` (``Texts``, ``Numbers``).

A required section is added to the repository's ``sections``; an ``optional`` one reads as empty
on a build without it.
"""

from __future__ import annotations

import weakref
from typing import Protocol, Self, overload

from idleonwikibot.core.extract.game_values import Json, listed, mapped
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.plain_values import PlainValues
from idleonwikibot.repos._core.version import Version


class _Reads(Protocol):
    """What reads a declared section: a repository, with the build it reads."""

    version: Version


#: Each class's declared sections, by name, and whether each is optional.
_DECLARED: dict[type, list[tuple[str, bool]]] = {}


class _Declared[M: Model]:
    """What every declared section holds: its model, the section's name and the entry the rows sit in."""

    def __init__(self, model: type[M], name: str, entry: int | str | None = None, optional: bool = False) -> None:
        self.model = model
        self.name = name
        self.entry = entry
        self.optional = optional
        self.attribute = ""

    def __set_name__(self, owner: type, attribute: str) -> None:
        self.attribute = attribute
        _DECLARED.setdefault(owner, []).append((self.name, self.optional))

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

    def absent(self, version: Version) -> bool:
        """Whether an optional section is missing from this build."""
        return self.optional and not version.has_section(self.name)


def _one[M: Model](model: type[M], raw: Json, where: str) -> M:
    """``raw`` as ``model``: a list as a row, a map as an entry, a list of plain values as one."""
    if issubclass(model, PlainValues):
        return model.of(raw, where)
    if isinstance(raw, dict):
        return model.from_entry(raw)
    return model.from_row(listed(raw, where))


class Section[M: Model](_Declared[M]):
    """A section's rows by position, each read into ``M``; a row that does not fit is reported and left out."""

    def __init__(self, model: type[M], name: str, entry: int | str | None = None, optional: bool = False) -> None:
        super().__init__(model, name, entry, optional)
        self._read: weakref.WeakKeyDictionary[_Reads, dict[int, M]] = weakref.WeakKeyDictionary()

    @overload
    def __get__(self, instance: None, owner: type) -> Self: ...
    @overload
    def __get__(self, instance: _Reads, owner: type) -> dict[int, M]: ...
    def __get__(self, instance: _Reads | None, owner: type) -> Self | dict[int, M]:
        if instance is None:
            return self
        held = self._read.get(instance)
        if held is not None:
            return held
        version = instance.version
        model = self.model
        found: dict[int, M] = {}
        if not self.absent(version):
            for index, raw in enumerate(listed(self.value(version), f"{version.version} section {self.where}")):
                try:
                    found[index] = _one(model, raw, f"{self.where} row {index}")
                except ValueError as error:
                    version.problem(f"{self.where} row {index}: {error}")
        self._read[instance] = found
        return found


class KeyedSection[M: Model](_Declared[M]):
    """A map section's entries by key, each read into ``M``; an entry that does not fit is reported and left out."""

    def __init__(self, model: type[M], name: str, entry: int | str | None = None, optional: bool = False) -> None:
        super().__init__(model, name, entry, optional)
        self._read: weakref.WeakKeyDictionary[_Reads, dict[str, M]] = weakref.WeakKeyDictionary()

    @overload
    def __get__(self, instance: None, owner: type) -> Self: ...
    @overload
    def __get__(self, instance: _Reads, owner: type) -> dict[str, M]: ...
    def __get__(self, instance: _Reads | None, owner: type) -> Self | dict[str, M]:
        if instance is None:
            return self
        held = self._read.get(instance)
        if held is not None:
            return held
        version = instance.version
        model = self.model
        found: dict[str, M] = {}
        if not self.absent(version):
            for key, raw in mapped(self.value(version), f"{version.version} section {self.where}").items():
                try:
                    found[key] = _one(model, raw, f"{self.where} row {key}")
                except ValueError as error:
                    version.problem(f"{self.where} row {key}: {error}")
        self._read[instance] = found
        return found


class Value[M: Model](_Declared[M]):
    """The whole section, or its entry, as one ``M``.

    Raises:
        ValueError: On reading, if the value does not fit: the repository cannot build without it.
    """

    def __init__(self, model: type[M], name: str, entry: int | str | None = None) -> None:
        super().__init__(model, name, entry)
        self._read: weakref.WeakKeyDictionary[_Reads, M] = weakref.WeakKeyDictionary()

    @overload
    def __get__(self, instance: None, owner: type) -> Self: ...
    @overload
    def __get__(self, instance: _Reads, owner: type) -> M: ...
    def __get__(self, instance: _Reads | None, owner: type) -> Self | M:
        if instance is None:
            return self
        held = self._read.get(instance)
        if held is None:
            held = self._read[instance] = _one(self.model, self.value(instance.version), self.where)
        return held


class OptionalValue[M: Model](_Declared[M]):
    """As :class:`Value`, for a section a later patch added: ``None`` on a build without it."""

    def __init__(self, model: type[M], name: str, entry: int | str | None = None) -> None:
        super().__init__(model, name, entry, optional=True)
        self._read: weakref.WeakKeyDictionary[_Reads, M | None] = weakref.WeakKeyDictionary()

    @overload
    def __get__(self, instance: None, owner: type) -> Self: ...
    @overload
    def __get__(self, instance: _Reads, owner: type) -> M | None: ...
    def __get__(self, instance: _Reads | None, owner: type) -> Self | M | None:
        if instance is None:
            return self
        if instance not in self._read:
            version = instance.version
            self._read[instance] = None if self.absent(version) else _one(self.model, self.value(version), self.where)
        return self._read[instance]


def declared_sections(owner: type) -> list[tuple[str, bool]]:
    """Every section ``owner`` declares, its ancestors' first: each name, and whether it is optional."""
    return [one for klass in reversed(owner.__mro__) for one in _DECLARED.get(klass, [])]
