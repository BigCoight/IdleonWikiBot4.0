"""BubbaUpgrade."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_3.bubba.bubba_upgrade import BubbaUpgrade
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.membership import Membership
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_3.bubba.bubba_fills_repo import BubbaFillsRepo


class BubbaUpgradeRepo(Repository[BubbaUpgrade]):
    """`BubbaUpg`, keyed by name, with the discount flag from `BubbaFillsRepo`
    joined on by the upgrade's position."""

    upgrades = Section(Texts, "BubbaUpg")
    place = Place("Bubba")

    fills: BubbaFillsRepo

    def build(self) -> None:
        facts = self.fills.as_list
        discounts = Membership.of(facts[0].discounts if facts else None)
        for index, raw in self.upgrades.items():
            try:
                row = BubbaUpgrade.from_row(
                    raw.values, discount=discounts.holds(index)
                )
            except ValueError as error:
                self.version.problem(f"BubbaUpg row {index}: {error}")
                continue
            self.add(str(row.name), row)
