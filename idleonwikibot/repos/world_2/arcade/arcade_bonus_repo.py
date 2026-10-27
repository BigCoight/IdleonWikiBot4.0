"""ArcadeBonus."""

from __future__ import annotations

from idleonwikibot.models.world_2.arcade.arcade_bonus import ArcadeBonus
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.never_shown import NeverShown
from idleonwikibot.repos._core.places import Place


class ArcadeBonusRepo(Repository[ArcadeBonus]):
    sections = ("ArcadeShopInfo",)
    place = Place("Arcade")
    never_shown = (
        NeverShown("effect", "+{% who knows", "the game's placeholder for a bonus it has not given a name or a picture yet"),
    )

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = ArcadeBonus.from_row(raw)
            except ValueError as error:
                self.version.problem(f"ArcadeShopInfo row {index}: {error}")
                continue
            self.add(f"Bonus {index}", row)
