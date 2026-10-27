"""The Fountain's upgrades."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.world_5.the_caverns.fountain.fountain_upgrade import (
    FountainUpgrade,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.the_caverns.holes_info import SECTION, entries

#: The `HolesInfo` entry listing the upgrades that cannot be marbleized, each
#: written ``"<group>_<index>"``.
NOT_MARBLEIZED = section_index("HolesInfo", "Holes2")


class FountainUpgradeRepo(Repository[FountainUpgrade]):
    """`HoleFountUPG`, keyed by group and position.

    The section is three lists of upgrades rather than one flat table, and every
    rule that reads it indexes by both the group and the position -- the level
    of upgrade *i* of group *g* is ``save.Holes[31][g][i]`` -- so both are
    carried and the pair is the key.

    Keyed by the pair and not by the name: `Currency Booster I` and its numbered
    siblings repeat across groups, and keying on the word would lose the repeats
    to a collision.

    Whether an upgrade can be marbleized comes from `HolesInfo[76]`.
    """

    sections = ("HoleFountUPG", SECTION)
    columns_from = "HoleFountUPG"
    place = Place("The Caverns", "Fountain")

    def build(self) -> None:
        groups: Any = self.section("HoleFountUPG")
        found = entries(self, NOT_MARBLEIZED)
        excluded = {str(one) for one in found[0]} if found else set()
        if not isinstance(groups, list):
            self.version.problem(
                f"HoleFountUPG is a {type(groups).__name__}, not the one list "
                f"per group this repository reads"
            )
            return
        for group, upgrades in enumerate(groups):
            for index, raw in enumerate(upgrades):
                try:
                    upgrade = FountainUpgrade.from_row(
                        raw,
                        group=group,
                        index=index,
                        can_marbleize=f"{group}_{index}" not in excluded,
                    )
                except ValueError as error:
                    self.version.problem(f"HoleFountUPG[{group}][{index}]: {error}")
                    continue
                self.add(f"{group}:{index}", upgrade)
