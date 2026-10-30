"""The rows of ``overrides/wiki/world_feature_pictures``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class WorldFeaturePicturesPicture(OverrideRow):
    """A row of ``[[picture]]``."""

    area: str
    feature: str
    file: str | None = None
    link: str | None = None
    asset: str | None = None
    none: bool | None = None


class WorldFeaturePicturesFile(OverrideFile):
    """``overrides/wiki/world_feature_pictures``."""

    stem: ClassVar[str] = "world_feature_pictures"

    picture: list[WorldFeaturePicturesPicture] = []
