"""The first Arcade Shop rotation each build shows, as ``overrides/wiki/arcade_rotations.toml`` keeps it."""

from __future__ import annotations

from idleonwikibot.models._core.override_row import OverrideRow


class ArcadeRotation(OverrideRow):
    """A build whose shop rewords bonuses, the build before it, and the first rotation it shows."""

    build: str
    before: str
    first_rotation: int
    #: What dates the rotation against the build.
    why: str
