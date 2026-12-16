"""A card's rolls (`views.card_rolls`) as a formula in words: each roll in the wiki's notation, its names in
words, followed by its place's words where it has them."""

from __future__ import annotations

from collections.abc import Sequence

from idleonwikibot.core.wiki.cost_formula import notation, number
from idleonwikibot.core.wiki.fact_missing import FactMissing
from idleonwikibot.core.wiki.rule_notation import worded
from idleonwikibot.facts.cards.card_drop_rules import MULTI
from idleonwikibot.models.cards.card_roll import CardRoll
from idleonwikibot.views.card_rolls import PlacedRoll

#: The card drop multiplier in words, as the card drop calculator labels it.
MULTI_WORDS = "Card drop multiplier"
#: The trap's time as a formula names it.
SECONDS = "trapSeconds"
#: Each name a roll's formula reads, in words.
WORDS = {MULTI: MULTI_WORDS, SECONDS: "Seconds the trap was set"}


def roll_formula(roll: CardRoll) -> str:
    """``roll``'s chance in the gadget's language: ``chance * multi``, or
    ``pow(seconds / per_hour * times, power) * multi / percent``.

    Raises:
        FactMissing: The roll states neither a chance nor a trap's parts.
    """
    if roll.chance is not None:
        return f"{number(roll.chance)} * {MULTI}"
    if roll.per_hour is None or roll.times is None or roll.power is None or roll.percent is None:
        raise FactMissing(f"the {roll.group} card roll states neither a chance nor a trap's parts")
    timed = f"{SECONDS} / {number(roll.per_hour)} * {number(roll.times)}"
    return f"pow({timed}, {number(roll.power)}) * {MULTI} / {number(roll.percent)}"


def rolls_in_words(rolls: Sequence[PlacedRoll]) -> str:
    """Each roll's formula in words, then its place's words where it has them; ``; `` between rolls."""
    said = (worded(notation(roll_formula(one.roll)), WORDS) for one in rolls)
    return "; ".join(f"{text} {one.words}" if one.words else text for text, one in zip(said, rolls, strict=True))
