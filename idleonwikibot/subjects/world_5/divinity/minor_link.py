"""A divine's minor link bonus as a calculator, from the rule and the screen `MinorLinkRepo` names."""

from __future__ import annotations

from typing import Self

from idleonwikibot.core.wiki.calculator import CalculatorInput, CalculatorOutput
from idleonwikibot.core.wiki.cost_formula import notation
from idleonwikibot.core.wiki.effect_notes import shown_more_note
from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.rule_notation import rule_in_words, worded
from idleonwikibot.core.wiki.rule_pricing import written_formula
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.world_5.divinity.minor_link import MinorLink

#: The rule's page inputs: the two the calculator takes, and the two the factor stands apart from.
LEVEL, UPGRADE, BIG_P, GOD = "divinityLevel", "coralKidUpgrade", "bigP", "godMinor"
#: The factor alone: Big P and the divine's minor bonus at one, the identity of the product they join.
FACTOR_ALONE = {BIG_P: 1.0, GOD: 1.0}


class MinorLinkCalculator(Shown[MinorLink]):
    """The minor link bonus as ``T.calculator`` draws it: a box for the Divinity level and the Coral
    Kid upgrade's bonus, the multiplier the screen shows and the factor the rule applies, the whole
    rule in words, and a generated note where the screen's figure and the applied factor differ."""

    inputs: list[CalculatorInput]
    outputs: list[CalculatorOutput]
    rule: str
    #: The Coral Kid upgrade's words, up to its screen's own line.
    upgrade: str
    note: str | None = None

    @classmethod
    def of(cls, one: MinorLink, source: Source, **given: object) -> Self:
        upgrade = spaced(one.upgrade).split(" @ ", 1)[0]
        labels = {LEVEL: "Divinity level", UPGRADE: "Coral Kid upgrade level", BIG_P: "Big P bubble",
                  GOD: "the divine's minor bonus"}
        applied = written_formula(one.applied, source, FACTOR_ALONE)
        outputs = [
            CalculatorOutput(id="minorShown", label="Shown on the screen", formula=one.shown,
                             words=worded(notation(one.shown, counter=labels[LEVEL]), labels)),
            CalculatorOutput(id="minorApplied", label="Applied factor", formula=applied,
                             words=worded(notation(applied, counter=labels[LEVEL]), labels)),
        ]
        return cls(
            inputs=[CalculatorInput(name=LEVEL, label=labels[LEVEL]), CalculatorInput(name=UPGRADE, label=labels[UPGRADE])],
            outputs=outputs,
            rule=rule_in_words(one.applied, source, labels, labels[LEVEL]),
            upgrade=upgrade,
            note=shown_more_note(one.shown, applied, (LEVEL, UPGRADE)),
        )

