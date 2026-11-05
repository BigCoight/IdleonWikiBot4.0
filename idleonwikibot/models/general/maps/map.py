"""One map, and everything the game's map tables say about it."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, spaced
from idleonwikibot.models.enemies.map_scene import MapTransition

#: Names the game writes for a slot that is not a map yet.
PLACEHOLDERS = frozenset({"Unused", "fillername"})
#: The game's padding mark: the name of a padding map slot, and the AFK target of a filler map
#: no exit leads to (``NOTHINGLOL``, "How Did u get here").
PADDING = "Z"


class Map(Model):
    """A map: what it is called, what is on it, what it costs to leave.

    **Seven of the game's tables are one row per map and index each other by
    position**, and nothing in any of them says so -- the index is a bare
    number. That the number is the same map in all seven is established rather
    than assumed: the game's own code reads ``MapAFKtarget.indexOf(<monster>)``
    straight into ``MapDetails[that]``, the seven maps ``MapName`` calls a Town
    are exactly the seven with no AFK monster, and 64 rows of ``MapMainNPC`` name
    an NPC whose actor is compiled into the map file ``MapName`` gives. Each of
    those holds at offset zero and at no neighbouring offset.

    **161 of the 327 slots are padding**, named ``Z``, and they keep their place
    in the ordered view because the position is what the other tables join on.

    :attr:`enemy` is the monster a character left here fights. `MonsterMapRepo`
    answers the mirror-image question -- which map a given monster is on -- and
    reads the same table to do it; the two are one fact keyed two ways, and
    which one a reader wants depends on what they have in their hand.
    """

    #: The index every map table joins on, and the position in the ordered view.
    id: Count
    #: The map file's own name, as `MapLayout.name` spells it.
    internal_name: str
    #: What the game shows the map as. Empty where the name table has no row.
    name: DisplayText = ""
    #: Which world the map's index falls in.
    world: str = ""

    #: The monster a character left on this map fights, or the game's word for
    #: none. Not a monster id on every map: towns say `Nothing`.
    enemy: str = ""
    #: One kill count per portal leaving the map, so a map with two exits has
    #: two numbers.
    portal_requirements: list[Count] = []
    #: How many monsters the map holds at once.
    max_on_screen: Count = 0

    #: The NPC the map is about, where a table names one.
    main_npc: str = ""
    #: The secondary resource a character can be left on.
    afk_target_side: str = ""
    #: Where the map leads, and under what scene name.
    transitions: list[MapTransition] = []
    #: The interface nodes the map's NPCs sit on.
    npc_nodes: list[int] = []
    #: The side rooms this map's exits lead into, by name: maps whose every exit names no
    #: map, because the game sends the player back where they came from.
    side_rooms: list[DisplayText] = []

    class Meta:
        match_on = "internal_name"
        # Keyed by the map's internal name, and the game gives it a shown one.
        title = "name"
        hide = ("id", "internal_name")

    @property
    def shown_name(self) -> str:
        """The map's name as the game shows it, underscores spaced."""
        return spaced(self.name).strip()

    @property
    def area(self) -> str:
        """The map's name as an area (:attr:`shown_name`); empty for a slot that is no area: unnamed,
        named as its file, a placeholder, padding or a filler map."""
        name = self.shown_name
        unnamed = not name or name == self.internal_name or name in PLACEHOLDERS
        return "" if unnamed or PADDING in (self.internal_name, self.enemy) else name

    @property
    def side_room_names(self) -> list[str]:
        """Each side room this map's exits lead into, by its shown name, once."""
        names: list[str] = []
        for room in self.side_rooms:
            if (name := spaced(room).strip()) not in names:
                names.append(name)
        return names

    def render(self) -> str:
        return str(self.name or self.internal_name)
