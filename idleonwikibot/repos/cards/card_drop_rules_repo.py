"""How often a card drops, from the ``card_chance_rules`` and ``card_drop_sites`` code facts."""

from __future__ import annotations

from idleonwikibot.facts.cards.card_drop_rules import (
    CARD_CHANCE_RULES,
    CARD_DROP_SITES,
    HOUR_SKILLS,
)
from idleonwikibot.models._core.rule_price import RuleFormula
from idleonwikibot.models.cards.card_drop_rules import CardDropRules, CardHours
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The one row, the multiplier's rule and each site's.
ONLY, MULTI = "cardDrop", "CardChanceMulti"
UNFOUND, TABLE, KILL, HOURS = "CardUnfoundChance", "CardTableChance", "CardKillChance", "CardHours_"


class CardDropRulesRepo(Repository[CardDropRules]):
    """One row, ``cardDrop``: the rules by name. A build without both facts, or a site the fact
    lacks, holds nothing here."""

    place = Place("Cards", plumbing=True)

    def build(self) -> None:
        multi, sites = self.rule(CARD_CHANCE_RULES, MULTI), self.fact(CARD_DROP_SITES)
        if multi is None or sites is None:
            return
        wanted = [UNFOUND, TABLE, KILL, *(HOURS + skill for skill in HOUR_SKILLS)]
        missing = [key for key in wanted if key not in sites.rules]
        if missing:
            self.version.problem(f"CardDropRulesRepo: {CARD_DROP_SITES.name} lacks {', '.join(missing)}")
            return
        self.add(ONLY, CardDropRules(
            multi=RuleFormula(fact=CARD_CHANCE_RULES.name, rule=MULTI, arguments=[]),
            unfound=_site(UNFOUND), table=_site(TABLE), kill=_site(KILL),
            hours=[CardHours(skill=skill, rule=_site(HOURS + skill)) for skill in HOUR_SKILLS],
        ))


def _site(key: str) -> RuleFormula:
    """The rule written at the site ``key``, which the game runs with no arguments."""
    return RuleFormula(fact=CARD_DROP_SITES.name, rule=key, arguments=[])
