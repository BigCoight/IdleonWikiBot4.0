"""SummonUpgrade."""

from __future__ import annotations

from idleonwikibot.facts.world6.summoning_discounts import SUMMONING_DISCOUNTS
from idleonwikibot.models.world6.summoning_upgrade import SummoningUpgrade
from idleonwikibot.repos.base import Repository

#: The record the facts pass writes the discount upgrades under.
FACT = "summoning_discounts"


class SummoningUpgradeRepo(Repository[SummoningUpgrade]):
    """`SummonUPG`, keyed by name; each row says whether the board draws it as a discount."""

    sections = ("SummonUPG",)
    category = "Worlds/6"
    facts_optional = True

    def build(self) -> None:
        found = self.fact(SUMMONING_DISCOUNTS)
        discounts = set(found.discounts) if found is not None else None
        for index, raw in enumerate(self.section()):
            try:
                row = SummoningUpgrade.from_row(raw, discount=(index in discounts) if discounts is not None else None)
            except ValueError as error:
                self.version.problem(f"SummonUPG row {index}: {error}")
                continue
            self.add(str(row.name), row)
