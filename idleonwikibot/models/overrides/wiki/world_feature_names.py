"""The rows of ``overrides/wiki/world_feature_names``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import (
    MatchedRow,
    OverrideFile,
    OverrideRow,
    most_specific,
)
from idleonwikibot.models.general.maps.map_station import MapStation


class WorldFeatureNamesStation(MatchedRow):
    """A row of ``[[station]]``: the wiki's name and page for the stations it matches."""

    matched_on: ClassVar[tuple[str, ...]] = ("area", "picture", "handler", "menu", "menu2")

    name: str
    page: str | None = None
    menu: float | None = None
    menu2: float | None = None
    handler: str | None = None
    picture: str | None = None
    area: str | None = None
    elsewhere: str | None = None


class WorldFeatureNamesFeature(OverrideRow):
    """A row of ``[[feature]]``: the wiki's name and page for one area's row of another kind."""

    area: str
    feature: str
    name: str
    page: str | None = None


class WorldFeatureNamesFile(OverrideFile):
    """``overrides/wiki/world_feature_names``."""

    stem: ClassVar[str] = "world_feature_names"

    station: list[WorldFeatureNamesStation] = []
    feature: list[WorldFeatureNamesFeature] = []

    def named(self, station: MapStation) -> WorldFeatureNamesStation | None:
        """The entry naming a station (:func:`most_specific`)."""
        return most_specific(self.station, station)
