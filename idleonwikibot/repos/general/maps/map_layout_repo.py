"""Every map's own layout, out of the file the game ships it in."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any, TypeVar

from idleonwikibot.models.general.maps.map_layout import (
    MapCreatedActor,
    MapLayer,
    MapLayout,
    MapPlacedActor,
    MapRegion,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: What the map's own behaviour turns a terrain number into, and what the
#: `StaticBG` turns the parallax number into.
TERRAIN = "Plat{number}.png"
BACKDROP = "{number}bg.png"

#: Anything a map holds that is keyed by its own name.
Named = TypeVar("Named")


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

    sections = ("_maps",)
    place = Place("Maps")

    def build(self) -> None:
        payload = self.section("_maps")
        if not isinstance(payload, dict):
            self.version.problem(
                "The map section is not the object this expects, so no map "
                "could be read out of it"
            )
            return
        for path, why in (payload.get("problems") or {}).items():
            self.version.problem(f"{path} did not decode: {why}")
        for row in payload.get("maps") or []:
            self.add(str(row["name"]), self._map(row))

    def _map(self, row: dict[str, Any]) -> MapLayout:
        ground = row.get("platformFromCode")
        backdrop = row.get("backgroundFromCode")
        return MapLayout(
            id=row["id"],
            name=row["name"],
            width=row["width"],
            height=row["height"],
            tile_width=row.get("tileWidth", 0),
            tile_height=row.get("tileHeight", 0),
            ground_from_code="" if ground is None else TERRAIN.format(number=ground),
            layers=self._keyed(row, "layers", _layer),
            actors=self._keyed(row, "actors", _actor),
            regions=self._keyed(row, "regions", _region),
            backdrop_from_code=(
                "" if backdrop is None else BACKDROP.format(number=backdrop)
            ),
            created_from_code=_created(row),
        )

    def _keyed(
        self,
        row: dict[str, Any],
        field: str,
        build: Callable[[dict[str, Any]], Named],
    ) -> dict[str, Named]:
        """One of a map's lists, keyed by each entry's own name.

        A repeated name is reported and the first kept. The three this is used
        for are unique on every map the game ships, and a build where one is not
        would otherwise lose an entry silently -- which for actors means a thing
        standing on the map that the export does not mention.
        """
        found: dict[str, Named] = {}
        for one in row.get(field) or []:
            name = str(one["name"])
            if name in found:
                self.version.problem(
                    f"{row['name']} has two {field} called {name!r}; keeping the first"
                )
                continue
            found[name] = build(one)
        return found


def _layer(row: dict[str, Any]) -> MapLayer:
    return MapLayer(
        id=row["id"],
        name=row["name"],
        order=row["order"],
        opacity=row.get("opacity", 100),
        blend_mode=row.get("blendMode", ""),
        visible=row.get("visible", True),
        kind=row.get("kind", ""),
        resource_id=row.get("resourceId"),
    )


def _actor(row: dict[str, Any]) -> MapPlacedActor:
    return MapPlacedActor(
        instance=row["instanceId"],
        name=row["name"],
        type_id=row["typeId"],
        type_name=row.get("typeName", ""),
        sprite_id=row.get("spriteId"),
        sprite_name=row.get("spriteName", ""),
        animations=list(row.get("animationFromCode") or []),
        x=row["x"],
        y=row["y"],
        layer=row["layerId"],
        order_in_layer=row["orderInLayer"],
        angle=row.get("angle", 0.0),
        scale_x=row.get("scaleX", 1.0),
        scale_y=row.get("scaleY", 1.0),
        moved_to_from_code=list(row.get("movedToFromCode") or []),
        grown_from_code=list(row.get("grownFromCode") or []),
        frame_from_code=row.get("frameFromCode"),
        order_from_code=row.get("orderFromCode", ""),
        removed_from_code=row.get("removedFromCode", ""),
        maybe_removed_from_code=row.get("maybeRemovedFromCode", ""),
        tinted_from_code=row.get("tintedFromCode"),
        beside_from_code=list(row.get("besideFromCode") or []),
    )


def _created(row: dict[str, Any]) -> dict[str, MapCreatedActor]:
    """What a map makes as it loads, keyed by what it is and where.

    Keyed rather than listed, and keyed on the place as well as the type,
    because a map makes several of one kind -- `GrasslandaTown` makes three
    portals -- and a key of the type alone would keep one of them. The place is
    what tells them apart and is also what a reader wants to see move.
    """
    found: dict[str, MapCreatedActor] = {}
    for one in row.get("createdFromCode") or []:
        made = MapCreatedActor(
            type_id=one["typeId"],
            type_name=one.get("typeName", ""),
            x=one.get("x", 0.0),
            y=one.get("y", 0.0),
            settings=list(one.get("settings") or []),
        )
        found[f"{made.type_name or made.type_id} at {made.x:g},{made.y:g}"] = made
    return found


def _region(row: dict[str, Any]) -> MapRegion:
    return MapRegion(
        id=row["id"],
        name=row["name"],
        x=row.get("x", 0),
        y=row.get("y", 0),
        width=row.get("width", 0),
        height=row.get("height", 0),
        corners=len(row.get("points") or []),
    )
