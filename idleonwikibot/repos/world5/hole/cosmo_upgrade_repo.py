"""The Cosmo upgrades."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.world5.hole.cosmo_upgrade import CosmoUpgrade
from idleonwikibot.repos.base import Repository


class CosmoUpgradeRepo(Repository[CosmoUpgrade]):
    """`CosmoUpgrades`, keyed by group and position.

    Three lists rather than one flat table, and the level of upgrade *i* of
    group *g* is ``save.Holes[4 + g][i]``, so both numbers are carried and the
    pair is the key.

    Keyed by the pair and not by the name: four rows in one group are all called
    `Confused Bonus` -- the game's own not-written-yet text -- and keying on the
    word would keep one of the four.
    """

    sections = ("CosmoUpgrades",)
    category = "Worlds/5/Hole"

    def build(self) -> None:
        groups: Any = self.section()
        if not isinstance(groups, list):
            self.version.problem(
                f"CosmoUpgrades is a {type(groups).__name__}, not the one list "
                f"per group this repository reads"
            )
            return
        for group, upgrades in enumerate(groups):
            for index, raw in enumerate(upgrades):
                try:
                    upgrade = CosmoUpgrade.from_row(raw, group=group, index=index)
                except ValueError as error:
                    self.version.problem(f"CosmoUpgrades[{group}][{index}]: {error}")
                    continue
                self.add(f"{group}:{index}", upgrade)
