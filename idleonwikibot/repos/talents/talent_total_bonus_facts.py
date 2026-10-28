"""How the talent screen totals each talent's bonus, from the game's code."""

from __future__ import annotations

from idleonwikibot.facts.talents.talent_total_bonus import TALENT_TOTAL_BONUS
from idleonwikibot.models.talents.talent_bonus_rule import TalentTotalBonus
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class TalentTotalBonusFacts(Repository[TalentTotalBonus]):
    """The ``talent_total_bonus`` code fact, keyed by the talent's id. A build extracted before the fact
    existed holds nothing here."""

    place = Place("Talents")
    facts_optional = True

    def build(self) -> None:
        fact = self.fact(TALENT_TOTAL_BONUS)
        if fact is None:
            return
        for talent, one in sorted(fact.talents.items(), key=lambda pair: int(pair[0])):
            self.add(talent, TalentTotalBonus(talent=int(talent), **one))
