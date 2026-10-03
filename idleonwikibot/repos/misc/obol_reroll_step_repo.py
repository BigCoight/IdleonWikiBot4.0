"""The obol altar's reroll chain, read from the game's code."""

from __future__ import annotations

from idleonwikibot.models.misc.obol_reroll_step import ObolRerollStep
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

FACT = "obol_reroll"


class ObolRerollStepRepo(Repository[ObolRerollStep]):
    """One row per step of one reroll, in the order the code tries them, keyed by it.

    How many rolls a reroll makes is ``rolls``: each runs the whole chain.
    """

    sections = (FACTS,)
    category = "Misc"

    rolls: int = 0

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        self.rolls = int(found["rolls"])
        for order, step in enumerate(found["steps"]):
            odds = step.get("odds") or [None, None]
            row = ObolRerollStep(
                order=order, stat=str(step["stat"]), odds_low=odds[0], odds_high=odds[1],
                skips=list(step.get("skips") or []), needs=str(step.get("needs") or ""),
                low=int(step["low"]), high=str(step["high"]).removesuffix("|0"),
            )
            self.add(str(order), row)
