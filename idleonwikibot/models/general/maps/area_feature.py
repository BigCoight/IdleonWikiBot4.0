"""One thing the game places in an area: what kind it is and what the game calls it."""

from __future__ import annotations

from typing import Literal, Self

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, ItemId
from idleonwikibot.models.general.maps.map import Map

#: The kinds of thing an area holds, in the order an area lists them; ``area`` is the area itself.
FeatureKind = Literal["area", "enemy", "fishing", "npc", "node", "boss", "miniboss", "critter", "vendor", "portal"]

#: The AFK type of a monster that is a fishing spot (`Monster.afk_type`).
FISHING = "FISHING"


class AreaFeature(Model):
    """One thing the game places in an area (`Map.area`), keyed ``map:kind:id`` (the name where it has no id)."""

    #: The map's index.
    map: Count
    #: The area's name.
    area: DisplayText
    #: The world the map is in.
    world: str
    kind: FeatureKind
    #: What the game calls it: a monster's or fishing spot's, NPC's, node's or critter's name; a portal's world or side
    #: room. A vendor has none.
    name: DisplayText = ""
    #: The game's id for it: an NPC's internal name (its picture), a node's yield, a critter's item.
    id: str = ""
    #: A node's skill.
    skill: str = ""
    #: The item a node yields.
    drop: ItemId | None = None
    #: The map's exit (its transition, counted from 0) a portal is; ``None`` for a side room no exit names.
    exit: Count | None = None
    #: Whether a portal leads into a side room rather than another world.
    side_room: bool = False

    class Meta:
        hide = ("id",)

    @classmethod
    def on(cls, place: Map, kind: FeatureKind, name: str = "", id: str = "", skill: str = "", drop: str | None = None,
           exit: int | None = None, side_room: bool = False) -> Self:
        """A ``kind`` of thing on ``place``, its area and world read from the map."""
        return cls(map=place.id, area=place.area, world=place.world, kind=kind, name=name, id=id, skill=skill, drop=None if drop is None else ItemId(drop),
                   exit=exit, side_room=side_room)

    @property
    def key(self) -> str:
        """``map:kind:id``, the name where it has no id."""
        return f"{self.map}:{self.kind}:{self.id or self.name}"

    def render(self) -> str:
        return f"{self.area}: {self.kind} {self.name}".rstrip()
