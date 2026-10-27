"""CaptainBonus."""

from __future__ import annotations

from idleonwikibot.models.world_5.sailing.captains.sailing_captain_bonus import (
    SailingCaptainBonus,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class SailingCaptainBonusRepo(Repository[SailingCaptainBonus]):
    sections = ("CaptainBonuses",)
    place = Place("Sailing", "Captains")

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = SailingCaptainBonus.from_row(raw)
            except ValueError as error:
                self.version.problem(f"CaptainBonuses row {index}: {error}")
                continue
            self.add(f"{index}", row)
