"""Farming land rank upgrades."""

from __future__ import annotations

from idleonwikibot.facts.world_6.farming.land_ranks.farming_rules import FARMING_RULES
from idleonwikibot.models._core.plain_values import Texts, number_of, whole_of
from idleonwikibot.models.world_6.farming.land_ranks.farming_land_rank_upgrade import (
    FarmingLandRankUpgrade,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section

#: The `NinjaInfo` entries holding the upgrades, one field each, by position.
NAMES, DESCRIPTIONS, VALUES, RANKS_REQUIRED = section_indexes(
    "NinjaInfo",
    "FarmingLandRankUpgradeNames",
    "FarmingLandRankUpgradeDescriptions",
    "LankRankUpgBonus",
    "FarmingLandRankUpgradeRanksRequired",
)


class FarmingLandRankUpgradeRepo(Repository[FarmingLandRankUpgrade]):
    """`NinjaInfo[34..37]`, keyed by the upgrade's name.

    The four entries share one index. An upgrade a shorter entry does not reach
    is reported and left out rather than published with a field missing.
    """

    upgrade_lists = Section(Texts, "NinjaInfo", entries=(NAMES, DESCRIPTIONS, VALUES, RANKS_REQUIRED))
    place = Place("Farming", "Land Ranks")
    facts_optional = True

    def build(self) -> None:
        found = self.upgrade_lists
        if found is None:
            self.version.problem(
                f"NinjaInfo has no entry {RANKS_REQUIRED}; the land rank upgrades were "
                f"at {NAMES}-{RANKS_REQUIRED}. The array's layout may have changed."
            )
            return
        names, descriptions, values, ranks = (one.values for one in found)
        rules = self.fact(FARMING_RULES)
        for index, name in enumerate(names):
            curved = rules is not None and index not in rules.linear
            try:
                upgrade = FarmingLandRankUpgrade(
                    index=index,
                    name=name,
                    description=descriptions[index],
                    value=number_of(values[index]),
                    rank_required=whole_of(ranks[index]),
                    curve_most=rules.curve_most if curved and rules else None,
                    curve_half=rules.curve_half if curved and rules else None,
                )
            except (ValueError, IndexError) as error:
                self.version.problem(
                    f"NinjaInfo[{NAMES}..{RANKS_REQUIRED}] {index}: {error}"
                )
                continue
            self.add(str(upgrade.name), upgrade)
