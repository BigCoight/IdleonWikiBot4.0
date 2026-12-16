"""The rows of ``overrides/layout/places``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class PlacesArea(OverrideRow):
    """A row of ``[[area]]``."""

    name: str
    title: str | None = None
    systems: list[str]
    subsystems: dict[str, list[str]] = {}
    shared: bool = False
    family: str | None = None


class PlacesFile(OverrideFile):
    """``overrides/layout/places``."""

    stem: ClassVar[str] = "places"

    area: list[PlacesArea] = []
    #: System -> the map station whose screen opens it, where the station is named otherwise.
    opened_by: dict[str, str] = {}
