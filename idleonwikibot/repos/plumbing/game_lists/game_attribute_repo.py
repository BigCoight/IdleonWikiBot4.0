"""The game's own attribute list, out of the file the editor wrote it to."""

from __future__ import annotations

from idleonwikibot.models.plumbing.game_lists.game_attribute import (
    GameAttribute,
    GameAttributeEntry,
)
from idleonwikibot.models.plumbing.game_lists.game_list_records import (
    GameAttributeRecord,
    MapElementRecord,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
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

    attributes = Section(GameAttributeRecord, "_gameattributes")
    place = Place("Game Lists")

    def build(self) -> None:
        for row in self.attributes.values():
            self.add(row.key, _attribute(row))


def _attribute(row: GameAttributeRecord) -> GameAttribute:
    starts = row.starts
    if isinstance(starts, list):
        return _listed(row, starts)
    if isinstance(starts, str):
        return GameAttribute(key=row.key, kind="text", starts_text=starts)
    return GameAttribute(
        key=row.key,
        kind="number",
        starts_number=None if starts is None else float(starts),
    )


def _listed(row: GameAttributeRecord, starts: list[MapElementRecord | float | str]) -> GameAttribute:
    """A list attribute, told apart from a map by what its elements are."""
    pairs = [one for one in starts if isinstance(one, MapElementRecord) and one.element == MAP_ELEMENT]
    if pairs:
        return GameAttribute(
            key=row.key,
            kind="map",
            starting_length=len(starts),
            entries=[
                GameAttributeEntry(key=one.key, value=one.value)
                for one in pairs
            ],
        )
    return GameAttribute(
        key=row.key,
        kind="list",
        starting_length=len(starts),
        values=[str(one) for one in starts if not isinstance(one, MapElementRecord)] if _says_something(starts) else [],
    )


def _says_something(starts: list[MapElementRecord | float | str]) -> bool:
    """Whether a list's starting contents are worth carrying at all."""
    return any(one not in EMPTY for one in starts)
