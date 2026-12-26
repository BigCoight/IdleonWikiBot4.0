"""The average drops of one kill as a calculator of the drop rate, from `DropAverageRepo`."""

from __future__ import annotations

from typing import Self

from idleonwikibot.core.wiki.calculator import CalculatorInput, CalculatorOutput
from idleonwikibot.core.wiki.cost_formula import folded, notation
from idleonwikibot.core.wiki.numbers import figure
from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.rule_notation import worded
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.enemies.drop_average import DropAverage

#: The calculator's box, and the formula's name for the drop's chance.
DROP_RATE, CHANCE = "dropRate", "chance"
DROP_RATE_LABEL = "Drop Rate"
#: The drops a kill is sure of, and the formula in words over them.
SURE, WORDS = "chance * dropRate", "sure rounded where that is above bound, else at most 1"


class DropCalculator(Shown[DropAverage]):
    """A box for the drop rate, and the drops a kill gives on average of a drop of each chance the table holds."""

    inputs: list[CalculatorInput]
    outputs: list[CalculatorOutput]

    @classmethod
    def of(cls, one: DropAverage, source: Source, **given: object) -> Self:
        outputs = [
            CalculatorOutput(id=id_, label=label,
                             formula=folded(worded(one.formula, {CHANCE: figure(chance)})),
                             words=worded(WORDS, {"sure": sure, "bound": figure(one.rounded_above)}))
            for id_, label, chance in (("halfDrops", "Drops a kill, 50% drop", one.half), ("wholeDrops", "Drops a kill, 100% drop", one.whole))
            for sure in [worded(notation(folded(worded(SURE, {CHANCE: figure(chance)}))), {DROP_RATE: DROP_RATE_LABEL})]
        ]
        return cls(inputs=[CalculatorInput(name=DROP_RATE, label=DROP_RATE_LABEL)], outputs=outputs)
