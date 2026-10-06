"""What a monster drops in Tempest Form, which the game keeps in code.

``_customBlock_Windwalker``, each rule reading ``t``, the quantity of the
monster's first drop (``MonsterDrops[mob][0][2]``, its coins)::

    "CompassDustType":    145e3==⌊t⌋||72e3==⌊t⌋||... ? 0 : 310==⌊t⌋||... ? 1 : ... :
                          5e3<=t ? Math.min(⌊t/35⌋%4,3) : 1e3<=t ? Math.min(⌊t/35⌋%3,2) : 350<=t ? ... : 0
    "CompassDustQTYbase": 3<=TYPE ? Math.pow(Math.max(1,t-4999)/3,.9) : ... : Math.pow(Math.max(1,t)/2,.9)
    "TempestWepDrop":     5>⌊t/3⌋%16 ? (unlocked ? ⌊t/3⌋%16 : -1) : 670==t||... ? 4 : 1850==t||... ? 3 : -1
    "TempestRingDrop":    9>⌊t/2⌋%42 ? (unlocked ? ⌊t/2⌋%42 : -1) : 460==t||... ? 3 : -1
    "MobWeakness":        Math.round(t/17)%4
    "TempestWepDropChance" 625e-6 * ...,  "TempestRingDropChance" 5e-4 * ...,
    "TempestStoneDropChance" .0025 * ..., "TempestNovadustChance" 1e-4 * ...,
    "TempestMedallionDropChance" ... * 1/(5e3*Math.pow(1+⌊MAP/50⌋,3))
    AFK info:             "FIGHTING"==AFKtype ? (Defence/2, 1.5*Defence)      (accuracy for 5% and 100% to hit)

(``⌊⌋`` Math.floor.) A dust type is the one whose listed quantities hold ``t``,
else the first range ``t`` reaches: ``⌊t / per⌋ % modulo``, at most ``most``;
its base quantity ``((max(1, t - after)) / divide) ** power`` for the first of
``quantities`` its type reaches. A weapon (``EquipmentBowsTempest<n>``) or ring
(``EquipmentRingsTempest<n>``) is ``⌊t / per⌋ % modulo`` below ``below``, else
the one whose listed quantities hold ``t``, else none. Chances are before the
player's own bonuses; a medallion's is ``1 / (medallion_base * (1 + ⌊map /
medallion_per⌋) ** medallion_power)``. The accuracy a fighting monster needs
is its defence over ``accuracy_low_divide`` to hit 5% of the time, times
``accuracy_high_times`` to hit always.
"""

from __future__ import annotations

import re
from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    OneRow,
    Record,
)
from idleonwikibot.models.misc.tempest_drops import TempestDrops

NUMBER = r"(-?\d+(?:\.\d+)?(?:e-?\d+)?|\.\d+)"
#: A number inside a larger capture: not captured on its own.
NUM = NUMBER.replace("(", "(?:", 1)
FLOOR = r"Math\.floor\(t\)"


def _branch(text: str, key: str) -> str:
    found = re.findall(r'"' + key + r'"==e\)return ?([^;]*);', text)
    if len(set(found)) != 1:
        raise FactNotFound(f"{key}: {len(set(found))} different matches of its rule")
    return str(found[0])


def _number(text: str) -> float:
    return float(text)


def _dust_types(chain: str) -> dict[str, Any]:
    listed: dict[int, list[float]] = {}
    for group, kind in re.findall(r"((?:" + NUM + "==" + FLOOR + r"\|\|)*" + NUM + "==" + FLOOR + r")\?(\d+):",
                                  chain):
        listed[int(kind)] = sorted({_number(one) for one in re.findall(NUMBER + "==" + FLOOR, group)})
    ranges = [
        {"start": _number(low), "per": _number(per), "modulo": int(modulo), "most": int(most)}
        for low, per, modulo, most in re.findall(
            NUMBER + r"<=t\?Math\.min\(Math\.floor\(t/" + NUMBER + r"\)%(\d+),(\d+)\):", chain)
    ]
    last = re.search(r":(\d+)$", chain)
    if not listed or not ranges or last is None:
        raise FactNotFound(f"CompassDustType: another shape: {chain[:120]}")
    return {"listed": {str(kind): values for kind, values in sorted(listed.items())}, "ranges": ranges,
            "otherwise": int(last.group(1))}


