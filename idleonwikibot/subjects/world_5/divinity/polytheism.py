"""The Polytheism talent's bonus to Divinity points as a calculator, from `PolytheismRepo`."""

from __future__ import annotations

from typing import Self

from idleonwikibot.core.wiki.calculator import CalculatorInput, CalculatorOutput
from idleonwikibot.core.wiki.cost_formula import notation
from idleonwikibot.core.wiki.curves import curve_formula
from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.rule_notation import worded
from idleonwikibot.core.wiki.rule_pricing import LEVEL
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.world_5.divinity.polytheism import Polytheism
from idleonwikibot.repos.world_5.divinity.polytheism_repo import BONUS

#: The calculator's box, and the output the factor reads.
TALENT_LEVEL, TALENT_BONUS = "polytheismLevel", "polytheismBonus"


class PolytheismCalculator(Shown[Polytheism]):
    """The talent's bonus and the Divinity points factor as ``T.calculator`` draws them: a box for the
    talent's level, then the bonus and the factor, each with its formula and in words."""

    inputs: list[CalculatorInput]
    outputs: list[CalculatorOutput]
    talent: str

    @classmethod
    def of(cls, one: Polytheism, source: Source, **given: object) -> Self:
        level, bonus = " ".join((one.name, "level")), " ".join((one.name, "bonus %"))
        by_level = curve_formula(one.bonus)
        return cls(
            inputs=[CalculatorInput(name=TALENT_LEVEL, label=level)],
            outputs=[
                CalculatorOutput(id=TALENT_BONUS, label=bonus, formula=worded(by_level, {LEVEL: TALENT_LEVEL}),
                                 words=notation(by_level, counter=level)),
                CalculatorOutput(id="polytheismFactor", label="Divinity points multiplier",
                                 formula=worded(one.factor, {BONUS: TALENT_BONUS}),
                                 words=worded(notation(one.factor), {BONUS: bonus})),
            ],
            talent=one.name,
        )
