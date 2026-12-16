"""The rows of ``overrides/wiki/arcade_rotations``, typed: the first Gold Ball Shop rotation each build shows."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class ArcadeRotation(OverrideRow):
    """A build whose shop rewords bonuses, the build before it, and the first rotation it shows."""

    build: str
    before: str
    first_rotation: int
    #: What dates the rotation against the build.
    why: str


class ArcadeRotationsFile(OverrideFile):
    """``overrides/wiki/arcade_rotations``."""

    stem: ClassVar[str] = "arcade_rotations"

    build: list[ArcadeRotation] = []

    def through(self, build: str) -> int | None:
        """The last rotation that showed the wording ``build`` replaced; none where no entry dates ``build``."""
        return next((one.first_rotation - 1 for one in self.build if one.build == build), None)
