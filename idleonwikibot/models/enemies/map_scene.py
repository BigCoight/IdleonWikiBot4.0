"""What else the game says about a map."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class MapTransition(Model):
    """One way out of a map: where it goes, and what that place is called.

    ``to_map`` is absent on 165 of the 379 transitions, where the game writes
    one of its blanks in place of a map index. The scene is still named, so the
    exit is real and only its destination is unstated -- which is worth saying,
    where a zero would read as "back to the first map".
    """

    to_map: Count | None = None
    scene: DisplayText

    class Meta:
        match_on = "to_map"
        #: The engine's own name for the scene a portal leads to -- `MininggA`. The
        #: map it leads to is on the same row, said the way a player says it.
        hide = ("scene",)

    def render(self) -> str:
        return f"{self.to_map} ({self.scene})"


class MapScene(Model):
    """A map's NPC, its side target, and the maps it leads to.

    Four tables, each 327 long -- the same length as the map table itself -- and
    none of them was read by anything. They are joined by position, which is how
    every other map table is joined.

    The map is carried as an index rather than a name: `MapNameRepo` holds the
    names and a second copy would be a second copy to keep right.
    """

    map_index: Count

    #: The NPC standing on the map, by internal name. The game's blank `_` where
    #: there is none.
    main_npc: str = ""
    #: A second thing to gather here beside the map's own target. Blank on most.
    afk_target_side: str = ""

    transitions: list[MapTransition] = []
    #: Interface node numbers the map's NPCs are drawn at. The game writes `Na`
    #: for a map with none.
    npc_nodes: list[Count] = []

    class Meta:
        match_on = "map_index"
        hide = ("map_index",)

    def render(self) -> str:
        return f"Map {self.map_index}: {self.main_npc or 'no NPC'}"
