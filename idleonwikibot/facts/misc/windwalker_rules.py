"""The Wind Walker's abominations and Compass costs, which the game keeps in code.

``_customBlock_Windwalker``::

    "InitializeTitanHP": Titans[i][1] = 400 + (123 + 2*Math.pow(i,3.5) + 50*Math.pow(i,2)) * Math.pow(2.4,i)
    "TitanWeakness":     50>MAP ? 0 : 100>MAP ? 3 : 150>MAP ? 2 : 200>MAP ? 1 : Titans[t][11] % 4
    "CompassUpgCost":    -1 != (""+CompassUpg[t][10]).indexOf("Path") && surplus = (Math.pow(3*LV,2)+12*LV)*Math.pow(1.1,LV),
                         ... * (surplus + Math.max(DustCost, 6.2) * ... * (CompassUpg[t][1]/2)
                         * Math.max(1, Math.pow(3.69 - RANDOlist[105+CompassUpg[t][10]].length/27,
                                                RANDOlist[105+CompassUpg[t][10]].indexOf(""+t)))
                         * Math.pow(CompassUpg[t][2], LV))
    abomination screen:  0==weakness ? "WEAK_TO_FIRE" : 1==weakness ? "WEAK_TO_WIND" : ...

(``MAP`` the abomination's map, column 2; ``LV`` the upgrade's level.) So
abomination ``i`` has ``hp_base + (hp_constant + hp_power_scale * i ** hp_power
+ hp_square_scale * i ** 2) * hp_growth ** i`` HP; its weakness is the element
of the first map threshold above its map, or column ``weakness_column`` modulo
the element count past the last; element ``k`` is ``elements[k]``. Level ``LV``
of Compass upgrade ``t`` costs ``dust_floor * base / cost_divisor * max(1,
(group_base - n / group_scale) ** position) * growth ** LV`` (``n`` its group's
size in ``RANDOlist[group_list + group]``, ``position`` its place there), plus
``((surplus_times * LV) ** 2 + surplus_add * LV) * surplus_growth ** LV`` when
its column ``surplus_column`` holds ``surplus_word``. ``dust_floor`` is the
least the server's ``DustCost`` can be, and the price the wiki shows.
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
from idleonwikibot.facts.shapes.holes import Code, Int, Number, Text
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.models.world_6.compass.windwalker_rules import WindwalkerRules
from idleonwikibot.repos._core.places import Place

#: An abomination's row, and a Compass upgrade's row and level.
TITAN = "CustomLists.h.Titans[$titan]"
UPGRADE = "CustomLists.h.CompassUpg[$upgrade]"
LV = "Compass[0][$upgrade]"
#: The screen's elements, as it writes them.
WEAK = "WEAK_TO_"


def _record(holes: dict[str, Any]) -> Record:
    """The holes as the record, the screen's element names in element order.

    Raises:
        FactNotFound: If the screen does not name every element the rule
            chooses between.
    """
    named = {**dict(zip(holes["shown"], holes["word"], strict=True)),
             **dict(zip(holes["last_shown"], holes["last_word"], strict=True))}
    if sorted(named) != list(range(holes["elements"])):
        raise FactNotFound(f"the abomination screen names elements {sorted(named)}, not 0 to {holes['elements']}")
    return {
        "hp_base": holes["hp_base"], "hp_constant": holes["hp_constant"],
        "hp_power_scale": holes["hp_power_scale"], "hp_power": holes["hp_power"],
        "hp_square_scale": holes["hp_square_scale"], "hp_growth": holes["hp_growth"],
        "weakness_below": [
            {"below": below, "element": element}
            for below, element in zip(holes["below"], holes["element"], strict=True)
        ],
        "weakness_column": holes["weakness_column"],
        "elements": [named[at].removeprefix(WEAK).title() for at in sorted(named)],
        "surplus_column": holes["surplus_column"], "surplus_word": holes["surplus_word"],
        "surplus_times": holes["surplus_times"], "surplus_add": holes["surplus_add"],
        "surplus_growth": holes["surplus_growth"], "dust_floor": holes["dust_floor"],
        "cost_divisor": holes["cost_divisor"], "group_base": holes["group_base"],
        "group_list": holes["group_list"], "group_scale": holes["group_scale"],
    }


WINDWALKER_RULES = Fact(
    name="windwalker_rules",
    at=WHOLE_FILE,
    about="the Wind Walker's abomination HP and weaknesses and the Compass upgrades' cost",
    read=Pieces(
        anchor=(Literal("InitializeTitanHP"), Literal("TitanWeakness"), Literal(WEAK + "FIRE")),
        pieces=(
            f'{TITAN}[1] = "" + ($hp_base + ($hp_constant + $hp_power_scale * pow($titan, $hp_power)'
            f" + $hp_square_scale * pow($titan, 2)) * pow($hp_growth, $titan))",
            Each("$below > CustomLists.h.Titans[$banded][2] ? $element : $_"),
            "$_ ? $_ : CustomLists.h.Titans[$weak][$weakness_column] % $elements",
            Each("this._GenINFO[10][12] == $shown ? ($_, this._DT3 = $word) : $_", arms="shown"),
            Each("this._GenINFO[10][12] == $last_shown && ($_, this._DT3 = $last_word)"),
            f'("" + {UPGRADE}[$surplus_column]).indexOf($surplus_word) != -1 && ($_'
            f" = ({LV} * $surplus_add + pow({LV} * $surplus_times, 2)) * pow($surplus_growth, {LV}))",
            "max(server.DustCost, $dust_floor)",
            f"{UPGRADE}[1] / $cost_divisor",
            f"pow($group_base - CustomLists.h.RANDOlist[round({UPGRADE}[10] + $group_list)].length / $group_scale, $_)",
        ),
        holes={
            "hp_base": Number(0, 1e9), "hp_constant": Number(0, 1e9), "hp_power_scale": Number(0, 1e9),
            "hp_power": Number(0, 100), "hp_square_scale": Number(0, 1e9), "hp_growth": Number(0, 100),
            "below": Number(0, 1e6), "element": Int(0, 100), "weakness_column": Int(0, 100),
            "elements": Int(1, 100), "shown": Int(0, 100), "word": Text(), "last_shown": Int(0, 100),
            "last_word": Text(), "surplus_column": Int(0, 100), "surplus_word": Text(),
            "surplus_times": Number(0, 1e6), "surplus_add": Number(0, 1e6), "surplus_growth": Number(0, 100),
            "dust_floor": Number(0, 1e6), "cost_divisor": Number(0, 1e6), "group_base": Number(0, 1e6),
            "group_list": Int(0, 10_000), "group_scale": Number(0, 1e6),
            "titan": Code(), "weak": Code(), "banded": Code(), "upgrade": Code(),
        },
        record=_record,
    ),
    gives=WindwalkerRules,
    publish=OneRow("windwalker", place=Place("Compass")),
)