def _dust_quantities(chain: str) -> list[dict[str, float]]:
    steps = [
        {"type_from": _number(kind), "after": _number(after), "divide": _number(divide), "power": _number(power)}
        for kind, after, divide, power in re.findall(
            r"(\d+)<=m\._customBlock_Windwalker\(\"CompassDustType\",t,0\)\?Math\.pow\(Math\.max\(1,t-" + NUMBER
            + r"\)/" + NUMBER + "," + NUMBER + r"\):", chain)
    ]
    last = re.search(r":Math\.pow\(Math\.max\(1,t\)/" + NUMBER + "," + NUMBER + r"\)$", chain)
    if not steps or last is None:
        raise FactNotFound(f"CompassDustQTYbase: another shape: {chain[:120]}")
    steps.append({"type_from": 0.0, "after": 0.0, "divide": _number(last.group(1)), "power": _number(last.group(2))})
    return steps


def _gear(chain: str, key: str) -> dict[str, Any]:
    head = re.match(r"(\d+)>Math\.floor\(t/(\d+)\)%(\d+)\?", chain)
    if head is None:
        raise FactNotFound(f"{key}: another shape: {chain[:120]}")
    listed = {}
    for group, kind in re.findall(r"((?:" + NUM + r"==t\|\|)*" + NUM + r"==t)\?(\d+):", chain):
        listed[kind] = sorted({_number(one) for one in re.findall(NUMBER + "==t", group)})
    return {"below": int(head.group(1)), "per": int(head.group(2)), "modulo": int(head.group(3)), "listed": listed}


def _chance(chain: str, key: str) -> float:
    found = re.match(NUMBER + r"\*", chain)
    if found is None:
        raise FactNotFound(f"{key}: another shape: {chain[:120]}")
    return _number(found.group(1))


def read_tempest_drops(root: Node, source: bytes) -> Record:
    """The rules above.

    Raises:
        FactNotFound: If a rule is missing or not the shape above.
    """
    text = text_of(root, source)
    weakness = re.fullmatch(r"Math\.round\(t/(\d+)\)%(\d+)", _branch(text, "MobWeakness"))
    medallion = re.search(r"\(1/\(" + NUMBER + r"\*Math\.pow\(1\+Math\.floor\(a\.engine\.getGameAttribute\(\"CurrentMap\"\)/"
                          + r"(\d+)\)," + NUMBER + r"\)\)\)", _branch(text, "TempestMedallionDropChance"))
    if weakness is None or medallion is None:
        raise FactNotFound("MobWeakness or TempestMedallionDropChance: another shape")
    defence = r'c\.asNumber\(_\.h\[o\]\.h\.Defence\)'
    accuracy = set(re.findall(r"r\.push\(" + defence + r"/" + NUMBER + r"\),[^;]{0,200}?r\.push\(" + NUMBER + r"\*"
                              + defence + r"\)\)", text))
    if len(accuracy) != 1:
        raise FactNotFound(f"the AFK info's accuracy: {len(accuracy)} different matches")
    low, high = accuracy.pop()
    return {
        "dust_types": _dust_types(_branch(text, "CompassDustType")),
        "dust_quantities": _dust_quantities(_branch(text, "CompassDustQTYbase")),
        "weapons": _gear(_branch(text, "TempestWepDrop"), "TempestWepDrop"),
        "rings": _gear(_branch(text, "TempestRingDrop"), "TempestRingDrop"),
        "weakness_per": int(weakness.group(1)),
        "weakness_modulo": int(weakness.group(2)),
        "weapon_chance": _chance(_branch(text, "TempestWepDropChance"), "TempestWepDropChance"),
        "ring_chance": _chance(_branch(text, "TempestRingDropChance"), "TempestRingDropChance"),
        "stone_chance": _chance(_branch(text, "TempestStoneDropChance"), "TempestStoneDropChance"),
        "novadust_chance": _chance(_branch(text, "TempestNovadustChance"), "TempestNovadustChance"),
        "medallion_base": _number(medallion.group(1)),
        "medallion_per": int(medallion.group(2)),
        "medallion_power": _number(medallion.group(3)),
        "accuracy_low_divide": _number(low),
        "accuracy_high_times": _number(high),
    }


TEMPEST_DROPS = Fact(
    name="tempest_drops",
    at=WHOLE_FILE,
    about="what a monster drops in Tempest Form: dust, weapon and ring by its coins, and each drop's chance",
    read=read_tempest_drops,
    gives=TempestDrops,
    publish=OneRow("tempest", category="Misc"),
)
