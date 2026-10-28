"""The obol altar's reroll chain, read from the game's code."""

from __future__ import annotations

from idleonwikibot.facts.world_2.obols.obol_reroll import OBOL_REROLL
from idleonwikibot.models.world_2.obols.obol_reroll_step import ObolRerollStep
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class ObolRerollStepFacts(Repository[ObolRerollStep]):
    """One row per step of one reroll, in the order the code tries them, keyed by it.

    How many rolls a reroll makes is ``rolls``: each runs the whole chain.
    """
    place = Place("Obols")

    rolls: int = 0

    def build(self) -> None:
        found = self.fact(OBOL_REROLL)
        if found is None:
            return
        self.rolls = int(found.rolls)
        for order, step in enumerate(found.steps):
            low, high = (step.odds[0], step.odds[1]) if step.odds else (None, None)
            row = ObolRerollStep(
                order=order, stat=str(step.stat), odds_low=low, odds_high=high,
                skips=list(step.skips or []), needs=str(step.needs or ""),
                low=int(step.low), high=str(step.high).removesuffix("|0"),
            )
            self.add(str(order), row)
