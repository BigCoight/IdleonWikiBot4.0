"""DreamChallenge."""

from __future__ import annotations

from idleonwikibot.models.world_3.equinox.equinox_clouds.equinox_challenge import (
    EquinoxChallenge,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class EquinoxChallengeRepo(Repository[EquinoxChallenge]):
    sections = ("DreamChallenge",)
    place = Place("Equinox", "Equinox Clouds")

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = EquinoxChallenge.from_row(raw)
            except ValueError as error:
                self.version.problem(f"DreamChallenge row {index}: {error}")
                continue
            self.add(f"{index}", row)
