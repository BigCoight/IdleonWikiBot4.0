"""The Coral Kid's upgrades."""

from __future__ import annotations

from idleonwikibot.core.text import nth
from idleonwikibot.facts.world_7.coral_reef.coral_rules import CORAL_RULES
from idleonwikibot.models._core.plain_values import Texts, values_by_position
from idleonwikibot.models.world_7.coral_reef.coral_kid.coral_kid_upgrade import (
    CoralKidUpgrade,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place

#: Which entry of `Spelunky` holds the upgrades' text.
SPELUNKY_ROW = section_index("Spelunky", "CoralKidUpgradeSpelunkyRow")


class CoralKidUpgradeRepo(Repository[CoralKidUpgrade]):
    """`Spelunky[25]`, keyed by the upgrade's position, with each upgrade's
    numbers from `CoralRulesFacts` joined on by position."""

    sections = ("Spelunky",)
    spelunky_lists = Section(Texts, "Spelunky")
    columns_from = "Spelunky"
    place = Place("Coral Reef", "Coral Kid")

    def build(self) -> None:
        rules = self.fact(CORAL_RULES)
        section = values_by_position(self.spelunky_lists)
        if len(section) <= SPELUNKY_ROW:
            self.version.problem(
                f"Spelunky has {len(section)} entries; the Coral Kid upgrades were "
                f"at {SPELUNKY_ROW}. The list's layout may have changed."
            )
            return
        texts = section[SPELUNKY_ROW]
        if rules is not None and not (
            len(texts) == len(rules.kid_bonuses) == len(rules.kid_level_growth)
            and len(texts) <= len(rules.kid_unlock_levels)
        ):
            self.version.problem(
                f"Spelunky[{SPELUNKY_ROW}] holds {len(texts)} Coral Kid upgrades and "
                f"the code {len(rules.kid_bonuses)} bonuses, "
                f"{len(rules.kid_level_growth)} growths and "
                f"{len(rules.kid_unlock_levels)} unlock levels; joined by position"
            )
        for index, text in enumerate(texts):
            try:
                upgrade = CoralKidUpgrade(
                    index=index,
                    description=text,
                    cost_growth=nth(rules.kid_level_growth, index) if rules else None,
                    bonus=nth(rules.kid_bonuses, index) if rules else None,
                    unlock_level=nth(rules.kid_unlock_levels, index) if rules else None,
                )
            except ValueError as error:
                self.version.problem(f"Spelunky[{SPELUNKY_ROW}][{index}]: {error}")
                continue
            self.add(str(index), upgrade)
