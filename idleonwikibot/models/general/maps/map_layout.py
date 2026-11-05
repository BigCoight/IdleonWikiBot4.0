"""What stands on a map, where, and what it is drawn on."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class MapPlacedActor(Model):
    """One thing standing on a map.

    ``type_id`` is the actor type and ``instance`` the instance's own number
    within this map -- the file calls them ``id`` and ``aid``, which reads as the
    opposite of what they are. The instance number is what the map's own code
    addresses it by, so it is what a change is matched on: an actor that moves
    should read as a moved actor and not as one removed and another added.

    ``animation`` is **not from the map file**. Nothing in the file says what an
    actor looks like; the map's own compiled behaviour names it, and where that
    name is settled by something the game decides while it runs both candidates
    are carried.
    """

    instance: Count
    #: ``Scenery 7`` -- the actor type's name and the instance number.
    name: str
    type_id: Count
    type_name: str = ""
    #: The sprite the actor type draws itself with, from the resource table.
    sprite_id: Count | None = None
    sprite_name: str = ""
    #: What the map's code puts on it. Empty where nothing names one; more than
    #: one where the call that names it is conditional.
    animations: list[str] = []
    x: Count = 0
    y: Count = 0
    #: The layer it stands on, matching `MapLayer.id`. Not a depth.
    layer: Count = 0
    order_in_layer: Count = 0
    angle: float = 0.0
    scale_x: float = 1.0
    scale_y: float = 1.0
    #: Where the map's `init` moves it to, for the 265 actors it moves. The
    #: `x` and `y` above stay what the **file** says even for those: a designer
    #: moving something in the editor and the code moving it are different
    #: events, and a reader has to be able to tell which one happened.
    moved_to_from_code: list[float] = []
    #: What its size ends up, where anything changes it -- the map's own
    #: `growTo`, or its type's, which doubles every NPC.
    grown_from_code: list[float] = []
    #: Which frame the code stops it on, where it does.
    frame_from_code: Count | None = None
    #: Where the code puts it in the draw order: ``back`` or ``front``.
    order_from_code: str = ""
    #: Which call takes it out of the picture as the map loads. A player never
    #: sees these.
    removed_from_code: str = ""
    #: Which call *might* take it out. 51 of the 54 removals sit inside a
    #: branch, so the game decides from state this cannot see, and the actor is
    #: drawn rather than guessed away.
    maybe_removed_from_code: str = ""
    #: The degrees the code turns its colours by, for the 10 actors a map
    #: recolours. Every filter a map applies is a hue rotation.
    tinted_from_code: float | None = None
    #: The instance the code draws it beside, and on which side -- ``[6, 1]`` is
    #: *immediately in front of actor 6*. Three actors in the game, and it is
    #: the only form the game states a depth in: the rest measure from the
    #: player, who is not on the map.
    beside_from_code: list[float] = []


    @staticmethod
    def instance_of(actor: MapPlacedActor) -> int:
        """``actor``'s instance number: what the actors are ordered by."""
        return actor.instance
    def render(self) -> str:
        drawn = self.animations[0] if self.animations else "no picture named"
        where = self.moved_to_from_code or [self.x, self.y]
        size = f", {self.grown_from_code[0]:g}x" if self.grown_from_code else ""
        gone = f" [{self.removed_from_code}]" if self.removed_from_code else ""
        return f"{self.name} at {where[0]:g},{where[1]:g} ({drawn}{size}){gone}"

    class Meta:
        hide = (
            "beside_from_code",
            "frame_from_code",
            "grown_from_code",
            "maybe_removed_from_code",
            "moved_to_from_code",
            "order_from_code",
            "order_in_layer",
            "removed_from_code",
            "sprite_id",
            "tinted_from_code",
            "type_id",
        )


class MapCreatedActor(Model):
    """One actor a map makes as it loads that its file never placed.

    Portals are almost all of them -- 2 are placed across every map file and
    hundreds are made this way -- so a map without these has no way out of it.
    ``settings`` is what the scene pushed for it just before making it, which is
    how one instance differs from another of the same type: a portal reads
    ``[portalID, flip, killsLeft]`` out of it.
    """

    type_id: Count
    type_name: str = ""
    x: float = 0.0
    y: float = 0.0
    settings: list[float] = []

    def render(self) -> str:
        return f"{self.type_name or self.type_id} at {self.x:g},{self.y:g}"

    class Meta:
        hide = ("type_id",)


