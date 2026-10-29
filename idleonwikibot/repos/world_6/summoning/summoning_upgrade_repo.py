"""SummonUpgrade."""

from __future__ import annotations

from idleonwikibot.facts.world_6.summoning.summoning_discounts import SUMMONING_DISCOUNTS
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_6.summoning.summoning_upgrade import SummoningUpgrade
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class SummoningUpgradeRepo(Repository[SummoningUpgrade]):
    """`SummonUPG`, keyed by name; each row says whether the board draws it as a discount."""

    upgrade_rows = Section(Texts, "SummonUPG")
    place = Place("Summoning")
    facts_optional = True

    def build(self) -> None:
        found = self.fact(SUMMONING_DISCOUNTS)
        discounts = set(found.discounts) if found is not None else None
        for index, raw in self.upgrade_rows.items():
            try:
                row = SummoningUpgrade.from_row(raw.values, discount=(index in discounts) if discounts is not None else None)
            except ValueError as error:
                self.version.problem(f"SummonUPG row {index}: {error}")
                continue
            self.add(str(row.name), row)
