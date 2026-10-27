"""The Cosmo upgrades."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.world_5.the_caverns.cosmo_upgrades.cosmo_upgrade import (
    CosmoUpgrade,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place

#: The first of the `HolesInfo` entries holding each group's enhance caps
#: (``EnhanceMaxLV``: ``HolesInfo[56 + group][index]``).
ENHANCE_MAX = section_index("HolesInfo", "EnhanceMaxLV")


class CosmoUpgradeRepo(Repository[CosmoUpgrade]):
    """`CosmoUpgrades`, keyed by group and position.

    Three lists rather than one flat table, and the level of upgrade *i* of
    group *g* is ``save.Holes[4 + g][i]``, so both numbers are carried and the
    pair is the key.

    Keyed by the pair and not by the name: four rows in one group are all called
    `Confused Bonus` -- the game's own not-written-yet text -- and keying on the
    word would keep one of the four.

    An upgrade's enhance cap is read from `HolesInfo[56 + group]` at its
    position; one the list does not reach has none.
    """

    sections = ("CosmoUpgrades", "HolesInfo")
    columns_from = "CosmoUpgrades"
    place = Place("The Caverns", "Cosmo Upgrades")

    def build(self) -> None:
        groups: Any = self.section("CosmoUpgrades")
        holes = self.section("HolesInfo")
        if not isinstance(groups, list):
            self.version.problem(
                f"CosmoUpgrades is a {type(groups).__name__}, not the one list "
                f"per group this repository reads"
            )
            return
        for group, upgrades in enumerate(groups):
            for index, raw in enumerate(upgrades):
                try:
                    caps = holes[ENHANCE_MAX + group] if ENHANCE_MAX + group < len(holes) else []
                    upgrade = CosmoUpgrade.from_row(
                        raw,
                        group=group,
                        index=index,
                        enhance_max_level=caps[index] if index < len(caps) else None,
                    )
                except ValueError as error:
                    self.version.problem(f"CosmoUpgrades[{group}][{index}]: {error}")
                    continue
                self.add(f"{group}:{index}", upgrade)
