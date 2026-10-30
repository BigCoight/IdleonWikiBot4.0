"""The rows of ``overrides/names/arcade_buckets``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class ArcadeBucketsBucket(OverrideRow):
    """A row of ``[[bucket]]``."""

    tier: int
    name: str


class ArcadeBucketsFile(OverrideFile):
    """``overrides/names/arcade_buckets``."""

    stem: ClassVar[str] = "arcade_buckets"

    bucket: list[ArcadeBucketsBucket] = []
