"""The weekly boss shop."""

from __future__ import annotations

from idleonwikibot.models.world_2.weekly_battles.weekly_boss_shop import WeeklyBossShop
from idleonwikibot.models.world_2.weekly_battles.weekly_shop_section import (
    WeeklyShopSection,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The section's two groups, in order.
SECTIONS_IN_ORDER = (WeeklyShopSection.UI, WeeklyShopSection.Items)


class WeeklyBossShopRepo(Repository[WeeklyBossShop]):
    """`WeeklySHOP`, keyed by the purchasable's name."""

    sections = ("WeeklySHOP",)
    place = Place("Weekly Battles")

    def build(self) -> None:
        groups = self.section()
        if len(groups) != len(SECTIONS_IN_ORDER):
            self.version.problem(
                f"WeeklySHOP holds {len(groups)} group(s); this repository knows "
                f"{len(SECTIONS_IN_ORDER)}, and the group's position is the only "
                f"thing that says which half of the shop a row belongs to"
            )
        for group, rows in enumerate(groups):
            if group >= len(SECTIONS_IN_ORDER):
                continue
            for position, row in enumerate(rows):
                try:
                    entry = WeeklyBossShop.from_row(row, section=SECTIONS_IN_ORDER[group])
                except ValueError as error:
                    self.version.problem(f"WeeklySHOP[{group}] row {position}: {error}")
                    continue
                self.add(str(entry.name), entry)
