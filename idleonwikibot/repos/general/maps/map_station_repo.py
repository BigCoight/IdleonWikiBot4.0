"""MapStationRepo: what a player clicks on each map, joined from the maps' click code to the actors they place."""

from __future__ import annotations

from idleonwikibot.core.text import words
from idleonwikibot.facts.general.maps.map_clicks import (
    MAP_CLICKS,
    MapClick,
    MapRegionClick,
)
from idleonwikibot.models._core.types import DisplayText
from idleonwikibot.models.general.maps.map_layout import (
    MapLayout,
    MapPlacedActor,
    MapRegion,
)
from idleonwikibot.models.general.maps.map_station import MapStation
from idleonwikibot.overrides.constants.general.maps import FRAME_SCALE, MOUSE_TESTED
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.general.maps.map_layout_repo import MapLayoutRepo
from idleonwikibot.repos.general.maps.map_repo import MapRepo
from idleonwikibot.repos.general.maps.scene_picture_repo import ScenePictureRepo
from idleonwikibot.repos.npcs.npc_repo import NpcRepo
from idleonwikibot.repos.plumbing.assets.asset_repo import resource_records

#: The actor type the layout places NPCs as.
NPC_TYPE = "NPCs"
#: What a click handler's name begins with, left out of the station's name.
HANDLER_PREFIX = "_event_"
#: A drawn frame's width and height, by the animation's name.
Sizes = dict[str, tuple[float, float]]


class MapStationRepo(Repository[MapStation]):
    """Every station on every map, keyed ``map:instance`` (``map:picture`` for a picture the map's code
    makes), in the maps' order.

    - **A region station**: a region the map's code binds a click to whose handler opens a menu,
      paired with the placed actor it covers. An actor is drawn from where it stands once the map
      has loaded at `FRAME_SCALE` of its frame's size; a region takes the covering actor whose
      centre is nearest its own, nearest pairs first, each region and each actor once. **A region
      that opens a menu and covers no actor is a problem.**
    - **An actor station**: a placed actor, or a picture the map's code makes, whose picture an
      actor type's click handlers test.
    - **A mouse-tested station** (`MOUSE_TESTED`): a picture the map's code clicks by testing the
      mouse against where it drew it. **A listed picture its map does not place is a problem.**

    A station is an NPC's where its actor type is ``NPCs``, its picture an NPC's internal name, or its
    click region holds the centre of an actor placed as an NPC (a statue the NPC stands at).

    An actor whose picture the resource table holds no frames of is never a station: the game draws
    nothing for it.
    """

    place = Place("Maps", plumbing=True)

    layouts: MapLayoutRepo
    maps: MapRepo
    pictures: ScenePictureRepo
    npcs: NpcRepo

    #: The map being read's name, and every NPC's picture, for the stations it adds.
    _area: DisplayText = ""
    _npc_pictures: frozenset[str] = frozenset()

    def build(self) -> None:
        clicks = self.fact(MAP_CLICKS)
        if clicks is None:
            return
        sizes = _frame_sizes(self)
        clicked: dict[str, MapClick] = {}
        for by_type in clicks.actors.values():
            clicked.update(by_type)
        self._npc_pictures = frozenset(str(npc.internal_name) for npc in self.npcs.as_list)
        for one in self.maps.as_list:
            layout = self.layouts.get(one.internal_name)
            if layout is None:
                continue
            self._area = one.name
            bound = [click for click in clicks.regions.get(str(layout.id), [])
                     if click.opens_a_menu and f"Region {click.region}" in layout.regions]
            actors = [actor for actor in layout.actors.values()
                      if actor.animations and actor.animations[0] in sizes]
            self._regions(one.id, layout, bound, actors, sizes)
            self._clicked(one.id, layout, actors, clicked)
            self._mouse_tested(one.id, one.internal_name, layout)

    def _station(self, key: str, index: int, picture: str, instance: int | None = None, actor_type: str = "",
                 click: MapClick | None = None, handler: str | None = None, covered_npc: str | None = None) -> None:
        """Adds a station of the map being read: its area, its name from its click, and the NPC it is."""
        own = actor_type == NPC_TYPE or picture in self._npc_pictures
        self.add(key, MapStation(
            key=key, map=index, area=self._area, instance=instance, picture=picture, actor_type=actor_type,
            handler=handler, name=words(handler.removeprefix(HANDLER_PREFIX) if handler else picture),
            menu=None if click is None else click.menu, menu2=None if click is None else click.menu2,
            npc=picture if own else covered_npc))

    def _regions(self, index: int, layout: MapLayout, bound: list[MapRegionClick], actors: list[MapPlacedActor],
                 sizes: Sizes) -> None:
        regions = [layout.regions[f"Region {click.region}"] for click in bound]
        pairs = sorted((_apart(region, actor, sizes), at, actor.instance)
                       for at, region in enumerate(regions) for actor in actors if _covers(region, actor, sizes))
        taken_regions: set[int] = set()
        taken_actors: set[int] = set()
        by_instance = {actor.instance: actor for actor in actors}
        for _, at, instance in pairs:
            if at in taken_regions or instance in taken_actors:
                continue
            taken_regions.add(at)
            taken_actors.add(instance)
            actor, click = by_instance[instance], bound[at]
            covered = next((one.animations[0] for one in actors
                            if one.type_name == NPC_TYPE and _holds_centre(regions[at], one, sizes)), None)
            self._station(f"{index}:{instance}", index, actor.animations[0], instance, actor.type_name, click,
                          click.handler, covered)
        for at, click in enumerate(bound):
            if at not in taken_regions:
                self.version.problem(f"MapStationRepo: map {index} region {click.region} ({click.handler}) "
                                     "opens a menu and covers no actor")

    def _clicked(self, index: int, layout: MapLayout, actors: list[MapPlacedActor], clicked: dict[str, MapClick]) -> None:
        for actor in actors:
            click = clicked.get(actor.animations[0])
            if click is not None and f"{index}:{actor.instance}" not in self.by_key:
                self._station(f"{index}:{actor.instance}", index, actor.animations[0], actor.instance,
                              actor.type_name, click)
        placed = {actor.animations[0] for actor in layout.actors.values() if actor.animations}
        for made in self.pictures.as_list:
            click = clicked.get(made.picture)
            if made.map == index and click is not None and made.picture not in placed:
                self._station(f"{index}:{made.picture}", index, made.picture, click=click)


    def _mouse_tested(self, index: int, internal_name: str, layout: MapLayout) -> None:
        placed = {actor.animations[0] for actor in layout.actors.values() if actor.animations}
        placed |= {made.picture for made in self.pictures.as_list if made.map == index}
        for scene, picture in MOUSE_TESTED:
            if scene != internal_name or f"{index}:{picture}" in self.by_key:
                continue
            if picture in placed:
                self._station(f"{index}:{picture}", index, picture)
            else:
                self.version.problem(f"MapStationRepo: MOUSE_TESTED lists {picture} on {internal_name}, "
                                     "which the map does not place")


