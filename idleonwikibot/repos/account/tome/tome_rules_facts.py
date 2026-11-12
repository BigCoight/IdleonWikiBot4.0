"""The Tome's bonus rules and its epilogue's shape, from the game's code."""

from __future__ import annotations

from idleonwikibot.facts.account.tome.tome_nametag_reset import TOME_NAMETAG_RESET
from idleonwikibot.facts.account.tome.tome_rules import TOME_RULES, Bonus
from idleonwikibot.models.account.tome.tome_rules import (
    TomeBonusRule,
    TomeEpilogueShape,
    TomeRules,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The one row.
ONLY = "tome"


def _rule(one: Bonus, beside: dict[str, int]) -> TomeBonusRule:
    """A bonus as the screen draws it: its points counted from 0 where the rule offsets none, beside the bonus
    ``beside`` names for it, with that bonus's label."""
    base = beside.get(str(one.bonus))
    return TomeBonusRule.from_record(one, from_points=one.from_ or 0, beside=base, label=one.bonus if base is None else base)


class TomeRulesFacts(Repository[TomeRules]):
    """One row, ``tome``, from the ``tome_rules`` and ``tome_nametag_reset`` code facts."""

    place = Place("Tome")

    def build(self) -> None:
        fact = self.fact(TOME_RULES)
        if fact is None:
            return
        reset = self.fact(TOME_NAMETAG_RESET)
        self.add(ONLY, TomeRules(bonuses=[_rule(one, fact.beside) for one in fact.bonuses],
                                 epilogue=TomeEpilogueShape.from_record(fact.epilogue),
                                 nametag_reset_seconds=None if reset is None else reset.seconds))
