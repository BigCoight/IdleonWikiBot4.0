"""Every map's own layout, out of the file the game ships it in."""

from __future__ import annotations

from collections.abc import Callable
from typing import Protocol

from idleonwikibot.models.general.maps.map_file import (
    MapFile,
    MapFileActor,
    MapFileCreated,
    MapFileLayer,
    MapFileRegion,
    MapFiles,
)
from idleonwikibot.models.general.maps.map_layout import (
    MapCreatedActor,
    MapLayer,
    MapLayout,
    MapPlacedActor,
    MapRegion,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section

#: What the map's own behaviour turns a terrain number into, and what the
#: `StaticBG` turns the parallax number into.
TERRAIN = "Plat{number}.png"
BACKDROP = "{number}bg.png"


class _Named(Protocol):
    """Anything a map holds that is keyed by its own name."""

    @property
    def name(self) -> str: ...


class MapLayoutRepo(Repository[MapLayout]):
    """One row per map, keyed by the name the game calls it.

    The section this reads is decoded from ``scene-<id>.mbs``, one packaged file
    per map, which nothing read until the format's own type declarations were
    taken out of the bundle. See `core.extract.maps`.

    **A file that would not decode is a problem, not an absence.** The section
    records those beside the maps that did, so a map missing from this
    repository is one the game does not ship rather than one that was quietly
    dropped.
    """

    files = Section(MapFiles, "_maps", one=True)
    place = Place("Maps")

    def build(self) -> None:
        for path, why in self.files.problems.items():
            self.version.problem(f"{path} did not decode: {why}")
        for row in self.files.maps:
            self.add(row.name, self._map(row))

    def _map(self, row: MapFile) -> MapLayout:
        ground = row.platform_from_code
        backdrop = row.background_from_code
        return MapLayout(
            id=row.id,
            name=row.name,
            width=row.width,
            height=row.height,
            tile_width=row.tile_width,
            tile_height=row.tile_height,
            ground_from_code="" if ground is None else TERRAIN.format(number=ground),
            layers=self._keyed(row.name, "layers", row.layers, _layer),
            actors=self._keyed(row.name, "actors", row.actors, _actor),
            regions=self._keyed(row.name, "regions", row.regions, _region),
            backdrop_from_code=(
                "" if backdrop is None else BACKDROP.format(number=backdrop)
            ),
            created_from_code=_created(row.created_from_code),
        )

    def _keyed[E: _Named, O](
        self, where: str, field: str, entries: list[E], build: Callable[[E], O],
    ) -> dict[str, O]:
        """One of a map's lists, keyed by each entry's own name.

        A repeated name is reported and the first kept. The three this is used
        for are unique on every map the game ships, and a build where one is not
        would otherwise lose an entry silently -- which for actors means a thing
        standing on the map that the export does not mention.
        """
        found: dict[str, O] = {}
        for one in entries:
            if one.name in found:
                self.version.problem(
                    f"{where} has two {field} called {one.name!r}; keeping the first"
                )
                continue
            found[one.name] = build(one)
        return found


def _layer(row: MapFileLayer) -> MapLayer:
    return MapLayer(
        id=row.id,
        name=row.name,
        order=row.order,
        opacity=row.opacity,
        blend_mode=row.blend_mode,
        visible=row.visible,
        kind=row.kind,
        resource_id=row.resource_id,
    )


def _actor(row: MapFileActor) -> MapPlacedActor:
    return MapPlacedActor(
        instance=row.instance_id,
        name=row.name,
        type_id=row.type_id,
        type_name=row.type_name,
        sprite_id=row.sprite_id,
        sprite_name=row.sprite_name,
        animations=row.animation_from_code,
        x=row.x,
        y=row.y,
        layer=row.layer_id,
        order_in_layer=row.order_in_layer,
        angle=row.angle,
        scale_x=row.scale_x,
        scale_y=row.scale_y,
        moved_to_from_code=row.moved_to_from_code,
        grown_from_code=row.grown_from_code,
        frame_from_code=row.frame_from_code,
        order_from_code=row.order_from_code,
        removed_from_code=row.removed_from_code,
        maybe_removed_from_code=row.maybe_removed_from_code,
        tinted_from_code=row.tinted_from_code,
        beside_from_code=[float(one) for one in row.beside_from_code],
    )


def _created(rows: list[MapFileCreated]) -> dict[str, MapCreatedActor]:
    """What a map makes as it loads, keyed by what it is and where.

    Keyed rather than listed, and keyed on the place as well as the type,
    because a map makes several of one kind -- `GrasslandaTown` makes three
    portals -- and a key of the type alone would keep one of them. The place is
    what tells them apart and is also what a reader wants to see move.
    """
    found: dict[str, MapCreatedActor] = {}
    for one in rows:
        made = MapCreatedActor(
            type_id=one.type_id,
            type_name=one.type_name,
            x=one.x,
            y=one.y,
            settings=one.settings,
        )
        found[f"{made.type_name or made.type_id} at {made.x:g},{made.y:g}"] = made
    return found


def _region(row: MapFileRegion) -> MapRegion:
    return MapRegion(
        id=row.id,
        name=row.name,
        x=row.x,
        y=row.y,
        width=row.width,
        height=row.height,
        corners=len(row.points),
    )
