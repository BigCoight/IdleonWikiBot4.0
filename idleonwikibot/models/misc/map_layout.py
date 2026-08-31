"""What stands on a map, where, and what it is drawn on."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count


class PlacedActor(Model):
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

    def render(self) -> str:
        drawn = self.animations[0] if self.animations else "no picture named"
        return f"{self.name} at {self.x},{self.y} ({drawn})"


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
    actors: dict[str, PlacedActor] = {}
    #: Keyed by name -- ``Region 0``.
    regions: dict[str, MapRegion] = {}

    class Meta:
        match_on = "id"

    def render(self) -> str:
        return f"{self.name}: {len(self.actors)} actors on {self.ground_from_code or 'no ground'}"
