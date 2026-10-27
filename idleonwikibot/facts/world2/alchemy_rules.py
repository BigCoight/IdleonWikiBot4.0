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

from typing import Any

from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    OneRow,
    Record,
)
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Code, Int, Number
from idleonwikibot.facts.shapes.pieces import Each, Pieces, Same
from idleonwikibot.models.world_2.alchemy.alchemy_rules import AlchemyRules
from idleonwikibot.repos._core.places import Place

#: The bubbles a cauldron has unlocked.
UNLOCKED = "DNSM.h.CauldStatDN1"


def _record(holes: dict[str, Any]) -> Record:
    """The holes as the record.

    Raises:
        FactNotFound: If the fixed requirements are not numbered 0, 1, ..., or
            the vial roll's target counts from another number than its dice.
    """
    if holes["at"] != list(range(len(holes["at"]))):
        raise FactNotFound(f"MaxCauldronQTY: the fixed requirements are numbered {holes['at']}, not 0, 1, ...")
    if holes["dice"] != holes["against"]:
        raise FactNotFound(f"the vial roll is 1 to {holes['dice']} but its target counts from {holes['against']}")
    return {
        "unlock_fixed": holes["fixed"],
        "unlock_scale": holes["scale"],
        "unlock_shift": holes["shift"],
        "unlock_power": holes["power"],
        "unlock_growth": holes["growth"],
        "vial_liquid_per_level": holes["liquid"],
        "vial_dice": holes["dice"],
        "vial_max_level": holes["most"],
    }


ALCHEMY_RULES = Fact(
    name="alchemy_rules",
    at=WHOLE_FILE,
    about="what a cauldron's next bubble needs, a vial's liquid per level and max level, and the vial roll",
    read=Pieces(
        anchor=(Literal("MaxCauldronQTY"), Literal("aVialsOverlay"), Literal("NewVial")),
        pieces=(
            Each(f"$at == {UNLOCKED} ? $fixed : $_", arms="at"),
            f"1 + pow($scale * ({UNLOCKED} - $shift), $power) * pow($growth, {UNLOCKED} - $shift)",
            "$level == 0 ? CustomLists.h.AlchemyVialQTYreq[$_] : $liquid * $_",
            Same("$most > CauldronInfo[4][this._DN4]"),
            "$_._VialRNG = random.randomInt(1, $dice)",
            Same("round($against - CustomLists.h.AlchemyVialItemsPCT[$_])"),
        ),
        holes={
            "at": Int(0, 100), "fixed": Number(0, 1e9), "scale": Number(0, 1e6), "shift": Number(0, 1e6),
            "power": Number(0, 100), "growth": Number(0, 100), "level": Code(), "liquid": Number(0, 1e6),
            "most": Number(0, 1e6), "dice": Number(1, 1e6), "against": Number(1, 1e6),
        },
        record=_record,
    ),
    gives=AlchemyRules,
    publish=OneRow("alchemy", place=Place("Alchemy")),
)
