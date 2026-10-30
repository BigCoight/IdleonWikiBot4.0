"""The Shimmer Island challenges, from the islands screen's lists and Shimmer rule."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.arithmetic import whole
from idleonwikibot.core.extract.evaluated import Evaluated
from idleonwikibot.core.logic.run_rule import run_rule
from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.world_2.island_expeditions.island_expeditions import (
    ISLAND_EXPEDITIONS,
)
from idleonwikibot.models.world_2.island_expeditions.shimmer_challenge import (
    ShimmerChallenge,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.code_rules import least_whole
from idleonwikibot.repos._core.places import Place

#: A score past any the rule could still reward more for.
HUGE_SCORE = 10**15


class ShimmerChallengeFacts(Repository[ShimmerChallenge]):
    """One row per challenge, keyed by its index.

    The Shimmers are the rule that adds them to ``OptionsListAccount[173]``,
    run with the player's score in ``OptionsListAccount[181]`` and the week's
    challenge in ``_GenINFO[21]``; the score for the most is searched for on it.
    """
    place = Place("Island Expeditions")

    def build(self) -> None:
        found = self.fact(ISLAND_EXPEDITIONS)
        if found is None:
            return
        rule = found.rules.shimmers.expression
        for index, (challenge, threshold) in enumerate(
            zip(found.challenges, found.thresholds, strict=False)
        ):

            def shimmers(score: float, index: int = index) -> int:
                return _shimmers(rule, found.thresholds, index, score)

            try:
                most = shimmers(HUGE_SCORE)

                def gives_most(score: int, most: int = most) -> bool:
                    return shimmers(score) >= most

                score = least_whole(gives_most, 0, HUGE_SCORE)
                if score is None:
                    raise RuleRefused(f"challenge {index} gives its most at no score")
                row = ShimmerChallenge(
                    index=index,
                    challenge=challenge,
                    threshold=threshold,
                    shimmers_at_threshold=shimmers(threshold),
                    most_shimmers=most,
                    score_for_most=score,
                )
            except RuleRefused as error:
                self.refused(f"{ISLAND_EXPEDITIONS.name}", error)
                return
            self.add(str(index), row)


def _shimmers(rule: str, thresholds: list[Any], index: int, score: float) -> int:
    actor: dict[str, Evaluated] = {"_GenINFO": {"20": thresholds, "21": index}}
    return whole(run_rule(rule, bindings={"this": actor, "OptionsListAccount": {181: score}}))
