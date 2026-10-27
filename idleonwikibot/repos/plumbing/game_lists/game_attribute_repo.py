"""The game's own attribute list, out of the file the editor wrote it to."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.plumbing.game_lists.game_attribute import (
    GameAttribute,
    GameAttributeEntry,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: How a map's pairs arrive from the container, and the two fields each carries.
MAP_ELEMENT = "MbsMapElement"

#: What a list element has to be to be worth carrying. A row of zeros is what
#: 181 of the 192 lists start as, and writing those out would be 5,000 zeros
#: nobody reads standing in for the eleven that say something.
EMPTY: tuple[object, ...] = (0, 0.0, "", None)


class GameAttributeRepo(Repository[GameAttribute]):
    """Every attribute the game declares, keyed by its own name.

    Decoded from ``game.mbs``. It is the container universe stated outside the
    JavaScript -- every container the bundle indexes is in here -- and it names
    nothing inside any of them.
    """

    sections = ("_gameattributes",)
    place = Place("Game Lists")

    def build(self) -> None:
        for row in self.section("_gameattributes"):
            self.add(str(row["key"]), _attribute(row))


def _attribute(row: dict[str, Any]) -> GameAttribute:
    starts = row.get("starts")
    if isinstance(starts, list):
        return _listed(row, starts)
    if isinstance(starts, str):
        return GameAttribute(key=row["key"], kind="text", starts_text=starts)
    return GameAttribute(
        key=row["key"],
        kind="number",
        starts_number=None if starts is None else float(starts),
    )


def _listed(row: dict[str, Any], starts: list[Any]) -> GameAttribute:
    """A list attribute, told apart from a map by what its elements are."""
    pairs = [one for one in starts if _is_pair(one)]
    if pairs:
        return GameAttribute(
            key=row["key"],
            kind="map",
            starting_length=len(starts),
            entries=[
                GameAttributeEntry(key=str(one["key"]), value=str(one["value"]))
                for one in pairs
            ],
        )
    return GameAttribute(
        key=row["key"],
        kind="list",
        starting_length=len(starts),
        values=[str(one) for one in starts] if _says_something(starts) else [],
    )


def _is_pair(value: Any) -> bool:
    return isinstance(value, dict) and value.get("__type__") == MAP_ELEMENT


def _says_something(starts: list[Any]) -> bool:
    """Whether a list's starting contents are worth carrying at all."""
    return any(one not in EMPTY for one in starts)
