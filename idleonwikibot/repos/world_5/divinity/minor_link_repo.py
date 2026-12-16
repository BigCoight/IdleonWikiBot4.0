"""A divine's minor link bonus, from the ``minor_link_rules`` and ``coral_kid_shown`` code facts."""

from __future__ import annotations

from collections.abc import Mapping

from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.facts.world_5.divinity.coral_kid_shown import CORAL_KID_SHOWN
from idleonwikibot.facts.world_5.divinity.minor_link_rules import MINOR_LINK_RULES
from idleonwikibot.models._core.rule_price import RuleFormula
from idleonwikibot.models.world_5.divinity.minor_link import MinorLink
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_terms import call_numbers
from idleonwikibot.repos._core.rule_text import level_formula
from idleonwikibot.repos.world_7.coral_reef.coral_kid.coral_kid_upgrade_repo import (
    CoralKidUpgradeRepo,
)

#: The one row, and the rule.
ONLY, RULE = "minorLink", "DivMinorBonus"
#: The character the page stands for: the one playing, the rule's first arm at the index it is run for.
PLAYING = {"character": 0.0}
#: The page input naming the Coral Kid upgrade's bonus, whose call names the upgrade.
UPGRADE = "coralKidUpgrade"


def by_term(inputs: Mapping[str, str]) -> dict[str, str | float]:
    """A rule's page inputs by their term, as a formula writes each term: by the page input's name."""
    return {term: name for name, term in inputs.items()}


class MinorLinkRepo(Repository[MinorLink]):
    """One row, ``minorLink``: the rule, the screen's multiplier written over the rule's page inputs
    (each term the screen reads that the rule declares, by the rule's name for it), and the words of
    the upgrade the rule's ``coralKidUpgrade`` call names. A build without the facts holds nothing."""

    place = Place("Divinity", plumbing=True)
    upgrades: CoralKidUpgradeRepo

    def build(self) -> None:
        rule, screen = self.rule(MINOR_LINK_RULES, RULE), self.fact(CORAL_KID_SHOWN)
        if rule is None or screen is None:
            return
        index = int(call_numbers(rule.page_inputs[UPGRADE])[0])
        upgrade = next((one for one in self.upgrades.as_list if one.index == index), None)
        try:
            if upgrade is None:
                raise RuleRefused(f"no Coral Kid upgrade {index}")
            shown = level_formula(screen.shown, by_term(rule.page_inputs))
        except RuleRefused as error:
            self.refused(CORAL_KID_SHOWN.name, error)
            return
        self.add(ONLY, MinorLink(
            applied=RuleFormula(fact=MINOR_LINK_RULES.name, rule=RULE, arguments=[0, 0], bound=PLAYING),
            shown=shown, upgrade=upgrade.description,
        ))
