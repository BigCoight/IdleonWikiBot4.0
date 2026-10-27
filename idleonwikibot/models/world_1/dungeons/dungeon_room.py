"""One room of the Crypt of Snakenhotep dungeon."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.types import Count, DisplayText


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

    The layout positions are what the game loads a map from: the room loader
    copies them into the same structure a town map loads into, and the names
    below are the game-side names they arrive at. Each is kept as the game's
    own string, left unparsed. `background` is the sixth number of `layout`,
    which also holds it whole.
    """

    #: The row position, which is the room's id.
    index: Count
    #: The room's platforms as triples: each is read into a node's x, its length and
    #: its y.
    nodes: str = at(0)
    #: Per node, the nodes it connects to; the game holds it as `NodeNeighbors`.
    node_neighbours: str = at(1)
    #: Per node, how each connection is travelled; the game holds it as
    #: `NodeNeighborType`.
    node_neighbour_types: str = at(2)
    #: Per node, where across each connection is made; the game holds it as
    #: `NodeNeighborConnectorX`.
    node_connector_x: str = at(3)
    #: Six numbers: the platform count, the width and height the camera is bounded by,
    #: the camera's starting x, the node it starts over, and the background
    #: (`background`).
    layout: str = at(4)
    #: The room's goal. `{` is the seconds left, `}` a live count, `[` a target.
    description: DisplayText = at(5)
    #: Where the room's monster appears: position 3 is its x, `-1` for none, and
    #: position 4 its node.
    monster_spawn: str = at(7)

    #: Position 6, first number.
    wazam_score: Count | None
    #: Position 6, second number.
    pass_score: Count | None
    #: Position 4, sixth number: picks the room's backdrop set.
    background: Count

    class Meta:
        width = 8
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return str(self.description)
