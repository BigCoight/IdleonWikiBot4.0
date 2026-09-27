"""The Coral Kid's upgrades."""

from __future__ import annotations

from idleonwikibot.models.world7.coral_kid_upgrade import CoralKidUpgrade
from idleonwikibot.repos.base import Repository

#: Which entry of `Spelunky` holds the upgrades' text.
SPELUNKY_ROW = 25


class CoralKidUpgradeRepo(Repository[CoralKidUpgrade]):
    """`Spelunky[25]`, keyed by the upgrade's position."""

    sections = ("Spelunky",)
    category = "Worlds/7"

    def build(self) -> None:
        section = self.section()
        if len(section) <= SPELUNKY_ROW:
            self.version.problem(
                f"Spelunky has {len(section)} entries; the Coral Kid upgrades were "
                f"at {SPELUNKY_ROW}. The list's layout may have changed."
            )
            return
        for index, text in enumerate(section[SPELUNKY_ROW]):
            try:
                upgrade = CoralKidUpgrade(index=index, description=text)
            except ValueError as error:
                self.version.problem(f"Spelunky[{SPELUNKY_ROW}][{index}]: {error}")
                continue
            self.add(str(index), upgrade)
