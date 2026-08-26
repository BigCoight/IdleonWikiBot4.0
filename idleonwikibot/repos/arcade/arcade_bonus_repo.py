"""ArcadeBonus."""

from __future__ import annotations

from idleonwikibot.models.arcade.arcade_bonus import ArcadeBonus
from idleonwikibot.repos.base import Repository


class ArcadeBonusRepo(Repository[ArcadeBonus]):
    sections = ("ArcadeShopInfo",)
    category = "Arcade"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = ArcadeBonus.from_row(raw)
            except ValueError as error:
                self.version.problem(f"ArcadeShopInfo row {index}: {error}")
                continue
            self.add(f"Bonus {index}", row)
