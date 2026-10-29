"""The Tome's bonus rules and its epilogue's shape, from the game's code."""

from __future__ import annotations

from idleonwikibot.core.extract.facts import as_record
from idleonwikibot.facts.account.tome.tome_nametag_reset import TOME_NAMETAG_RESET
from idleonwikibot.facts.account.tome.tome_rules import TOME_RULES
from idleonwikibot.models.account.tome.tome_rules import (
    TomeBonusRule,
    TomeEpilogueShape,
    TomeRules,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The one row.
ONLY = "tome"


class TomeRulesFacts(Repository[TomeRules]):
    """One row, ``tome``, from the ``tome_rules`` and ``tome_nametag_reset``
    code facts."""
    place = Place("Tome")

    def build(self) -> None:
        fact = self.fact(TOME_RULES)
        if fact is None:
            return
        beside = {int(k): int(v) for k, v in fact.beside.items()}
        bonuses = [
            TomeBonusRule(**{**one.model_dump(exclude={"from_"}, exclude_unset=True), "from_points": one.from_ or 0,
                             "beside": beside.get(int(one.bonus))})
            for one in fact.bonuses
        ]
        reset = self.fact(TOME_NAMETAG_RESET)
        self.add(ONLY, TomeRules(bonuses=bonuses, epilogue=TomeEpilogueShape.from_entry(as_record(fact.epilogue)),
                                 nametag_reset_seconds=None if reset is None else reset.seconds))
