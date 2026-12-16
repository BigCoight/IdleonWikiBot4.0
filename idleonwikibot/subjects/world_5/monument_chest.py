"""A monument's reward chest level as a calculator, from the rules `MonumentChestRepo` names."""

from __future__ import annotations

from typing import Self

from idleonwikibot.core.wiki.calculator import CalculatorInput, CalculatorOutput
from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.rule_notation import rule_in_words, worded
from idleonwikibot.core.wiki.rule_pricing import written_formula
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.world_5.the_caverns.monuments.monument_chest import (
    MonumentChest,
)

#: The calculator's names: the rules' page inputs (the wave counter, the reward multiplier, the
#: companion, the bonus levels and the level the raised level reads), and the two rolled levels.
WAVE, MULTI, COMPANION, BONUS, LEVEL = "wave", "rewardMulti", "companion", "bonusLevels", "chestLevel"
LEAST, MOST = "leastRolled", "mostRolled"


class MonumentChestCalculator(Shown[MonumentChest]):
    """One monument's chest level as ``T.calculator`` draws it: a box for the wave counter and the
    reward multiplier, a tick box for the companion, and the bonus levels, the least and the most level
    worked out, each with its formula and in words. A monument's page holds its own one."""

    monument: str
    inputs: list[CalculatorInput]
    outputs: list[CalculatorOutput]

    @classmethod
    def of(cls, one: MonumentChest, source: Source, **given: object) -> Self:
        labels = {WAVE: "Wave counter (0 on the first wave)", MULTI: "Reward multiplier", COMPANION: one.companion_name,
                  BONUS: "Bonus levels", LEAST: "Least rolled level", MOST: "Most rolled level"}
        inputs = [
            CalculatorInput(name=WAVE, label=labels[WAVE]),
            CalculatorInput(name=MULTI, label=labels[MULTI]),
            CalculatorInput(name=COMPANION, label=labels[COMPANION], checked=one.companion_bonus),
        ]
        least_raised, most_raised = {LEVEL: LEAST}, {LEVEL: MOST}
        outputs = [
            CalculatorOutput(id=BONUS, label=labels[BONUS], formula=written_formula(one.bonus_levels, source),
                             words=rule_in_words(one.bonus_levels, source, labels, labels[WAVE])),
            CalculatorOutput(id=LEAST, label=labels[LEAST], formula=written_formula(one.least, source),
                             words=rule_in_words(one.least, source, labels, labels[WAVE])),
            CalculatorOutput(id=MOST, label=labels[MOST], formula=written_formula(one.most, source),
                             words=rule_in_words(one.most, source, labels, labels[WAVE])),
            CalculatorOutput(id="leastLevel", label="Least level", formula=worded(written_formula(one.raised, source), least_raised),
                             words=rule_in_words(one.raised, source, {**labels, LEVEL: labels[LEAST]}, labels[WAVE])),
            CalculatorOutput(id="mostLevel", label="Most level", formula=worded(written_formula(one.raised, source), most_raised),
                             words=rule_in_words(one.raised, source, {**labels, LEVEL: labels[MOST]}, labels[WAVE])),
        ]
        return cls(monument=one.monument, inputs=inputs, outputs=outputs)
