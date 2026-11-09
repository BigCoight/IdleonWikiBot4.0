"""The Clamworks promotion bonuses."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts, values_by_position
from idleonwikibot.models.world_7.the_clamworks.clamworks_promotion import (
    ClamworksPromotion,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place

#: Which entry of `Spelunky` holds the bonuses.
SPELUNKY_ROW = section_index("Spelunky", "ClamworksPromotionSpelunkyRow")


class ClamworksPromotionRepo(Repository[ClamworksPromotion]):
    """`Spelunky[30]`, keyed by the bonus's position."""

    sections = ("Spelunky",)
    spelunky_lists = Section(Texts, "Spelunky")
    place = Place("The Clamworks")

    def build(self) -> None:
        section = values_by_position(self.spelunky_lists)
        if len(section) <= SPELUNKY_ROW:
            self.version.problem(
                f"Spelunky has {len(section)} entries; the Clamworks promotions were "
                f"at {SPELUNKY_ROW}. The list's layout may have changed."
            )
            return
        for index, text in enumerate(section[SPELUNKY_ROW]):
            try:
                promotion = ClamworksPromotion(index=index, promotion=index + 1, bonus=text)
            except ValueError as error:
                self.version.problem(f"Spelunky[{SPELUNKY_ROW}][{index}]: {error}")
                continue
            self.add(str(index), promotion)
