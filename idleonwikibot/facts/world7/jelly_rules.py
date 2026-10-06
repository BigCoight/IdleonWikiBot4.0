"""The Jelly Operator's rules, which the game keeps in ``_customBlock_JellyOperation``.

Each rule as the minified bundle writes it (``Q`` for ``JellyOperation("UpgradeQTY", ...)``,
``LV`` for a cell's level ``Research[16][t]``)::

    "UpgLvREQ":   15+(2*t+(Math.floor(t/15)+-1*Math.floor(t/11)))
    "UpgCost":    0==t ? 0 : Math.max(.1, base) * (1+t/7) * (6+5*t+Math.pow(Math.max(0,t),2))
                  * Math.pow(1.4+Math.max(0,t-3)/30, Math.max(0,t-4)) * Math.pow(1.3, Math.max(0,t-20))
                  * (1/(1+Q(34)/100)) * Math.pow(growth, level)
    "CellExpREQ": 20*Math.pow(1.3, LV)
    "BossHP":     12>t ? "100 200 ... 100000".split(" ")[t]
                       : 1e5*Math.pow(1.65,t-11)*(1+.9*Math.floor((t+-11)/12))
    "BossTime":   30+5*Math.floor(t/12)
    "BossAtkCD":  Math.max(10,120-20*Math.floor(t/6))
    "MainAtkCD":  1.5*"145 60 400 160 750 200 10 20 30".split(" ")[t] * ...
    "MainAtkDMG": 5*"1 1.2 12 6 20 1 2 4 1".split(" ")[t] * ... * (1+LV*(1+Q(17))/100) * ...
    "UnitsOwned": Math.round(Math.min(8, Q(0)+...+Q(7)))
    "FEVERunlocked": 1<=Q(16) ? 1 : 0
    "OrganelleSPD": ... 99==i ? 1.5+Math.min(.25, ...) : 1
    "VirusesAllowed": Math.round(1+Q(15))
    "RoidMulti":  1+(50+Q(29))/100

``t`` is the upgrade's place in the buying order (``UpgLvREQ``, ``UpgCost``),
the obstruction's place in the fight order (``Boss*``) or the cell's index
(``MainAtk*``). ``base`` and ``growth`` are ``JellyUPG`` columns 4 and 2 of
the upgrade at that place, a base of 0 read as 1.

The attack intervals are in frames: the timer the fight counts down loses 1/60
a frame, and the cell screen reports ``DMG * 60 / MainAtkCD`` as the cell's DPS.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import Block, Fact, FactNotFound, OneRow, Record
from idleonwikibot.models.world7.jelly_rules import JellyRules

NUMBER = r"(\d+(?:\.\d+)?(?:e\d+)?|\.\d+)"
QTY = r'q\._customBlock_JellyOperation\("UpgradeQTY",(\d+),0\)'
DNSM = r'a\.engine\.getGameAttribute\("DNSM"\)'
LIST = r'"([\d. ]+)"\.split\(" "\)\[0\|t\]'


def _one(pattern: str, text: str, what: str) -> tuple[str, ...]:
    found = set(re.findall(pattern, text))
    if len(found) != 1:
        raise FactNotFound(f"JellyOperation {what}: {len(found)} different matches of its rule")
    one = found.pop()
    return one if isinstance(one, tuple) else (one,)


def _numbers(listed: str) -> list[float]:
    return [float(one) for one in listed.split(" ")]


def read_jelly_rules(root: Node, source: bytes) -> Record:
    """The constants above, named.

    Raises:
        FactNotFound: If a rule is missing or not the shape above.
    """
    text = text_of(root, source)
    research = _one(
        rf'"UpgLvREQ"==e\)return {NUMBER}\+\({NUMBER}\*t\+\(Math\.floor\(t/{NUMBER}\)'
        rf"\+-1\*Math\.floor\(t/{NUMBER}\)\)\)",
        text,
        "UpgLvREQ",
    )
    cost = _one(
        rf"0==t\?0:Math\.max\({NUMBER},c\.asNumber\({DNSM}\.h\.JellzUpgCostDN\)\)"
        rf"\*\(1\+t/{NUMBER}\)\*\({NUMBER}\+{NUMBER}\*t\+Math\.pow\(Math\.max\(0,t\),2\)\)"
        rf"\*Math\.pow\({NUMBER}\+Math\.max\(0,t-{NUMBER}\)/{NUMBER},Math\.max\(0,t-{NUMBER}\)\)"
        rf"\*Math\.pow\({NUMBER},Math\.max\(0,t-{NUMBER}\)\)\*\(1/\(1\+{QTY}/100\)\)",
        text,
        "UpgCost",
    )
    exp = _one(
        rf'"CellExpREQ"==e\)return {NUMBER}\*Math\.pow\({NUMBER},'
        r'c\.asNumber\(a\.engine\.getGameAttribute\("Research"\)\[16\]\[0\|t\]\)\)',
        text,
        "CellExpREQ",
    )
    hp = _one(
        rf'"BossHP"==e\)return {NUMBER}>t\?c\.asNumber\({LIST}\):{NUMBER}\*Math\.pow\({NUMBER},t-{NUMBER}\)'
        rf"\*\(1\+{NUMBER}\*Math\.floor\(\(t\+-{NUMBER}\)/{NUMBER}\)\)",
        text,
        "BossHP",
    )
    time = _one(
        rf'"BossTime"==e\)return {NUMBER}\+{NUMBER}\*Math\.floor\(t/{NUMBER}\)', text, "BossTime"
    )
    attack = _one(
        rf'"BossAtkCD"==e\)return Math\.max\({NUMBER},{NUMBER}-{NUMBER}\*Math\.floor\(t/{NUMBER}\)\)',
        text,
        "BossAtkCD",
    )
    cooldown = _one(
        rf'"MainAtkCD"==e\)return i={DNSM},s={NUMBER}\*c\.asNumber\({LIST}\),i\.h\.JelBaseCD=s',
        text,
        "MainAtkCD",
    )
    damage = _one(
        rf'"MainAtkDMG"==e\)return i={DNSM},s=c\.asNumber\({LIST}\),i\.h\.JelBaseCD=s,{NUMBER}\*',
        text,
        "MainAtkDMG",
    )
    level_damage = _one(
        r'\(1\+c\.asNumber\(a\.engine\.getGameAttribute\("Research"\)\[16\]\[0\|t\]\)'
        rf"\*\(1\+{QTY}\)/{NUMBER}\)",
        text,
        "MainAtkDMG's level term",
    )
    owned = _one(rf'"UnitsOwned"==e\)return Math\.round\(Math\.min\({NUMBER},([^;]*?)\);', text, "UnitsOwned")
    cultivations = [int(one) for one in re.findall(QTY, owned[1])]
    fever = _one(rf'"FEVERunlocked"==e\)return 1<={QTY}\?1:0', text, "FEVERunlocked")
    organelle = _one(rf"99==i\?{NUMBER}\+Math\.min\({NUMBER},", text, "OrganelleSPD")
    viruses = _one(rf'"VirusesAllowed"==e\)return Math\.round\({NUMBER}\+{QTY}\)', text, "VirusesAllowed")
    roid = _one(rf'"RoidMulti"==e\)return 1\+\({NUMBER}\+{QTY}\)/100', text, "RoidMulti")
    listed = _numbers(hp[1])
    if len(listed) != int(float(hp[0])):
        raise FactNotFound(f"JellyOperation BossHP lists {len(listed)} values for the first {hp[0]}")
    cooldowns, damages = _numbers(cooldown[1]), _numbers(damage[0])
    if len(cooldowns) != len(damages):
        raise FactNotFound(
            f"JellyOperation lists {len(cooldowns)} cell cooldowns and {len(damages)} cell damages"
        )
    return {
        "research_base": float(research[0]),
        "research_step": float(research[1]),
        "research_every": float(research[2]),
        "research_less_every": float(research[3]),
        "cost_floor": float(cost[0]),
        "cost_position_divisor": float(cost[1]),
        "cost_constant": float(cost[2]),
        "cost_linear": float(cost[3]),
        "cost_growth_base": float(cost[4]),
        "cost_growth_after": float(cost[5]),
        "cost_growth_divisor": float(cost[6]),
        "cost_growth_from": float(cost[7]),
        "cost_late_growth": float(cost[8]),
        "cost_late_from": float(cost[9]),
        "discount_upgrade": int(cost[10]),
        "exp_base": float(exp[0]),
        "exp_growth": float(exp[1]),
        "hp_listed": listed,
        "hp_base": float(hp[2]),
        "hp_growth": float(hp[3]),
        "hp_after": float(hp[4]),
        "hp_tier_step": float(hp[5]),
        "hp_tier_after": float(hp[6]),
        "hp_tier_every": float(hp[7]),
        "time_base": float(time[0]),
        "time_step": float(time[1]),
        "time_every": float(time[2]),
        "attack_least": float(attack[0]),
        "attack_base": float(attack[1]),
        "attack_step": float(attack[2]),
        "attack_every": float(attack[3]),
        "cooldown_scale": float(cooldown[0]),
        "cooldowns": cooldowns,
        "damage_scale": float(damage[1]),
        "damages": damages,
        "level_damage_upgrade": int(level_damage[0]),
        "level_damage_divisor": float(level_damage[1]),
        "cells_most": int(float(owned[0])),
        "cultivation_upgrades": cultivations,
        "fever_upgrade": int(fever[0]),
        "organelle_speed": float(organelle[0]),
        "viruses_base": float(viruses[0]),
        "viruses_upgrade": int(viruses[1]),
        "steroid_base": float(roid[0]),
        "steroid_upgrade": int(roid[1]),
    }


JELLY_RULES = Fact(
    name="jelly_rules",
    at=Block("JellyOperation"),
    about="the Jelly Operator's upgrade costs, obstructions, cell stats and level scaling",
    read=read_jelly_rules,
    gives=JellyRules,
    publish=OneRow("jelly", category="Worlds/7"),
)