def _frame_sizes(repo: Repository[MapStation]) -> Sizes:
    """Each animation's drawn size, by its name, from the first resource record holding it."""
    sizes: Sizes = {}
    for record in resource_records(repo.version):
        for animation in record.animations:
            if animation.name and animation.width and animation.height:
                sizes.setdefault(animation.name, (animation.width * FRAME_SCALE, animation.height * FRAME_SCALE))
    return sizes


def _at(actor: MapPlacedActor) -> tuple[float, float]:
    """Where the actor stands once the map has loaded: where its code moves it, else its file position."""
    moved = actor.moved_to_from_code
    return (moved[0], moved[1]) if len(moved) >= 2 else (actor.x, actor.y)


def _covers(region: MapRegion, actor: MapPlacedActor, sizes: Sizes) -> bool:
    (width, height), (x, y) = sizes[actor.animations[0]], _at(actor)
    return x < region.x + region.width and region.x < x + width and y < region.y + region.height and region.y < y + height


def _holds_centre(region: MapRegion, actor: MapPlacedActor, sizes: Sizes) -> bool:
    """Whether the actor's centre, once the map has loaded, lies inside the region."""
    (width, height), (x, y) = sizes[actor.animations[0]], _at(actor)
    across, down = x + width / 2, y + height / 2
    return region.x <= across <= region.x + region.width and region.y <= down <= region.y + region.height


def _apart(region: MapRegion, actor: MapPlacedActor, sizes: Sizes) -> float:
    """How far the actor's centre is from the region's, doubled on each axis (an order, not a length)."""
    (width, height), (x, y) = sizes[actor.animations[0]], _at(actor)
    across = x + x + width - region.x - region.x - region.width
    down = y + y + height - region.y - region.y - region.height
    return across * across + down * down
