"""The Bravery monument's sword damage as a calculator, from the rules `BraverySwordRepo` names."""

from __future__ import annotations

from typing import Self

from idleonwikibot.core.wiki.calculator import CalculatorInput, CalculatorOutput
from idleonwikibot.core.wiki.cost_formula import notation
from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.rule_notation import rule_in_words, worded
from idleonwikibot.core.wiki.rule_pricing import LEVEL, written, written_formula
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.world_5.the_caverns.monuments.bravery_sword import BraverySword

#: The calculator's boxes for what the player holds, by the page inputs the damage rules declare.
HOURS, MEASUREMENT, RETHROWS, KOS, STUDY_LEVEL = "braveryHours", "swordMeasurement", "rethrowsLeft", "oneHitKOs", "bolaiaLevel"
#: The outputs a later formula reads: the most damage and the study's bonus.
MOST, STUDY = "braveryMax", "bolaiaStudy"


class BraverySwordCalculator(Shown[BraverySword]):
    """The sword's damage as ``T.calculator`` draws it: a box for each term the player holds, and the
    most and the least damage and the study's bonus the least reads, each with its formula and in words."""

    inputs: list[CalculatorInput]
    outputs: list[CalculatorOutput]

    @classmethod
    def of(cls, one: BraverySword, source: Source, **given: object) -> Self:
        labels = {
            HOURS: "Hours at the Monument", "storySchematic": one.story.name, MEASUREMENT: "Bravery Sword Max DMG measurement %",
            "rerollKeeper": one.reroll.name, RETHROWS: "Re-Throws left", KOS: "One-hit KOs counted",
            STUDY_LEVEL: "Bravery study level", STUDY: "Bravery study %", MOST: "Max DMG",
        }
        study = written(one.study, source)
        inputs = [
            CalculatorInput(name=HOURS, label=labels[HOURS]),
            CalculatorInput(name="storySchematic", label=labels["storySchematic"], checked=one.story.bonus),
            CalculatorInput(name=MEASUREMENT, label=labels[MEASUREMENT]),
            CalculatorInput(name="rerollKeeper", label=labels["rerollKeeper"], checked=one.reroll.bonus),
            CalculatorInput(name=RETHROWS, label=labels[RETHROWS]),
            CalculatorInput(name=KOS, label=labels[KOS]),
            CalculatorInput(name=STUDY_LEVEL, label=labels[STUDY_LEVEL]),
        ]
        outputs = [
            CalculatorOutput(id=MOST, label=labels[MOST], formula=written_formula(one.most, source),
                             words=rule_in_words(one.most, source, labels, labels[HOURS])),
            CalculatorOutput(id="braveryMin", label="Min DMG", formula=written_formula(one.least, source),
                             words=rule_in_words(one.least, source, labels, labels[HOURS])),
            CalculatorOutput(id=STUDY, label=labels[STUDY], formula=worded(study, {LEVEL: STUDY_LEVEL}),
                             words=notation(study, counter=labels[STUDY_LEVEL])),
        ]
        return cls(inputs=inputs, outputs=outputs)
