"""NinjaUpgrade."""

from __future__ import annotations

from idleonwikibot.facts.world_6.sneaking.coral_unlocks import CORAL_UNLOCKS
from idleonwikibot.facts.world_6.sneaking.sneaking_upgrade_gates import (
    SNEAKING_UPGRADE_GATES,
)
from idleonwikibot.facts.world_6.sneaking.sneaking_upgrade_open import (
    SNEAKING_UPGRADE_OPEN,
)
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_6.sneaking.sneaking_upgrade import SneakingUpgrade
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place

#: The column of ``NinjaUpg`` naming the row whose first level opens this one.
NEEDS_COLUMN = section_column(9)
#: The column holding the upgrade's name.
NAME_COLUMN = section_column(4)


class SneakingUpgradeRepo(Repository[SneakingUpgrade]):
    """`NinjaUpg`, keyed by the upgrade's name.

    A row from the Coral Reef's first row onwards carries the coral level that
    opens it, from `_customblocks.coral_ninja_unlocks`: the screen shows row
    ``r`` while the coral's level exceeds ``r - first_row``, so row
    ``first_row`` opens at level 1.

    Every other row is open once the row its column 9 names has a level; four
    of those columns are rewritten by a Sneak Mastery rank
    (`sneaking_upgrade_gates`), and the one open row needs nothing
    (`sneaking_upgrade_open`). Each row carries its prerequisite and the rank
    that gives it, and its place in the table, which the repository's own
    order loses where the game's unfinished row is left out.
    """

    upgrade_rows = Section(Texts, "NinjaUpg")
    place = Place("Sneaking")
    facts_optional = True

    def build(self) -> None:
        gate = self.fact(CORAL_UNLOCKS)
        first_row = int(gate.first_row) if gate is not None else None
        gates = self.fact(SNEAKING_UPGRADE_GATES)
        opened = self.fact(SNEAKING_UPGRADE_OPEN)
        ranked = {one.row: one for one in gates.gates} if gates is not None else {}
        raw_rows = [one.values for one in self.upgrade_rows.values()]
        for index, raw in enumerate(raw_rows):
            required = (
                index - first_row + 1
                if first_row is not None and index >= first_row
                else None
            )
            needs = None
            rank = None
            if required is None and not (opened is not None and index == opened.open_row):
                one = ranked.get(index)
                column = int(one.needs if one is not None else raw[NEEDS_COLUMN])
                rank = one.rank if one is not None else None
                if 0 <= column < len(raw_rows) and column != index:
                    needs = raw_rows[column][NAME_COLUMN]
            try:
                row = SneakingUpgrade.from_row(
                    raw, coral_level_required=required, position=index, needs=needs, mastery_rank=rank
                )
            except ValueError as error:
                self.version.problem(f"NinjaUpg row {index}: {error}")
                continue
            self.add(str(row.name), row)
