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

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    OneRow,
    Record,
)
from idleonwikibot.models.misc.windwalker_rules import WindwalkerRules

NUMBER = r"(\d+(?:\.\d+)?|\.\d+)"
ROW = r'a\.engine\.getGameAttribute\("CustomLists"\)\.h\.'
LV = r'c\.asNumber\(a\.engine\.getGameAttribute\("Compass"\)\[0\]\[0\|t\]\)'


def _one(pattern: str, text: str, what: str) -> tuple[str, ...]:
    found = set(re.findall(pattern, text))
    if len(found) != 1:
        raise FactNotFound(f"{what}: {len(found)} different matches of its rule")
    one = found.pop()
    return one if isinstance(one, tuple) else (one,)


def read_windwalker_rules(root: Node, source: bytes) -> Record:
    """The constants above.

    Raises:
        FactNotFound: If a rule is missing or not the shape above.
    """
    text = text_of(root, source)
    hp = _one(
        ROW
        + r'Titans\[_\]\[1\]=""\+\('
        + NUMBER
        + r"\+\("
        + NUMBER
        + r"\+"
        + NUMBER
        + r"\*Math\.pow\(_,"
        + NUMBER
        + r"\)\+"
        + NUMBER
        + r"\*Math\.pow\(_,2\)\)\*Math\.pow\("
        + NUMBER
        + r",_\)\)",
        text,
        "InitializeTitanHP",
    )
    chain = _one(r'"TitanWeakness"==e\)return ([^;]*);', text, "TitanWeakness")[0]
    map_of = r"c\.asNumber\(" + ROW + r"Titans\[0\|t\]\[2\]\)"
    steps = re.findall(NUMBER + ">" + map_of + r"\?(\d+):", chain)
    last = re.search(r":c\.asNumber\(" + ROW + r"Titans\[0\|t\]\[(\d+)\]\)%(\d+)$", chain)
    if not steps or last is None:
        raise FactNotFound(f"TitanWeakness: another shape: {chain[:120]}")
    shown = re.findall(
        r'(\d+)==this\._GenINFO\[10\]\[12\](?:\?|&&)\(e\.setFont\(c\.getFont\(\d+\)\),this\._DT3="WEAK_TO_(\w+)"\)',
        text,
    )
    names = {int(at): name.title() for at, name in shown}
    if sorted(names) != list(range(int(last.group(2)))):
        raise FactNotFound(
            f"the abomination screen names elements {sorted(names)}, not 0 to {last.group(2)}"
        )
    surplus = _one(
        r'-1!=\(""\+h\.string\('
        + ROW
        + r'CompassUpg\[0\|t\]\[(\d+)\]\)\)\.indexOf\("(\w+)"\)&&\(e=a\.engine\.'
        r'getGameAttribute\("DNSM"\),i=\(Math\.pow\('
        + NUMBER
        + r"\*"
        + LV
        + r",2\)\+"
        + NUMBER
        + r"\*"
        + LV
        + r"\)\*Math\.pow\("
        + NUMBER
        + ","
        + LV
        + r"\)",
        text,
        "CompassUpgCost's surplus",
    )
    cost = _one(
        r'Math\.max\(u\.getServerVarLoad\("DustCost"\),'
        + NUMBER
        + r"\)\*[^;]*?\*\(c\.asNumber\("
        + ROW
        + r"CompassUpg\[0\|t\]\[1\]\)/"
        + NUMBER
        + r"\)\*Math\.max\(1,Math\.pow\("
        + NUMBER
        + "-"
        + ROW
        + r"RANDOlist\[Math\.round\((\d+)\+c\.asNumber\("
        + ROW
        + r"CompassUpg\[0\|t\]\[10\]\)\)\]\.length/"
        + NUMBER,
        text,
        "CompassUpgCost",
    )
    return {
        "hp_base": float(hp[0]),
        "hp_constant": float(hp[1]),
        "hp_power_scale": float(hp[2]),
        "hp_power": float(hp[3]),
        "hp_square_scale": float(hp[4]),
        "hp_growth": float(hp[5]),
        "weakness_below": [{"below": float(below), "element": int(element)} for below, element in steps],
        "weakness_column": int(last.group(1)),
        "elements": [names[at] for at in sorted(names)],
        "surplus_column": int(surplus[0]),
        "surplus_word": surplus[1],
        "surplus_times": float(surplus[2]),
        "surplus_add": float(surplus[3]),
        "surplus_growth": float(surplus[4]),
        "dust_floor": float(cost[0]),
        "cost_divisor": float(cost[1]),
        "group_base": float(cost[2]),
        "group_list": int(cost[3]),
        "group_scale": float(cost[4]),
    }


WINDWALKER_RULES = Fact(
    name="windwalker_rules",
    at=WHOLE_FILE,
    about="the Wind Walker's abomination HP and weaknesses and the Compass upgrades' cost",
    read=read_windwalker_rules,
    gives=WindwalkerRules,
    publish=OneRow("windwalker", category="Misc"),
)
