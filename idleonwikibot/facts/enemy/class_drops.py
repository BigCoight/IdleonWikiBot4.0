"""What a monster drops for the three Master Classes, as ``MonsterKill`` and the class blocks decide.

Each class rolls once per kill, and only on a monster whose first drop is its
coins (``MonsterDrops[mob][0][0] == "COIN"``) and whose id holds none of the
class's ``excluded`` fragments, off map ``excluded_map``::

    Death Bringer   GrimoireWraith:    chance > random  ->  1..most x "Bone" + GrimoireBoneType(coins),
                                                            GrimoireBoneQTYbase(coins) each
    Wind Walker     CompassTempest:    chance > random  ->  1..most x "Dust" + CompassDustType(coins)
    Arcane Cultist  TesseractArcanist: chance > random  ->  1..most x "Tach" + ArcaneTachyonType(coins),
                                                            ArcaneTachyonQTYbase(coins) each

A type rule is the kind whose ``listed`` coin amounts hold the coins, else the
first of ``ranges`` the coins reach (``min(⌊coins / per⌋ % modulo, most)``),
else ``otherwise``. A quantity rule is the first step whose ``type_from`` the
type reaches: a ``listed`` amount, else
``max(least, (max(1, coins - after) / divide) ** power)``.

The Wind Walker's dust rules are `tempest_drops`'. Outside its roll, and with
no exclusion, a Wind Walker's kill also drops Novadust (``novadust_item``) and
a medallion (``medallion_item``) from a monster ``RANDOlist[medallion_list]``
names.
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
from idleonwikibot.models.enemy.class_drops import ClassDrops

NUMBER = r"(-?\d+(?:\.\d+)?(?:e-?\d+)?|\.\d+)"
NUM = NUMBER.replace("(", "(?:", 1)
COINS = r"(?:Math\.floor\(t\)|t)"


def _branch(text: str, key: str, then: str) -> str:
    """The expression ``key`` returns, up to the marker that follows it."""
    start = text.find(f'"{key}"==e')
    if start < 0:
        raise FactNotFound(f"{key}: not in the code")
    body = text[start + len(key) + 5:]
    body = body[1:] if body[:1] in "?)" else body
    body = body.removeprefix("return").lstrip()
    end = body.find(then)
    if end < 0:
        raise FactNotFound(f"{key}: no end marker {then!r}")
    return body[:end]


def _types(chain: str, key: str) -> dict[str, Any]:
    listed: dict[str, list[float]] = {}
    for group, kind in re.findall(r"((?:" + NUM + "==" + COINS + r"\|\|)*" + NUM + "==" + COINS + r")\?(\d+):", chain):
        listed.setdefault(kind, [])
        listed[kind] += [float(one) for one in re.findall(NUMBER + "==" + COINS, group)]
    ranges = [
        {"start": float(low), "per": float(per), "modulo": int(modulo), "most": int(most)}
        for low, per, modulo, most in re.findall(
            NUMBER + r"<=t\?Math\.min\(Math\.floor\(t/" + NUMBER + r"\)%(\d+),(\d+)\):", chain)
    ]
    last = re.search(r":(\d+)$", chain)
    if not ranges or last is None:
        raise FactNotFound(f"{key}: another shape: {chain[:120]}")
    return {"listed": {kind: sorted(set(values)) for kind, values in sorted(listed.items())},
            "ranges": ranges, "otherwise": int(last.group(1))}


def _curve(text: str) -> dict[str, float] | None:
    """``[Math.max(least,]Math.pow(Math.max(1,t[-after])[/divide],power)[)]``."""
    found = re.fullmatch(
        r"(?:Math\.max\(" + NUMBER + r",)?Math\.pow\(Math\.max\(1,t(?:-" + NUMBER + r")?\)(?:/" + NUMBER + r")?,"
        + NUMBER + r"\)\)?", text)
    if found is None:
        return None
    least, after, divide, power = found.groups()
    return {"least": float(least or 0), "after": float(after or 0), "divide": float(divide or 1),
            "power": float(power)}


def _quantities(chain: str, key: str, type_key: str) -> list[dict[str, Any]]:
    """Each ``type_from<=TYPE ? amount :`` step, then the fallback after the last."""
    parts = re.split(r'(\d+)<=m\._customBlock_\w+\("' + type_key + r'",t,0\)\?', chain)
    if len(parts) < 3 or parts[0]:
        raise FactNotFound(f"{key}: another shape: {chain[:120]}")
    kinds, bodies = parts[1::2], parts[2::2]
    last, _, fallback = bodies[-1].rpartition(":")
    bodies = [body.removesuffix(":") for body in bodies[:-1]] + [last]
    steps: list[dict[str, Any]] = []
    for kind, body in [*zip(kinds, bodies, strict=True), ("0", fallback)]:
        listed = {str(float(coins)): float(amount)
                  for coins, amount in re.findall(NUMBER + r"==t\?" + NUMBER + ":", body)}
        curve = _curve(re.sub(r"(?:" + NUM + r"==t\?" + NUM + ":)+", "", body))
        if curve is None:
            raise FactNotFound(f"{key}: step {kind} is another shape: {body[:80]}")
        steps.append({"type_from": int(kind), **curve, "listed": listed})
    return steps


def _roll(text: str, anchor: str, name: str) -> dict[str, Any]:
    """The class's roll: its chance, how many drop, what it skips and the item it names."""
    start = text.find(anchor)
    if start < 0:
        raise FactNotFound(f"{name}: the class's kill block is not in the code")
    block = text[start:start + 1500]
    head = block[:block.find("{for(")]
    chance = re.search(NUMBER + r">c\.randomFloat\(\)", head)
    most = re.search(r"\{for\(e=0,t=c\.randomInt\(1,(\d+)\);", block)
    item = re.search(r'q\._customBlock_DropSomething\("(\w+)"\+m\._customBlock_', block)
    if chance is None or most is None or item is None or '"COIN"==' not in head:
        raise FactNotFound(f"{name}: the roll is not the shape it was")
    excluded_map = re.search(r'(\d+)!=a\.engine\.getGameAttribute\("CurrentMap"\)', head)
    return {
        "chance": float(chance.group(1)),
        "most": int(most.group(1)),
        "excluded": re.findall(r'-1==\(""\+r\._MonsterType\)\.indexOf\("(\w+)"\)', head),
        "excluded_map": int(excluded_map.group(1)) if excluded_map else None,
        "item_prefix": item.group(1),
    }


