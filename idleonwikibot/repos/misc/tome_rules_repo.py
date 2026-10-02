"""The Tome's bonus rules and its epilogue's shape, from the game's code."""

from __future__ import annotations

from idleonwikibot.models.misc.tome_rules import (
    TomeBonusRule,
    TomeEpilogueShape,
    TomeRules,
)
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

FACT = "tome_rules"

#: The one row.
ONLY = "tome"


class TomeRulesRepo(Repository[TomeRules]):
    """One row, ``tome``, from the ``tome_rules`` code fact."""

    sections = (FACTS,)
    category = "Misc"

    def build(self) -> None:
        fact = code_fact(self, FACT)
        if fact is None:
            return
        beside = {int(k): int(v) for k, v in fact["beside"].items()}
        bonuses = [
            TomeBonusRule(**{**{k: v for k, v in one.items() if k != "from"}, "from_points": one.get("from", 0) or 0,
                             "beside": beside.get(int(one["bonus"]))})
            for one in fact["bonuses"]
        ]
        self.add(ONLY, TomeRules(bonuses=bonuses, epilogue=TomeEpilogueShape(**fact["epilogue"])))
