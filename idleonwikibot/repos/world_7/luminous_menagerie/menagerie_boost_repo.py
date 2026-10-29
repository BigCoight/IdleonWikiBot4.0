"""The Luminous Menagerie's boosts."""

from __future__ import annotations

from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.core.wiki.cost_formula import at
from idleonwikibot.facts.world_7.luminous_menagerie.menagerie_cost_growth import (
    MENAGERIE_COST_GROWTH,
)
from idleonwikibot.facts.world_7.luminous_menagerie.menagerie_rules import MENAGERIE_RULES
from idleonwikibot.models._core.plain_values import Texts, number_of, values_by_position
from idleonwikibot.models.world_7.luminous_menagerie.menagerie import MenagerieBoost
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_text import level_formula
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_rules import (
    BOOSTS,
    INPUTS,
    expression,
    open_at,
)

#: The entries of `Research` holding the boosts' texts and their bonus a level.
TEXTS, PER_LEVEL = section_indexes(
    "Research", "MenagerieBoostTexts", "MenagerieBoostPerLevel"
)
#: The terms of ``MenagerieStuff("Cost", 2, i)``: the boost's level, and its growth a level.
LEVEL = "Menagerie[3][{}]"
GROWTH = 'MenagerieStuff("CostExponent",0,i)'


class MenagerieBoostRepo(Repository[MenagerieBoost]):
    """`Research[57]` and `[58]`, keyed by the boost's place in the game's order.

    A level's cost is ``MenagerieStuff("Cost", 2, i)`` written as a formula of
    the level, with the boost's growth (``menagerie_cost_growth``) put in; the
    rank each opens at is ``("UpgUnlocked", 2)``. A level's cost is rounded, as
    the screen writes it below a billion.
    """

    sections = ("Research",)
    research_lists = Section(Texts, "Research")
    place = Place("Luminous Menagerie")
    source = "derived"

    def build(self) -> None:
        section = values_by_position(self.research_lists)
        rules = self.fact(MENAGERIE_RULES)
        growths = self.fact(MENAGERIE_COST_GROWTH)
        if len(section) <= PER_LEVEL or rules is None or growths is None:
            return
        texts, amounts = section[TEXTS], section[PER_LEVEL]
        if len(texts) != len(amounts):
            self.version.problem(
                f"Research[{TEXTS}] holds {len(texts)} boosts and [{PER_LEVEL}] {len(amounts)}"
            )
        cost = expression(rules, "Cost")
        for position in range(min(len(texts), len(amounts))):
            growth = growths.growth(position)
            try:
                rank = open_at(rules, BOOSTS, position)
                if rank is None:
                    raise ValueError("no rank opens it")
                terms: dict[str, str | float] = {
                    GROWTH: growth,
                    LEVEL.format(position): "L",
                }
                formula = (
                    f"jsround({level_formula(cost, terms, INPUTS, (BOOSTS, position))})"
                )
                one = MenagerieBoost(
                    position=position,
                    text=texts[position],
                    per_level=number_of(amounts[position]),
                    rank=rank,
                    growth=growth,
                    cost_formula=formula,
                    first_cost=round(at(formula, 0)),
                )
            except (ValueError, RuleRefused) as error:
                self.refused(f"Menagerie boost {position}", error)
                continue
            self.add(str(position), one)
