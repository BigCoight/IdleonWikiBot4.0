"""The cauldrons' bubble requirements and the vials' rules, which the game keeps in code.

``_customBlock_CauldronStats`` and the vial drop::

    "MaxCauldronQTY": 0==N ? .01 : 1==N ? .15 : 2==N ? .75 : 3==N ? 5 : 4==N ? 20
                    : 1+Math.pow(3*(N-3),2.2)*Math.pow(1.3,N-3)          (N: bubbles unlocked)
    "VialCosts":    0==i ? AlchemyVialQTYreq[LV] : 3*(LV-1+1)            (LV: the vial's level)
    vial screen:    13>c.asNumber(CauldronInfo[4][0|this._DN4])          (upgradable below level 13)
    vial drop:      e._VialRNG=c.randomInt(1,100) ... e._VialRNG>=Math.round(100-AlchemyVialItemsPCT[v])

so a cauldron's next bubble needs ``unlock_fixed[N]`` of its bar while ``N`` is
below their count, and ``1 + (unlock_scale*(N-unlock_shift))**unlock_power *
unlock_growth**(N-unlock_shift)`` after; a vial's upgrade from level ``LV`` takes
``liquid_per_level * LV`` of its liquid, up to level ``vial_max_level``; a
dropped item finds its vial on a roll of 1 to ``vial_dice`` at or above
``vial_dice - chance``.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
)
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Code, Int, Number
from idleonwikibot.facts.shapes.pieces import Each, Pieces, Same
from idleonwikibot.models.world_2.alchemy.alchemy_rules import AlchemyRules
from idleonwikibot.repos._core.places import Place

#: The bubbles a cauldron has unlocked.
UNLOCKED = "DNSM.h.CauldStatDN1"


ALCHEMY_RULES = Fact(
    name="alchemy_rules",
    at=WHOLE_FILE,
    about="what a cauldron's next bubble needs, a vial's liquid per level and max level, and the vial roll",
    read=Pieces(
        anchor=(Literal("MaxCauldronQTY"), Literal("aVialsOverlay"), Literal("NewVial")),
        pieces=(
            Each(f"$at == {UNLOCKED} ? $unlock_fixed : $_", arms="at"),
            f"1 + pow($unlock_scale * ({UNLOCKED} - $unlock_shift), $unlock_power) * pow($unlock_growth, {UNLOCKED} - $unlock_shift)",
            "$level == 0 ? CustomLists.h.AlchemyVialQTYreq[$_] : $vial_liquid_per_level * $_",
            Same("$vial_max_level > CauldronInfo[4][this._DN4]"),
            "$_._VialRNG = random.randomInt(1, $vial_dice)",
            Same("round($against - CustomLists.h.AlchemyVialItemsPCT[$_])"),
        ),
        holes={
            "unlock_fixed": Number(),
            "unlock_scale": Number(),
            "unlock_shift": Number(),
            "unlock_power": Number(),
            "unlock_growth": Number(),
            "vial_liquid_per_level": Number(),
            "vial_dice": Number(),
            "vial_max_level": Number(),
            "at": Int(),
            "level": Code(),
            "against": Number(),
        },
        checks=("at", "level"),
        agree=(("vial_dice", "against"),),
    ),
    gives=AlchemyRules,
    place=Place("Alchemy"),
)
