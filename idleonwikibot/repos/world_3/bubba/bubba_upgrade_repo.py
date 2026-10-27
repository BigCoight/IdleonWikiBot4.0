"""BubbaUpgrade."""

from __future__ import annotations

from idleonwikibot.models.world_3.bubba.bubba_upgrade import BubbaUpgrade
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_3.bubba.bubba_fills_repo import BubbaFillsRepo


class BubbaUpgradeRepo(Repository[BubbaUpgrade]):
    """`BubbaUpg`, keyed by name, with the discount flag from `BubbaFillsRepo`
    joined on by the upgrade's position."""

    sections = ("BubbaUpg",)
    place = Place("Bubba")

    fills: BubbaFillsRepo

    def build(self) -> None:
        facts = self.fills.as_list
        discounts = set(facts[0].discounts) if facts else None
        for index, raw in enumerate(self.section()):
            try:
                row = BubbaUpgrade.from_row(
                    raw, discount=None if discounts is None else index in discounts
                )
            except ValueError as error:
                self.version.problem(f"BubbaUpg row {index}: {error}")
                continue
            self.add(str(row.name), row)
