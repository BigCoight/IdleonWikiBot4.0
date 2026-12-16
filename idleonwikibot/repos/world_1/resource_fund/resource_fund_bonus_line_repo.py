"""The Resource Fund's bonus lines and its costs."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import GameTexts, Texts, number_of
from idleonwikibot.models.world_1.resource_fund.resource_fund_bonus_line import (
    ResourceFundBonusLine,
    ResourceFundCost,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.general.skills.skill_repo import SkillRepo
from idleonwikibot.repos.world_1.resource_fund.resource_fund_tabs_facts import (
    closed_funds,
)

#: The `ResourceFundInfo` entry holding the costs; every other entry is a fund's bonus lines.
COSTS = section_index("ResourceFundInfo", "ResourceFundCosts")

#: What the game pads a fund's unused bonus lines with.
FILLER = "Filler"


class ResourceFundBonusLineRepo(Repository[ResourceFundBonusLine]):
    """`ResourceFundInfo`'s fund entries, keyed `fund:line`: `ResFund_BonTOT(fund, line)` reads entry
    `fund`, line `line`. A line the game calls `Filler` is padding, kept in place and not published."""

    entries = Section(GameTexts, "ResourceFundInfo")
    skills: SkillRepo
    place = Place("Resource Fund", plumbing=True)

    def build(self) -> None:
        for fund, entry in self.entries.items():
            if fund == COSTS:
                continue
            skill = self._skill_named([str(one) for one in entry.values if FILLER not in str(one)])
            for line, text in enumerate(entry.values):
                self.add(f"{fund}:{line}", ResourceFundBonusLine(fund=fund, line=line, text=text, skill=skill))

    def _skill_named(self, texts: list[str]) -> str | None:
        """The first skill, in the game's order, whose name is a word of the fund's lines."""
        words = {word for one in texts for word in one.split()}
        return next((str(one.name) for one in self.skills.as_list if str(one.name) in words), None)

    def is_placeholder(self, key: str, value: ResourceFundBonusLine) -> bool:
        """A filler line, and every line of a fund the screen does not open."""
        return FILLER in str(value.text) or value.fund in closed_funds(self)


class ResourceFundCostRepo(Repository[ResourceFundCost]):
    """`ResourceFundInfo`'s cost entry, keyed by tier: an investment's `cost_tier` picks its cost."""

    entries = Section(Texts, "ResourceFundInfo")
    place = Place("Resource Fund", plumbing=True)

    def build(self) -> None:
        costs = self.entries.get(COSTS)
        if costs is None:
            self.version.problem(f"ResourceFundInfo has no entry {COSTS}, the Resource Fund's costs")
            return
        for tier, cost in enumerate(costs.values):
            self.add(str(tier), ResourceFundCost(tier=tier, cost=number_of(cost)))
