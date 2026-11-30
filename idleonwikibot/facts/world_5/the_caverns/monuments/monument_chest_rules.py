"""The level of a monument's reward chests, as the game rolls it when a wave's rewards are drawn.

Each of a wave's three reward choices gets a level, written inline in the monument's screen code
(``<Monument>_ChestLevel``)::

    Bravery  floor(max(1, (1 + w / 5 + random) * multi))
    Justice  floor(max(1, (1 + w / 13 + 4 * random) * multi))
    Wisdom   floor(max(1, (1 + w / 3 + 1.5 * random) * multi))

then raised by the bonus levels every monument shares (``<Monument>_ChestBonusLevel``,
``floor(level * AllMonuments_BonusLVs)``). ``w`` is the run's wave counter (0 on the first wave),
``random`` a draw in [0, 1), ``multi`` the reward multiplier banked when the run began
(``MonumentRewardMulti``). A page sets each, and the companion's bonus the bonus levels read
(``AllMonuments_BonusLVs``, kept in ``_customBlock_Holes``).
"""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.site_rules import site_rules_fact
from idleonwikibot.repos._core.places import Place

#: Each monument: its screen's wave counter, reward multiplier and rolled choice level, and the pattern
#: of its level's draw (the draw's weight differs).
_SCREEN = "this._GenINFO"
_MONUMENTS = {
    "Bravery": (f"{_SCREEN}[76]", f"{_SCREEN}[85]", f"{_SCREEN}[91][s+3]", "random.randomFloat()"),
    "Justice": (f"{_SCREEN}[131]", f"{_SCREEN}[137]", f"{_SCREEN}[138][o+3]", "4 * random.randomFloat()"),
    "Wisdom": (f"{_SCREEN}[196]", f"{_SCREEN}[201]", f"{_SCREEN}[207][n+3]", "1.5 * random.randomFloat()"),
}
#: The term a page sets for the bonus levels every monument shares.
BONUS_LEVELS = 'Holes("AllMonuments_BonusLVs",0,0)'

MONUMENT_CHEST_LEVELS = site_rules_fact(
    "monument_chest_levels",
    {
        **{f"{name}_ChestLevel": (Literal(f"{name}_OpalRewardChanceDEC"), f"max(1, (1 + $_ / $_ + {draw}) * $_)")
           for name, (_wave, _multi, _choice, draw) in _MONUMENTS.items()},
        **{f"{name}_ChestBonusLevel": (Literal(f"{name}_OpalRewardChanceDEC"), 'Holes("AllMonuments_BonusLVs", 0, 0)')
           for name in _MONUMENTS},
    },
    "the level of a monument's reward chest, rolled when a wave's rewards are drawn",
    page_inputs={
        **{f"{name}_ChestLevel": {"wave": wave, "rewardMulti": multi,
                                  "roll": "random.randomFloat()"}
           for name, (wave, multi, _choice, _draw) in _MONUMENTS.items()},
        **{f"{name}_ChestBonusLevel": {"chestLevel": choice, "bonusLevels": BONUS_LEVELS}
           for name, (_wave, _multi, choice, _draw) in _MONUMENTS.items()},
    },
    place=Place("The Caverns", "Monuments"),
)

#: The bonus levels every monument's chests share (``AllMonuments_BonusLVs``), by the companion's bonus.
MONUMENT_BONUS_LEVELS = rules_fact(
    "monument_bonus_levels", "Holes", ("AllMonuments_BonusLVs",),
    "the bonus levels every monument's reward chests share",
    page_inputs={"AllMonuments_BonusLVs": {"companion": "Companions(135)"}},
    place=Place("The Caverns", "Monuments"),
)
