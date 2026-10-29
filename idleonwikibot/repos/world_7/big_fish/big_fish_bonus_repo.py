"""Big Fish bonuses."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts, values_by_position
from idleonwikibot.models.world_7.big_fish.big_fish_bonus import BigFishBonus
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place

#: Which entry of the ragged Spelunky array holds these, and how it is delimited.
SPELUNKY_ROW = section_index("Spelunky", "BigFishCost")
DELIMITER = ","


class BigFishBonusRepo(Repository[BigFishBonus]):
    sections = ("Spelunky",)
    spelunky_lists = Section(Texts, "Spelunky")
    place = Place("Big Fish")
    #: Not the section's own entries: entry 18, each one comma-separated. Stated
    #: here as well as in the loop below so that anything asking where a row came
    #: from reads it from the class rather than from the body of `build`.
    row_path = (SPELUNKY_ROW, DELIMITER)

    def build(self) -> None:
        section = values_by_position(self.spelunky_lists)
        if len(section) <= SPELUNKY_ROW:
            self.version.problem(
                f"Spelunky has {len(section)} entries; Big Fish bonuses were at "
                f"{SPELUNKY_ROW}. The array's layout may have changed."
            )
            return
        for index, entry in enumerate(section[SPELUNKY_ROW]):
            try:
                bonus = BigFishBonus.from_row(str(entry).split(DELIMITER))
            except ValueError as error:
                self.version.problem(f"Spelunky[{SPELUNKY_ROW}][{index}]: {error}")
                continue
            self.add(bonus.name, bonus)
