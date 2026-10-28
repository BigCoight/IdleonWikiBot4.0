"""What the game's code does with each talent's bonuses beyond their formula, from the code."""

from __future__ import annotations

from idleonwikibot.facts.talents.talent_bonus_rules import TALENT_BONUS_RULES
from idleonwikibot.models.talents.talent_bonus_rule import (
    TalentBonusRule,
    TalentBound,
    TalentBuff,
    TalentCast,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class TalentBonusRuleFacts(Repository[TalentBonusRule]):
    """The ``talent_bonus_rules`` code fact, one row per talent it names, keyed by the talent's id.

    A bound at least 0 is left out: no bonus the game's formulas give is below it. A build extracted
    before the fact existed holds nothing here.
    """

    place = Place("Talents")
    facts_optional = True

    def build(self) -> None:
        fact = self.fact(TALENT_BONUS_RULES)
        if fact is None:
            return
        talents = sorted({*fact.bounds, *fact.buffs, *fact.casts}, key=int)
        for talent in talents:
            bounds = [TalentBound(**one) for one in fact.bounds.get(talent, [])
                      if one.get("most") is not None or (one.get("least") or 0) > 0]
            buff = fact.buffs.get(talent)
            row = TalentBonusRule(talent=int(talent), bounds=bounds, buff=TalentBuff(**buff) if buff else None,
                                  casts=[TalentCast(**one) for one in fact.casts.get(talent, [])])
            if row.bounds or row.buff or row.casts:
                self.add(talent, row)
