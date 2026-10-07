"""``Module:Area/data.json``: every map, and where the world map draws it.

- **Worlds**: each world's name, its map picture on the wiki, and the
  picture's size.
- **Nodes**: the two glyphs the world map writes its nodes in, and their files.
- **Areas** (`MapRepo`, `MapPortalRepo`, `StarChartConstellationRepo`): each map
  in the game's order, with its world, and, where the world map draws it, the
  node's glyph and the glyph's top-left corner on the picture. A map whose node
  waits for the unlock says so; a map holding a constellation names it.

``Module:Area``, ``Module:AreaMapDisplay`` and ``Module:Areas`` read it. The
wiki's labels for the areas (``BT``, ``B1``), its links and its own spellings
are on ``Data:Area Notes``.

A map is left out when the game gives it no name of its own: the name table
repeats the file's name (``JungleZ``, ``TutorialA``), or writes a placeholder
(``Unused``, ``fillername``), or the slot is padding.
"""

from __future__ import annotations

import functools
from typing import Any

from idleonwikibot.core.wiki import star_charts, world_maps
from idleonwikibot.core.wiki.data_page import NOTICE
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.misc.map_portal_repo import MapPortalRepo
from idleonwikibot.repos.misc.map_repo import MapRepo
from idleonwikibot.repos.misc.star_chart_constellation_repo import (
    StarChartConstellationRepo,
)
from idleonwikibot.repos.overrides import maps_per_world, worlds

#: Names the game writes for a slot that is not a map yet.
PLACEHOLDERS = frozenset({"Unused", "fillername"})

#: The size of every world's picture, the game's ``UImap`` size.
PICTURE = (811, 433)


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ").strip()


def _payload(source: Source, version: str) -> dict[str, Any]:
    """Every named map, and its node on the world map."""
    per_world = maps_per_world()
    positions = source.repo(MapPortalRepo)
    constellations = {
        int(one.map_index): _constellation(key)
        for key, one in source.repo(StarChartConstellationRepo).items()
    }
    areas: list[dict[str, Any]] = []
    for one in source.repo(MapRepo).as_list:
        name = said(one.name)
        if not name or name == one.internal_name or name in PLACEHOLDERS or one.internal_name == "Z":
            continue
        index = int(one.id)
        row: dict[str, Any] = {"map": index, "name": name, "world": index // per_world + 1}
        place = positions.get(str(index))
        if place is not None and place.world_map_label_x is not None:
            glyph = world_maps.glyph_for(index, per_world)
            x, y = world_maps.node_at(
                int(place.world_map_label_x), int(place.world_map_label_y or 0), glyph
            )
            row |= {"node": "town" if glyph is world_maps.TOWN else "area", "x": x, "y": y}
            if place.world_map_unlock_only:
                row["unlockOnly"] = True
        if index in constellations:
            row["constellation"] = constellations[index]
        areas.append(row)
    names = worlds()
    return {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "worlds": [
            {
                "world": world,
                "name": names[world - 1],
                "file": file,
                "anchor": world_maps.ANCHORS[world],
                "width": PICTURE[0],
                "height": PICTURE[1],
            }
            for world, file in world_maps.FILES.items()
        ],
        "nodes": {
            "area": _glyph(world_maps.AREA),
            "town": _glyph(world_maps.TOWN),
            "constellation": {
                "file": "Constellation %s.png",
                "width": star_charts.FRAME,
                "height": star_charts.FRAME,
            },
        },
        "areas": areas,
    }


def _glyph(glyph: world_maps.Glyph) -> dict[str, Any]:
    return {"file": glyph.file, "width": glyph.box[2], "height": glyph.box[3]}


def _constellation(key: str) -> str:
    """``A1`` as the game names it in its dialogue: ``A-1``."""
    letters = key.rstrip("0123456789")
    return f"{letters}-{key[len(letters):]}"


class Area(Subject):
    """``Module:Area/data.json``'s rows as data-only tables, and its other keys as
    the values of ``values``: ``Module:Area`` draws them itself."""

    worlds = Table("_worlds_rows", key="name", notes=False)
    areas = Table("_areas_rows", key="name", notes=False)
    values = Table("_no_rows", key="key", notes=False, values="_page_values")

    @functools.cached_property
    def _built(self) -> dict[str, Any]:
        found = _payload(self.source, self.version)
        found.pop("_generated", None)
        return found

    def _found(self) -> dict[str, Any]:
        return self._built

    def _worlds_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["worlds"])

    def _areas_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["areas"])

    def _no_rows(self) -> list[dict[str, Any]]:
        return []

    def _page_values(self) -> dict[str, Any]:
        found = self._found()
        return {name: found[name] for name in ("nodes",)}

    def module_keys(self) -> dict[str, Any]:
        """The keys the module drew from before it read the tables, kept until
        the module reading the tables is live."""
        return dict(self._found())