def read_class_drops(root: Node, source: bytes) -> Record:
    """The rules above.

    Raises:
        FactNotFound: If a rule is missing or not the shape above.
    """
    text = text_of(root, source)
    bones = _roll(text, '0<x._customBlock_GetBuffBonuses(195,1)&&1==m._customBlock_Summoning("GrimoireWraith",0,0)',
                  "bones")
    dust = _roll(text, '1==m._customBlock_Windwalker("CompassTempest",0,0)){if(', "dust")
    tachyons = _roll(text, '1==m._customBlock_ArcaneType("TesseractArcanist",0,0)){if(', "tachyons")
    bones["types"] = _types(_branch(text, "GrimoireBoneType", ";if("), "GrimoireBoneType")
    bones["quantities"] = _quantities(_branch(text, "GrimoireBoneQTYbase", ";if("), "GrimoireBoneQTYbase",
                                      "GrimoireBoneType")
    tachyons["types"] = _types(_branch(text, "ArcaneTachyonType", ':"ArcaneTachyonQTYbase"'), "ArcaneTachyonType")
    tachyons["quantities"] = _quantities(_branch(text, "ArcaneTachyonQTYbase", ":0}"), "ArcaneTachyonQTYbase",
                                         "ArcaneTachyonType")
    medallion = re.search(r'D\.contains\(a\.engine\.getGameAttribute\("CustomLists"\)\.h\.RANDOlist\[(\d+)\],""\+r\.'
                          r'_MonsterType\)&&\(a\.engine\.gameAttributes\.h\.DummyText3="(\w+)"', text)
    novadust = re.search(r'm\._customBlock_Windwalker\("TempestNovadustChance",0,0\)&&1<=m\._customBlock_Windwalker'
                         r'\("CompassBonus",\d+,0\)&&q\._customBlock_DropSomething\("(\w+)"', text)
    if medallion is None or novadust is None:
        raise FactNotFound("the medallion or Novadust drop is not the shape it was")
    return {
        "bones": bones,
        "dust": dust,
        "tachyons": tachyons,
        "medallion_list": int(medallion.group(1)),
        "medallion_item": medallion.group(2),
        "novadust_item": novadust.group(1),
    }


CLASS_DROPS = Fact(
    name="class_drops",
    at=WHOLE_FILE,
    about="the Death Bringer, Wind Walker and Arcane Cultist kill drops: who gives them, which, and how many",
    read=read_class_drops,
    gives=ClassDrops,
    publish=OneRow("classes", category="Enemies"),
)
