"""DreamChallenge."""

from __future__ import annotations

from idleonwikibot.models.world_3.equinox.equinox_clouds.equinox_challenge import (
    EquinoxChallenge,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class EquinoxChallengeRepo(Repository[EquinoxChallenge]):
    rows = Section(EquinoxChallenge, "DreamChallenge")
    place = Place("Equinox", "Equinox Clouds")

    def build(self) -> None:
        self.add_rows(self.rows)
