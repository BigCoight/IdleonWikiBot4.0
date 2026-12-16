"""Which declaration fits a section, read from the section's raw shape, never guessed.

Each option of `Section` (:mod:`~idleonwikibot.repos._core.section`) accepts these shapes (examples from the
newest build):

| Shape | Kind | Example |
| --- | --- | --- |
| a list of rows, each a list | ``Section(Row, name)``; ``Row`` declares ``column(n)``, or ``Texts``/``Figures`` | ``AtomInfo``: ``[["Hydrogen_-_Stamp_Decreaser", "1", "1.35", ...], ...]`` |
| a list of rows, each a map | ``Section(Row, name)``, read by ``from_entry`` | ``_assets``: ``[{"id": "...", "kind": "...", ...}, ...]`` |
| a list of groups of rows | ``Section(Row, name, grouped=True)`` | ``CardStuff``: ``[[["mushG", "A0", "5", "+{_Base_HP"], ...], ...]`` |
| a map of rows, each a list or a map | ``Section(Row, name, keyed=True)`` | ``AccountWideQuests``: ``{"Obol_Altar1": ["Obol_Altar", "1", "0"], ...}`` |
| a list of text | ``Section(Texts, name, one=True)``, ``GameTexts`` for names | ``ClassNames``: ``["0", "BEGINNER", "JOURNEYMAN", ...]`` |
| a list of numbers | ``Section(Figures, name, one=True)`` | ``AlchemyVialQTYreq``: ``[0, 100, 1000, 2500, ...]`` |
| a map of text | ``Section(TextsByKey, name, one=True)`` | ``IDforCardBonus``: ``{"1": "+{_Base_HP", ...}`` |
| a map of numbers | ``Section(FiguresByKey, name, one=True)`` | ``WorshipMapType`` |
| a map of plain values and nested ones | ``Section(Document, name, one=True)``, read by a model of the layer below | an item's definition |
| one plain value | ``Section(Single, name, one=True)`` | ``get_platformName``: ``"HTML5"`` |

A list whose entries mean different things (``HolesInfo``, ``NinjaInfo``: each entry its own list) has the
shape of rows; it is read entry by entry (``Section(..., entries=(n, m))``, ``Section(..., entry=n)``), which only the game's
code can say. A section no kind fits -- a list mixing plain values with rows -- is refused with its shape.
"""

from __future__ import annotations

from dataclasses import dataclass

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.overrides.constants import bot_parameter

#: How deep :func:`shape_of` describes before it writes ``...``.
DEPTH = bot_parameter(3, why="deep enough to tell rows, groups and rows of rows apart")



#: Each shape's option on `Section`, written after its model and name.
OPTION_OF = {"rows": "", "grouped": ", grouped=True", "keyed": ", keyed=True", "one": ", one=True"}


@dataclass(frozen=True)
class Fit:
    """The declaration that reads a section: its shape's option on `Section` (a key of :data:`OPTION_OF`) and the model
    its rows become."""

    kind: str
    model: str

    def declaration(self, name: str) -> str:
        """The declaration as a repository writes it: ``Section(AtomInfoRow, "AtomInfo")``, the shape's option after."""
        return f'Section({self.model}, "{name}"{OPTION_OF[self.kind]})'


def _leaf(value: Json) -> str | None:
    """A plain value's kind, or None for a list or a map."""
    if isinstance(value, bool):
        return "flag"
    if isinstance(value, int | float):
        return "number"
    if isinstance(value, str):
        return "text"
    if value is None:
        return "nothing"
    return None


def shape_of(value: Json, depth: int = 0) -> str:
    """A section's raw shape in words: ``list[list[text]]``, ``map[number|text]``."""
    leaf = _leaf(value)
    if leaf is not None:
        return leaf
    if depth >= DEPTH:
        return "list[...]" if isinstance(value, list) else "map[...]"
    held = value if isinstance(value, list) else list(value.values()) if isinstance(value, dict) else []
    inner = "|".join(sorted({shape_of(one, depth + 1) for one in held}))
    return f"{'list' if isinstance(value, list) else 'map'}[{inner}]"


def _plain(values: list[Json], kind: str) -> bool:
    return bool(values) and all(_leaf(one) == kind for one in values)


def _rows(values: list[Json]) -> bool:
    return all(isinstance(one, list | dict) for one in values)


def _groups(values: list[Json]) -> bool:
    return bool(values) and all(isinstance(one, list) and one and _rows(one) for one in values)


def fit_of(value: Json, row: str = "Row") -> Fit | None:
    """The kind that reads ``value``, its rows named ``row``; None where no kind fits."""
    if _leaf(value) is not None:
        return Fit("one", "Single")
    if isinstance(value, dict):
        return _map_fit(list(value.values()), row)
    if not isinstance(value, list):
        return None
    if _plain(value, "text"):
        return Fit("one", "Texts")
    if _plain(value, "number"):
        return Fit("one", "Figures")
    if _groups(value):
        return Fit("grouped", row)
    return Fit("rows", row) if _rows(value) else None


def _map_fit(values: list[Json], row: str) -> Fit:
    """The kind that reads a map: plain values whole, rows by key, a mix as one document."""
    if _plain(values, "text"):
        return Fit("one", "TextsByKey")
    if _plain(values, "number"):
        return Fit("one", "FiguresByKey")
    if values and _rows(values):
        return Fit("keyed", row)
    return Fit("one", "Document")
