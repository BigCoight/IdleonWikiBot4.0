"""Rows a ragged section holds side by side: each field in an entry of its own, one row per position.

    class JarTypeRepo(Repository[JarType]):
        jars = Across(JarType, "HolesInfo", position="index",
                      description="JarDescriptions", bar_image="JarBarImages")

``HolesInfo`` keeps a jar's text in one entry and its bar's picture in another, at the same position.
Each field names its entry (a name in ``overrides/names/section_indexes/``); the first entry fixes the
rows, and a row a later entry stops short of takes nothing there, so its model says whether that may be.
A row that does not fit is reported and left out, as a declared :class:`Section` leaves one out.

``Split`` reads one entry whose rows are strings of fields joined by a mark (``value|grows|note|text``):
each split and read by its model's declared columns. ``Chunks`` reads one flat entry a few values at a
time (a text, then its value).
"""

from __future__ import annotations

from collections.abc import Mapping

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.repos._core.declared_sections import PositionalSection, entry_of
from idleonwikibot.repos._core.overrides.sections import section_index
from idleonwikibot.repos._core.version import Version


class _Positional[M: Model](PositionalSection[M]):
    """A ragged section's rows by position, read from its entries by name."""

    def __init__(self, model: type[M], name: str, position: str | None, start: int) -> None:
        super().__init__(model, name, position=position, start=start)

    def _entry(self, version: Version, entry: str) -> list[str] | None:
        """Entry ``entry`` of the section, by its name, as its texts; None, reported, where the section stops
        short of it."""
        at = section_index(self.name, entry)
        found = entry_of(version, Texts, self.name, at)
        if found is None:
            version.problem(f"{self.name} stops short of {entry} (entry {at})")
            return None
        return found.values

class Across[M: Model](_Positional[M]):
    """Rows by position across entries of a ragged section, each field from its own entry (``fields``: a field
    to its entry's name); the first entry fixes the rows. ``fixed`` gives every row the same value of a field
    the section does not hold (a share of a rule the screen draws, until a fact reads it).

    Reads:
        A ragged section whose entries are parallel lists (``HolesInfo``: one entry per field of the studies).
    Gives:
        One row per position, each field from its own entry.
    Use when:
        One table's columns are spread over several entries of one section.
    Not when:
        A table sits in one entry (`Section` with ``entry=``), or each row is one joined string (`Split`).
    Example:
        ``studies = Across(BolaiaStudy, "HolesInfo", position="index", cavern="BolaiaCaverns", ...)``.
    """

    def __init__(self, model: type[M], name: str, /, position: str | None = None, start: int = 0,
                 fixed: Mapping[str, Json] | None = None, **fields: str) -> None:
        super().__init__(model, name, position, start)
        self.fields = fields
        self.fixed = dict(fixed or {})

    def _rows(self, version: Version) -> dict[int, M]:
        held = {field: self._entry(version, entry) for field, entry in self.fields.items()}
        first = next(iter(held.values()))
        if first is None or any(one is None for one in held.values()):
            return {}
        found: dict[int, M] = {}
        for index in range(len(first)):
            values: dict[str, Json] = {field: one[index] if one is not None and index < len(one) else None
                                       for field, one in held.items()}
            values.update(self.placed(index) | self.fixed)
            try:
                found[index] = self.model.from_entry(values)
            except ValueError as error:
                version.problem(f"{self.name} {'/'.join(self.fields.values())} row {index}: {error}")
        return found


class Split[M: Model](_Positional[M]):
    """Entry ``entry`` of a ragged section, one row per string of fields joined by ``mark``, read by the model's
    declared columns; a row of any other width than the model's is reported and left out, since the game reads
    each field by its place and one field more or less moves every later one.

    Reads:
        One entry of a ragged section, a list of strings each joining a row's fields by ``mark``.
    Gives:
        One row per string, its fields read by the model's columns.
    Use when:
        A row's fields arrive joined in one string (``"1|2|Gambit Bonus"``).
    Not when:
        Each row is a list already (`Section`), or the entry is one flat run (`Chunks`).
    Example:
        ``bonuses = Split(GambitBonus, "HolesInfo", "GambitBonuses", mark="|", position="index")``.
    """

    def __init__(self, model: type[M], name: str, entry: str, mark: str, position: str | None = None,
                 start: int = 0) -> None:
        super().__init__(model, name, position, start)
        self.named = entry
        self.mark = mark

    def _rows(self, version: Version) -> dict[int, M]:
        held = self._entry(version, self.named)
        found: dict[int, M] = {}
        width = self.model.expected_width()
        for index, raw in enumerate(held or []):
            fields = str(raw).split(self.mark)
            if len(fields) != width:
                version.problem(f"{self.name} {self.named} row {index} has {len(fields)} fields, not {width}")
                continue
            try:
                found[index] = self.model.from_row(fields, **self.placed(index))
            except ValueError as error:
                version.problem(f"{self.name} {self.named} row {index}: {error}")
        return found


class Chunks[M: Model](_Positional[M]):
    """Entry ``entry`` of a ragged section read as runs of values, each as wide as the model's declared columns
    (``HolesInfo``'s bell bonuses: a text, then its value); a trailing run short of that is reported, never
    read with a field missing.

    Reads:
        One entry of a ragged section, a flat run of values, a row every so many.
    Gives:
        One row per run, as wide as the model's declared columns.
    Use when:
        Rows arrive flattened into one list.
    Not when:
        Each row is a list (`Section`) or a joined string (`Split`).
    Example:
        ``bonuses = Chunks(BellBonus, "HolesInfo", "BellBonuss", position="index")``.
    """

    def __init__(self, model: type[M], name: str, entry: str, position: str | None = None, start: int = 0) -> None:
        super().__init__(model, name, position, start)
        self.named = entry

    def _rows(self, version: Version) -> dict[int, M]:
        held = self._entry(version, self.named) or []
        width = self.model.expected_width()
        if len(held) % width:
            version.problem(f"{self.name} {self.named} holds {len(held)} values, not runs of {width}")
        found: dict[int, M] = {}
        for index in range(len(held) // width):
            try:
                found[index] = self.model.from_row(held[index * width:(index + 1) * width], **self.placed(index))
            except ValueError as error:
                version.problem(f"{self.name} {self.named} row {index}: {error}")
        return found
