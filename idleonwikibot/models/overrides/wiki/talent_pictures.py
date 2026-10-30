"""The rows of ``overrides/wiki/talent_pictures``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class TalentPicturesPicture(OverrideRow):
    """A row of ``[[picture]]``."""

    talent: str
    file: str | None = None
    evidence: str
    asset: str | None = None


class TalentPicturesFile(OverrideFile):
    """``overrides/wiki/talent_pictures``."""

    stem: ClassVar[str] = "talent_pictures"

    picture: list[TalentPicturesPicture] = []
