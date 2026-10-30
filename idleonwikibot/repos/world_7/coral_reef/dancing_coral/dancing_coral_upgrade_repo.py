"""The Dancing Coral's upgrades."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts, number_of, values_by_position
from idleonwikibot.models.world_7.coral_reef.dancing_coral.dancing_coral_upgrade import (
    DancingCoralUpgrade,
)
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place

#: The entries of `Spelunky` holding the upgrades, in step. The game's own
#: logic annotates the first `DancingCoralCOST` and the third
#: `DancingCoralBonus`.
COSTS, BONUSES, PER_LEVEL = section_indexes(
    "Spelunky", "DancingCoralCOST", "DancingCoralUpgradeBonuses", "DancingCoralBonus"
)

#: The `TowerInfo` row of the shrine upgrade 0 raises; upgrade *i* raises row
#: `FIRST_SHRINE + i`. Column 0 is the shrine's name.
FIRST_SHRINE = section_column(18)
SHRINE_NAME = section_column(0)


class DancingCoralUpgradeRepo(Repository[DancingCoralUpgrade]):
    """`Spelunky[22..24]` with the shrine names of `TowerInfo`, keyed by position.

    **All nine are published.** The last three read `+{% who knows` and name
    shrines the game has not given a coral bonus yet, but they carry costs and a
    shrine of their own, so they are rows the game ships rather than padding.
    """

    sections = ("Spelunky", "TowerInfo")
    spelunky_lists = Section(Texts, "Spelunky")
    tower_info_lists = Section(Texts, "TowerInfo")
    place = Place("Coral Reef", "Dancing Coral")

    def build(self) -> None:
        section = values_by_position(self.spelunky_lists)
        towers = values_by_position(self.tower_info_lists)
        if len(section) <= PER_LEVEL:
            self.version.problem(
                f"Spelunky has {len(section)} entries; the Dancing Coral upgrades "
                f"were at {COSTS} to {PER_LEVEL}. The list's layout may have changed."
            )
            return

        costs, bonuses, per_level = section[COSTS], section[BONUSES], section[PER_LEVEL]
        reach = min(len(costs), len(bonuses), len(per_level))
        if len({len(costs), len(bonuses), len(per_level)}) > 1:
            self.version.problem(
                f"Spelunky[{COSTS}], [{BONUSES}] and [{PER_LEVEL}] hold "
                f"{len(costs)}, {len(bonuses)} and {len(per_level)} values; only "
                f"the first {reach} are read together"
            )

        for index in range(reach):
            try:
                coral = DancingCoralUpgrade(
                    index=index,
                    cost=number_of(costs[index]),
                    bonus=bonuses[index],
                    bonus_per_level=number_of(per_level[index]),
                    shrine=towers[FIRST_SHRINE + index][SHRINE_NAME],
                )
            except (ValueError, IndexError) as error:
                self.version.problem(f"Spelunky[{COSTS}][{index}]: {error}")
                continue
            self.add(str(index), coral)
