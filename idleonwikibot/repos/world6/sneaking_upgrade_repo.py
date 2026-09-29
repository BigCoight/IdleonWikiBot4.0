"""NinjaUpgrade."""

from __future__ import annotations

from idleonwikibot.models.world6.sneaking_upgrade import SneakingUpgrade
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import code_fact

#: The record the facts pass writes the Coral Reef's gate under.
CORAL_UNLOCKS = "coral_ninja_unlocks"


class SneakingUpgradeRepo(Repository[SneakingUpgrade]):
    """`NinjaUpg`, keyed by the upgrade's name.

    A row from the Coral Reef's first row onwards carries the coral level that
    opens it, from `_customblocks.coral_ninja_unlocks`: the screen shows row
    ``r`` while the coral's level exceeds ``r - first_row``, so row
    ``first_row`` opens at level 1.
    """

    sections = ("NinjaUpg",)
    category = "Worlds/6"

    def build(self) -> None:
        gate = code_fact(self, CORAL_UNLOCKS)
        first_row = int(gate["first_row"]) if gate is not None else None
        for index, raw in enumerate(self.section()):
            required = (
                index - first_row + 1
                if first_row is not None and index >= first_row
                else None
            )
            try:
                row = SneakingUpgrade.from_row(raw, coral_level_required=required)
            except ValueError as error:
                self.version.problem(f"NinjaUpg row {index}: {error}")
                continue
            self.add(str(row.name), row)
