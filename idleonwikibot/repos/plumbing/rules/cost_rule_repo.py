"""Every game rule that prices a level, from the rules facts."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.facts import FACTS_SECTION, Fact
from idleonwikibot.facts._core.registry import all_facts
from idleonwikibot.facts._core.rules import Rules
from idleonwikibot.models.plumbing.rules.cost_rule import CostRule
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


def cost_facts() -> tuple[Fact[Any], ...]:
    """The rules facts that price a level: every rules fact whose name says ``cost``."""
    return tuple(one for one in all_facts() if "cost" in one.name and issubclass(one.gives, Rules))


class CostRuleRepo(Repository[CostRule]):
    """One row per branch of every cost rule the build holds, keyed ``<fact>:<branch>``.

    A page prices from one branch with :meth:`Repository.rule`, which records
    the read against that page alone; the rows are what ``update-checklist``
    compares against the rules the subjects read.
    """

    place = Place("Rules")
    sections = (FACTS_SECTION,)

    def build(self) -> None:
        for fact in cost_facts():
            found = self.fact(fact)
            if found is None:
                continue
            for branch, rule in found.rules.items():
                key = f"{fact.name}:{branch}"
                self.add(key, CostRule(key=key, fact=fact.name, branch=branch, inputs=rule.inputs,
                                       expression=rule.expression))
