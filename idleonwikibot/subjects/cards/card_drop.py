"""How often a card drops as a calculator, from the rules `CardDropRulesRepo` names."""

from __future__ import annotations

from typing import Self

from idleonwikibot.core.wiki.calculator import CalculatorInput, CalculatorOutput
from idleonwikibot.core.wiki.card_rolls import MULTI_WORDS
from idleonwikibot.core.wiki.cost_formula import notation
from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.rule_notation import rule_in_words, worded
from idleonwikibot.core.wiki.rule_pricing import written_formula
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.cards.card_drop_rules import (
    BASE,
    DROP_RATE,
    MULTI,
    MULTI_TERMS,
    TABLE,
)
from idleonwikibot.models.cards.card_drop_rules import CardDropRules

#: The boxes' labels: the multiplier's terms, the card's own chance, the Drop Rate and each skill's AFK rates.
LABELS = {
    "bribe": "Bribe %", "starSign": "Star signs %", "cardBonus": "Card bonuses %", "vial": "Vial %",
    "cardStamp": "Card Stamp %", "talent": "Talent card drop %", "guildBonus": "Guild bonus %",
    "etcBonus": "Equipment %", "bubble": "Bubble %", "talentMulti": "Talent card drop multiplier %",
    BASE: "Card's chance in the drop table", DROP_RATE: "Drop Rate (1 = 1x)",
    "fightingKills": "Fighting kills per hour", "fightingAfkRate": "Fighting AFK gains (1 = 100%)",
    "survivability": "Survivability %", "miningActions": "Mining actions per hour",
    "miningAfkRate": "Mining AFK gains (1 = 100%)", "fishingActions": "Fishing actions per hour",
    "fishingAfkRate": "Fishing AFK gains (1 = 100%)", "cookingAfkRate": "Cooking AFK gains (1 = 100%)",
}
#: The outputs a later formula reads, and the two the not-found outputs stand for.
UNFOUND, TABLE_UNFOUND = "unfoundChance", "tableChanceUnfound"
OUTPUT_LABELS = {
    MULTI: MULTI_WORDS, UNFOUND: "Chance while the card is not found",
    TABLE: "Table chance, card found", TABLE_UNFOUND: "Table chance, card not found",
}
#: Each AFK screen's output: its id and its label, by the skill the screen times a card for.
HOUR_OUTPUTS = {
    "Fighting": ("cardHoursFighting", "AFK Fighting: hours per card"),
    "Mining": ("cardHoursMining", "AFK Mining: hours per card"),
    "Fishing": ("cardHoursFishing", "AFK Fishing: hours per card"),
    "Cooking": ("cardHoursCooking", "AFK Cooking: hours per card"),
}
#: The counter a rule's words name: none of these rules reads a level.
COUNTER = "Level"


class CardDropCalculator(Shown[CardDropRules]):
    """How often a card drops as ``T.calculator`` draws it: a box for each term of the multiplier
    (the Card Stamp among them), the card's chance, the Drop Rate and each skill's AFK rates; the
    multiplier, the card's table chance found and not found, a kill's chance of each, and each AFK
    screen's hours per card, each with its formula and in words."""

    inputs: list[CalculatorInput]
    outputs: list[CalculatorOutput]

    @classmethod
    def of(cls, one: CardDropRules, source: Source, **given: object) -> Self:
        labels = {**LABELS, **OUTPUT_LABELS}
        table, kill = written_formula(one.table, source), written_formula(one.kill, source)
        table_unfound = worded(table, {BASE: UNFOUND})
        kill_unfound = worded(kill, {TABLE: TABLE_UNFOUND})
        outputs = [
            *(CalculatorOutput(id=name, label=labels[name], formula=written_formula(rule, source),
                               words=rule_in_words(rule, source, labels, COUNTER))
              for name, rule in ((MULTI, one.multi), (UNFOUND, one.unfound), (TABLE, one.table))),
            CalculatorOutput(id=TABLE_UNFOUND, label=labels[TABLE_UNFOUND], formula=table_unfound,
                             words=worded(notation(table_unfound, counter=COUNTER), labels)),
            CalculatorOutput(id="killChance", label="Chance per kill, card found", formula=kill,
                             words=rule_in_words(one.kill, source, labels, COUNTER)),
            CalculatorOutput(id="killChanceUnfound", label="Chance per kill, card not found", formula=kill_unfound,
                             words=worded(notation(kill_unfound, counter=COUNTER), labels)),
            *(CalculatorOutput(id=HOUR_OUTPUTS[hours.skill][0], label=HOUR_OUTPUTS[hours.skill][1],
                               formula=written_formula(hours.rule, source),
                               words=rule_in_words(hours.rule, source, labels, COUNTER)) for hours in one.hours),
        ]
        inputs = [CalculatorInput(name=name, label=LABELS[name]) for name in (*MULTI_TERMS, BASE, DROP_RATE)]
        skills = [CalculatorInput(name=name, label=label) for name, label in LABELS.items()
                  if name not in MULTI_TERMS and name not in {BASE, DROP_RATE}]
        return cls(inputs=[*inputs, *skills], outputs=outputs)

