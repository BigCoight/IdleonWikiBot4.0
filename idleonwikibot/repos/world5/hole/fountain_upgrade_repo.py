"""The Fountain's upgrades."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.world5.hole.fountain_upgrade import FountainUpgrade
from idleonwikibot.repos.base import Repository


class FountainUpgradeRepo(Repository[FountainUpgrade]):
    """`HoleFountUPG`, keyed by group and position.

    The section is three lists of upgrades rather than one flat table, and every
    rule that reads it indexes by both the group and the position -- the level
    of upgrade *i* of group *g* is ``save.Holes[31][g][i]`` -- so both are
    carried and the pair is the key.

    Keyed by the pair and not by the name: `Currency Booster I` and its numbered
    siblings repeat across groups, and keying on the word would lose the repeats
    to a collision.
    """

    sections = ("HoleFountUPG",)
    category = "Worlds/5/Hole"

    def build(self) -> None:
        groups: Any = self.section()
        if not isinstance(groups, list):
            self.version.problem(
                f"HoleFountUPG is a {type(groups).__name__}, not the one list "
                f"per group this repository reads"
            )
            return
        for group, upgrades in enumerate(groups):
            for index, raw in enumerate(upgrades):
                try:
                    upgrade = FountainUpgrade.from_row(raw, group=group, index=index)
                except ValueError as error:
                    self.version.problem(f"HoleFountUPG[{group}][{index}]: {error}")
                    continue
                self.add(f"{group}:{index}", upgrade)
