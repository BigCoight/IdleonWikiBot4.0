"""Farming land rank upgrades."""

from __future__ import annotations

from idleonwikibot.models.world6.farming_land_rank_upgrade import FarmingLandRankUpgrade
from idleonwikibot.repos.base import Repository

#: The `NinjaInfo` entries holding the upgrades, one field each, by position.
NAMES, DESCRIPTIONS, VALUES, RANKS_REQUIRED = 34, 35, 36, 37


class FarmingLandRankUpgradeRepo(Repository[FarmingLandRankUpgrade]):
    """`NinjaInfo[34..37]`, keyed by the upgrade's name.

    The four entries share one index. An upgrade a shorter entry does not reach
    is reported and left out rather than published with a field missing.
    """

    sections = ("NinjaInfo",)
    category = "Worlds/6"

    def build(self) -> None:
        section = self.section()
        if len(section) <= RANKS_REQUIRED:
            self.version.problem(
                f"NinjaInfo has {len(section)} entries; the land rank upgrades were "
                f"at {NAMES}-{RANKS_REQUIRED}. The array's layout may have changed."
            )
            return
        names, descriptions, values, ranks = (
            section[entry] for entry in (NAMES, DESCRIPTIONS, VALUES, RANKS_REQUIRED)
        )
        for index, name in enumerate(names):
            try:
                upgrade = FarmingLandRankUpgrade(
                    index=index,
                    name=name,
                    description=descriptions[index],
                    value=values[index],
                    rank_required=ranks[index],
                )
            except (ValueError, IndexError) as error:
                self.version.problem(
                    f"NinjaInfo[{NAMES}..{RANKS_REQUIRED}] {index}: {error}"
                )
                continue
            self.add(str(upgrade.name), upgrade)
