"""ArcadeBonus."""

from __future__ import annotations

from idleonwikibot.models.world_2.arcade.arcade_bonus import ArcadeBonus
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.never_shown import NeverShown
from idleonwikibot.repos._core.places import Place


class ArcadeBonusRepo(Repository[ArcadeBonus]):
    rows = Section(ArcadeBonus, "ArcadeShopInfo")
    place = Place("Arcade")
    never_shown = (
        NeverShown("effect", "+{% who knows", "the game's placeholder for a bonus it has not given a name or a picture yet"),
    )

    def build(self) -> None:
        for index, row in self.rows.items():
            self.add(f"Bonus {index}", row)
