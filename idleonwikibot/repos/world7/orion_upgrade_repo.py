"""Orion's upgrades: the first nine rows of the ``Owlz`` table.

Orion and Poppy share one section, and the row where one ends and the other
begins is the fork's split, matching the game's own UI grouping. It is stated
here, once, and Poppy's repository imports it -- so the two can never disagree
about where the boundary is.
"""

from __future__ import annotations

from idleonwikibot.models.world7.owl_upgrade import OrionUpgrade, reworked
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.world7.orion_fills_repo import OrionFillsRepo

#: Where Orion's upgrades end and Poppy's begin.
POPPY_STARTS_AT = 9


class OrionUpgradeRepo(Repository[OrionUpgrade]):
    """`Owlz` rows 0-8, keyed by position, each with the `}` its text is filled
    with from `OrionFillsRepo`."""

    sections = ("Owlz",)
    category = "Worlds/7"

    fills: OrionFillsRepo

    def build(self) -> None:
        facts = self.fills.as_list
        per_level = list(facts[0].per_level) if facts else []
        rows = self.section()[:POPPY_STARTS_AT]
        if per_level and len(per_level) != len(rows):
            self.version.problem(
                f"Orion's code fills {len(per_level)} upgrades and Owlz holds "
                f"{len(rows)} of Orion's; they are joined by position"
            )
        for index, row in enumerate(rows):
            fill = per_level[index] if index < len(per_level) else None
            try:
                upgrade = OrionUpgrade.from_row(row, **reworked(row), fill_per_level=fill)
                self.add(str(index), upgrade)
            except (ValueError, IndexError) as error:
                self.version.problem(f"Owlz row {index}: {error}")
