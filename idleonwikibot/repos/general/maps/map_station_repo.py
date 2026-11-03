"""MapStationRepo: what a player clicks on each map, joined from the maps' click code to the actors they place."""

from __future__ import annotations

from idleonwikibot.facts.general.maps.map_clicks import (
    MAP_CLICKS,
    MapClick,
    MapRegionClick,
)
from idleonwikibot.models.general.maps.map_layout import (
    MapLayout,
    MapPlacedActor,
    MapRegion,
)
from idleonwikibot.models.general.maps.map_station import MapStation
from idleonwikibot.overrides.constants.general.maps import FRAME_SCALE
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.general.maps.map_layout_repo import MapLayoutRepo
from idleonwikibot.repos.general.maps.map_repo import MapRepo
from idleonwikibot.repos.general.maps.scene_picture_repo import ScenePictureRepo
from idleonwikibot.repos.plumbing.assets.asset_repo import resource_records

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

    An actor whose picture the resource table holds no frames of is never a station: the game draws
    nothing for it.
    """

    place = Place("Maps", plumbing=True)

    layouts: MapLayoutRepo
    maps: MapRepo
    pictures: ScenePictureRepo

    def build(self) -> None:
        clicks = self.fact(MAP_CLICKS)
        if clicks is None:
            return
        sizes = _frame_sizes(self)
        clicked: dict[str, MapClick] = {}
        for by_type in clicks.actors.values():
            clicked.update(by_type)
        for one in self.maps.as_list:
            layout = self.layouts.get(one.internal_name)
            if layout is None:
                continue
            bound = [click for click in clicks.regions.get(str(layout.id), [])
                     if click.opens_a_menu and f"Region {click.region}" in layout.regions]
            actors = [actor for actor in layout.actors.values()
                      if actor.animations and actor.animations[0] in sizes]
            self._regions(one.id, layout, bound, actors, sizes)
            self._clicked(one.id, layout, actors, clicked)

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
            self.add(f"{index}:{instance}", MapStation(
                map=index, instance=instance, picture=actor.animations[0], actor_type=actor.type_name,
                handler=click.handler, menu=click.menu, menu2=click.menu2))
        for at, click in enumerate(bound):
            if at not in taken_regions:
                self.version.problem(f"MapStationRepo: map {index} region {click.region} ({click.handler}) "
                                     "opens a menu and covers no actor")

    def _clicked(self, index: int, layout: MapLayout, actors: list[MapPlacedActor], clicked: dict[str, MapClick]) -> None:
        for actor in actors:
            click = clicked.get(actor.animations[0])
            if click is not None and f"{index}:{actor.instance}" not in self.by_key:
                self.add(f"{index}:{actor.instance}", MapStation(
                    map=index, instance=actor.instance, picture=actor.animations[0], actor_type=actor.type_name,
                    menu=click.menu, menu2=click.menu2))
        placed = {actor.animations[0] for actor in layout.actors.values() if actor.animations}
        for made in self.pictures.as_list:
            click = clicked.get(made.picture)
            if made.map == index and click is not None and made.picture not in placed:
                self.add(f"{index}:{made.picture}", MapStation(map=index, picture=made.picture,
                                                              menu=click.menu, menu2=click.menu2))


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


def _apart(region: MapRegion, actor: MapPlacedActor, sizes: Sizes) -> float:
    """How far the actor's centre is from the region's, doubled on each axis (an order, not a length)."""
    (width, height), (x, y) = sizes[actor.animations[0]], _at(actor)
    across = x + x + width - region.x - region.x - region.width
    down = y + y + height - region.y - region.y - region.height
    return across * across + down * down
