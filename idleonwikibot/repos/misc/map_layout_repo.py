"""Every map's own layout, out of the file the game ships it in."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any, TypeVar

from idleonwikibot.models.misc.map_layout import (
    MapLayer,
    MapLayout,
    MapRegion,
    PlacedActor,
)
from idleonwikibot.repos.base import Repository

#: What the map's own behaviour turns a terrain number into.
TERRAIN = "Plat{number}.png"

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
    category = "Misc"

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


def _actor(row: dict[str, Any]) -> PlacedActor:
    return PlacedActor(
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
    )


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
