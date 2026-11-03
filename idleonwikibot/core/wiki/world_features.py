"""The wiki's names, pages and pictures for the rows of the Worlds tables, where no rule gives them.

A row's key is the one ``Module:Worlds`` and its notes name it by (:func:`feature_key`). Its wiki
picture is ``overrides/wiki/world_feature_pictures.toml``'s, where the module's rule names another
file or none; a row of another kind than a station takes its wiki name and page from
``overrides/wiki/world_feature_names.toml``'s ``[[feature]]``, a station (:class:`StationName`) from
its ``[[station]]`` entry matching it most closely, else its click's name as words, marked
``unnamed`` for the wiki to list.
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Self

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.asset_files import asset_file
from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.general.maps.map_station import MapStation
from idleonwikibot.models.overrides.wiki.world_feature_names import WorldFeatureNamesFile
from idleonwikibot.models.overrides.wiki.world_feature_pictures import (
    WorldFeaturePicturesFile,
    WorldFeaturePicturesPicture,
)
from idleonwikibot.repos._core.overrides.files import override_file


def feature_key(feature: Mapping[str, Json]) -> str:
    """A feature's key, as Module:Worlds and its notes name it: ``vendor``, ``portal <world>``, a
    station's picture, else its name."""
    kind = feature["kind"]
    if kind == "vendor":
        return "vendor"
    if kind == "portal":
        return f"portal {feature['name']}"
    return str(feature["sprite"] if kind == "sprite" else feature.get("name"))


def _picture_fields(entry: WorldFeaturePicturesPicture) -> dict[str, Json]:
    if entry.none:
        return {"noPicture": True}
    found: dict[str, Json] = {}
    if entry.file is not None:
        found["file"] = entry.file
    elif entry.asset is not None:
        found["file"] = asset_file(entry.asset)
    if entry.link is not None:
        found["link"] = entry.link
    return found


def _extras() -> dict[tuple[str, str], dict[str, Json]]:
    """Each row's wiki picture, and a row of another kind's wiki name and page, by area and row key."""
    found: dict[tuple[str, str], dict[str, Json]] = {}
    for entry in override_file(WorldFeaturePicturesFile).picture:
        found.setdefault((entry.area, entry.feature), {}).update(_picture_fields(entry))
    for named in override_file(WorldFeatureNamesFile).feature:
        found.setdefault((named.area, named.feature), {}).update(
            {"label": named.name, **({"page": named.page} if named.page is not None else {})})
    return found


def feature_extras(area: str, feature: Mapping[str, Json]) -> dict[str, Json]:
    """What the wiki gives a row of ``area`` beyond its kind's rule: ``file`` and ``link`` or
    ``noPicture``; ``label`` and ``page`` for a row of another kind than a station."""
    return dict(_extras().get((area, feature_key(feature)), {}))


class StationName(Shown[MapStation]):
    """A station's wiki name, page and picture: ``elsewhere`` where another row draws it."""

    name: str
    page: str | None = None
    elsewhere: bool = False
    unnamed: bool = False
    file: str | None = None
    link: str | None = None
    no_picture: bool = False

    @classmethod
    def of(cls, one: MapStation, source: Source) -> Self:
        entry = override_file(WorldFeatureNamesFile).named(one)
        picture = _extras().get((str(one.area), one.picture), {})
        file, link = picture.get("file"), picture.get("link")
        return cls(
            name=one.click_name if entry is None else entry.name,
            page=None if entry is None else entry.page,
            elsewhere=entry is not None and entry.elsewhere is not None,
            unnamed=entry is None,
            file=file if isinstance(file, str) else None,
            link=link if isinstance(link, str) else None,
            no_picture=picture.get("noPicture") is True)