class MapLayer(Model):
    """One drawing layer of a map.

    :attr:`order` settles depth and counts down -- the layer in front has the
    lowest number. :attr:`id` is what an actor's ``layer`` names and says
    nothing about depth.
    """

    id: Count
    name: str
    order: Count
    opacity: Count = 100
    blend_mode: str = ""
    visible: bool = True
    #: ``MbsInteractiveLayer`` for a layer actors stand on, or
    #: ``MbsImageBackground`` for one that draws a parallax picture.
    kind: str = ""
    #: The background resource an image layer draws, where it is one.
    resource_id: Count | None = None

    def render(self) -> str:
        return f"{self.name} (order {self.order})"

    class Meta:
        hide = ("id", "order", "resource_id")


class MapRegion(Model):
    """One named area of a map the game can test against.

    The polygon's own points are **not** carried. There are thousands of them
    across the maps, they move whenever a designer nudges a corner, and a report
    full of them buries everything else on the page. The position and the size
    are what say a region moved or was resized.
    """

    id: Count
    name: str
    x: Count = 0
    y: Count = 0
    width: Count = 0
    height: Count = 0
    #: How many corners the polygon has, so a reshape is still visible as a
    #: number even though the corners themselves are not carried.
    corners: Count = 0

    def render(self) -> str:
        return f"{self.name} at {self.x},{self.y} ({self.width}x{self.height})"

    class Meta:
        hide = ("id",)


class MapLayout(Model):
    """One map, as its own packaged file records it.

    Two of these fields come from somewhere else and say so. Nothing in
    ``scene-<id>.mbs`` names the ground the map is painted on or the picture each
    actor shows; the map's own compiled behaviour names both, and they are kept
    under names that carry where they came from.

    **The layers, actors and regions are keyed by their own names rather than
    listed.** Every one of the three is unique within a map, and a comparison
    labels a keyed entry by its key and a listed one by its position -- so
    ``Actors -> NPCs 18 -> X`` says which thing moved where ``Actors [14] -> X``
    says only that the fifteenth one did. The draw order is not lost with the
    list: each actor states its layer and its place within it.
    """

    id: Count
    #: The name the game's own code compares against -- ``GrasslandaTown``,
    #: typos and all. Not a display name.
    name: str
    width: Count
    height: Count
    tile_width: Count = 0
    tile_height: Count = 0
    #: The terrain picture the map's **code** draws it on -- ``Plat13.png``.
    #: Empty where the code names none, which is five of the maps.
    ground_from_code: str = ""
    #: Keyed by name -- ``Drawing``, ``test2 Copy``.
    layers: dict[str, MapLayer] = {}
    #: Keyed by the file's own name for the instance -- ``NPCs 18``.
    actors: dict[str, MapPlacedActor] = {}
    #: Keyed by name -- ``Region 0``.
    regions: dict[str, MapRegion] = {}
    #: The parallax picture the map's **code** hangs behind everything --
    #: ``9bg.png``, the sky and the far hills and the trees. From the same
    #: source as the ground and named the same way.
    backdrop_from_code: str = ""
    #: What the map's **code** makes that its file never placed, keyed by what
    #: it is and where. Nothing in the file mentions any of it.
    created_from_code: dict[str, MapCreatedActor] = {}

    class Meta:
        match_on = "id"
        hide = ("backdrop_from_code", "created_from_code", "ground_from_code", "id")

    def picture_places(self) -> dict[str, int]:
        """Each picture a placed actor shows first, at the place of the last actor showing it among the
        actors in the order of their instance numbers."""
        actors = sorted(self.actors.values(), key=MapPlacedActor.instance_of)
        return {actor.animations[0]: at for at, actor in enumerate(actors) if actor.animations}

    def render(self) -> str:
        return f"{self.name}: {len(self.actors)} actors on {self.ground_from_code or 'no ground'}"
