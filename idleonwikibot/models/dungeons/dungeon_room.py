"""One room of the Crypt of Snakenhotep dungeon."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, DisplayText


class DungeonRoom(Model):
    """One row of `DungPlatforms`: a room's goal, its two score thresholds, and
    its layout.

    The row position is the game's room id: the room image is
    `Dung2Map<index>.png`. Position 6 is two numbers: when the room score
    reaches the first the game raises "Wazam", and when it reaches the second,
    "Pass". Rooms 8 and 9, the entry room and the boss-portal room, hold `999`
    in both, the game's "unreachable", published as `None`.

    **Which of the wiki's three room sets a room belongs to is not in the
    game's data**; the run's room order comes from a party message.

    The layout positions have no name the data establishes. They keep neutral
    ones in row order, each the game's own string, left unparsed; what the
    bundle does with each is asked, not assumed. `background` is the sixth
    number of position 4, which `x5` also holds whole.
    """

    #: The row position, which is the room's id.
    index: Count
    #: Position 0: platform numbers.
    x1: str = at(0)
    #: Positions 1-3: one `;`-separated group of `,`-separated numbers per node.
    x2: str = at(1)
    x3: str = at(2)
    x4: str = at(3)
    #: Position 4: six comma-separated numbers.
    x5: str = at(4)
    #: The room's goal. `{` is the seconds left, `}` a live count, `[` a target.
    description: DisplayText = at(5)
    #: Position 7: seven comma-separated numbers.
    x6: str = at(7)

    #: Position 6, first number.
    wazam_score: Count | None
    #: Position 6, second number.
    pass_score: Count | None
    #: Position 4, sixth number: picks the room's backdrop set.
    background: Count

    class Meta:
        width = 8
        match_on = "index"

    def render(self) -> str:
        return str(self.description)
