"""The Arcane Cultist crystal's bonus by kills, run from the game's own rules."""

from __future__ import annotations

from collections.abc import Mapping

from idleonwikibot.core.extract.evaluated import Evaluated
from idleonwikibot.facts._core.rules import GameRule, RuleRefused
from idleonwikibot.facts.plumbing.rules.log_rules import LOG_RULES
from idleonwikibot.facts.world_6.tesseract.arcane_rules import ARCANE_RULES
from idleonwikibot.models._core.units import Percent
from idleonwikibot.models.account.minigames.arcane_crystal_step import ArcaneCrystalStep
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.code_rules import least_whole
from idleonwikibot.repos._core.places import Place

RULE = "ArcaneMapMulti"
LOG10, LOG2 = "getLOG", "Log2"

#: The multipliers the table holds: the wiki's, 1.001 to 1.010 and then 1.025
#: to 2.000 in steps of .025. The rule has no ceiling of its own.
STEPS = tuple(round(1 + one / 1000, 3) for one in range(1, 11)) + tuple(
    round(1 + one / 40, 3) for one in range(1, 41)
)

#: The search's upper bound on kills: past every step.
MOST_KILLS = 10**12


class ArcaneCrystalStepFacts(Repository[ArcaneCrystalStep]):
    """One row per step, keyed by the multiplier.

    The rule calls the game's own ``getLOG``, which divides by ``2.30259``
    rather than taking an exact base-10 logarithm; both logarithms are run from
    their stored functions, so the kills are the game's, not a log table's.

    **The bonus a player sees is capped** by ``ArcaneMapMulti_bonMAX``, which
    reads a talent and an Arcane upgrade; the table is the rule before that cap.
    """
    place = Place("Minigames")

    def build(self) -> None:
        rules, logs = self.rules(ARCANE_RULES), self.rules(LOG_RULES)
        if rules is None or logs is None:
            return
        bindings: dict[str, Evaluated] = {
            f"{LOG10}(...)": logs[LOG10].run,
            f"{LOG2}(...)": logs[LOG2].run,
        }
        rule = rules[RULE]
        for step in STEPS:

            def reaches(kills: int, step: float = step) -> bool:
                return Percent.to_factor(_percent(rule, kills, bindings)) >= step

            try:
                kills = least_whole(reaches, 0, MOST_KILLS)
            except RuleRefused as error:
                self.refused(f"{ARCANE_RULES.name}", error)
                return
            if kills is None:
                self.version.problem(f"{ARCANE_RULES.name}: {step}x is not reached by {MOST_KILLS} kills")
                continue
            self.add(f"{step:g}", ArcaneCrystalStep(multiplier=step, kills_required=kills))


def _percent(rule: GameRule, kills: int, bindings: Mapping[str, Evaluated]) -> float:
    return rule.run(kills, 0, bindings=bindings)
