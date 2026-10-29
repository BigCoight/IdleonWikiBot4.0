"""The Crypt of Snakenhotep dungeon's rooms."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_1.dungeons.dungeon_room import DungeonRoom
from idleonwikibot.overrides.constants import pending, section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place

#: Positions of a `DungPlatforms` row the repository reads itself; the model
#: binds the rest.
VIEW = section_column(4)
SCORES = section_column(6)

#: Position `VIEW` is six numbers; the sixth picks the backdrop.
VIEW_WIDTH = section_column(6)
BACKGROUND = section_column(5)
#: Position `SCORES` is the Wazam threshold, then the Pass threshold.
WAZAM = section_column(0)
PASS = section_column(1)

#: The game's "unreachable" score, on the entry and boss-portal rooms.
UNREACHABLE = pending(999)


class DungeonRoomRepo(Repository[DungeonRoom]):
    """`DungPlatforms`, keyed by row position, which is the game's room id.

    Positions 4 and 6 are comma-separated numbers inside one string. The two
    this repository reads from are split to the width the game reads; a string
    of any other width is refused, because a short one would move a number into
    its neighbour's field.
    """

    rows = Section(Texts, "DungPlatforms")
    place = Place("Dungeons")

    def build(self) -> None:
        for index, row in self.rows.items():
            try:
                entry = _room(index, row.values)
            except ValueError as error:
                self.version.problem(f"DungPlatforms row {index}: {error}")
                continue
            self.add(str(index), entry)


def _room(index: int, row: list[str]) -> DungeonRoom:
    """One room from its eight-position row.

    Raises:
        ValueError: If the row is short, or a comma-separated position is not
            the width the game reads.
    """
    if len(row) <= SCORES:
        raise ValueError(f"{len(row)} positions; expected {DungeonRoom.expected_width()}")
    view = _numbers(row[VIEW], VIEW_WIDTH, "position 4")
    scores = _numbers(row[SCORES], 2, "position 6")
    return DungeonRoom.from_row(
        row,
        index=index,
        wazam_score=_reachable(scores[WAZAM]),
        pass_score=_reachable(scores[PASS]),
        background=view[BACKGROUND],
    )


def _numbers(raw: str, width: int, what: str) -> list[int]:
    """A comma-separated position, as exactly ``width`` integers.

    Raises:
        ValueError: If it holds another number of values, or a value that is
            not an integer.
    """
    parts = raw.split(",")
    if len(parts) != width:
        raise ValueError(f"{what} is {raw!r}; expected {width} values")
    return [int(part) for part in parts]


def _reachable(score: int) -> int | None:
    """A score threshold, or ``None`` for the game's unreachable one."""
    return None if score == UNREACHABLE else score
