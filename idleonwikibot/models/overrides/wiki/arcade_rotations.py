"""The rows of ``overrides/wiki/arcade_rotations``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile
from idleonwikibot.models.world_2.arcade.arcade_rotation import ArcadeRotation


class ArcadeRotationsFile(OverrideFile):
    """``overrides/wiki/arcade_rotations``."""

    stem: ClassVar[str] = "arcade_rotations"

    build: list[ArcadeRotation] = []
