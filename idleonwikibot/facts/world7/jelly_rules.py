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
    "BossAtkCD":  Math.max(10,120-20*Math.floor(t/6))   (1.24 on: Math.max(10,120-t/6*20))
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

from typing import Any

from idleonwikibot.core.extract.facts import Block, Fact, FactNotFound, OneRow, Record
from idleonwikibot.facts.shapes.holes import Calls, Code, Int, Number, Words
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.variants import Variants
from idleonwikibot.models.world_7.jelly_operation.jelly_rules import JellyRules
from idleonwikibot.repos._core.places import Place

#: An upgrade's level, the number of the upgrade asked about, and the
#: operation's input (an upgrade, a level, a cell).
QTY = 'JellyOperation("UpgradeQTY", ${}, 0)'
T = "$t"

def branch(key: str, value: str) -> str:
    """A piece that is the value ``JellyOperation`` returns for ``key``."""
    return f'if ($_ == "{key}") {{ return {value} }}'


#: The record's numbers read as they are written: these are counts and indexes.
WHOLE = frozenset({
    "discount_upgrade", "level_damage_upgrade", "cells_most", "fever_upgrade", "viruses_upgrade",
    "steroid_upgrade",
})  # fmt: skip


def _record(holes: dict[str, Any]) -> Record:
    """The holes as the record.

    Raises:
        FactNotFound: If the boss's listed health is not as long as its first
            levels, or the cells' cooldowns and damages differ in count.
    """
    listed = [float(one) for one in holes["hp_listed"]]
    if len(listed) != holes["hp_count"]:
        raise FactNotFound(f"JellyOperation BossHP lists {len(listed)} values for the first {holes['hp_count']}")
    cooldowns = [float(one) for one in holes["cooldowns"]]
    damages = [float(one) for one in holes["damages"]]
    if len(cooldowns) != len(damages):
        raise FactNotFound(f"JellyOperation lists {len(cooldowns)} cell cooldowns and {len(damages)} cell damages")
    held = {**holes, "hp_listed": listed, "hp_tier_after": -holes["hp_tier_after"], "cooldowns": cooldowns,
            "damages": damages, "cultivation_upgrades": holes["cultivation_upgrades"]}
    order = (
        "research_base", "research_step", "research_every", "research_less_every", "cost_floor",
        "cost_position_divisor", "cost_constant", "cost_linear", "cost_growth_base", "cost_growth_after",
        "cost_growth_divisor", "cost_growth_from", "cost_late_growth", "cost_late_from", "discount_upgrade",
        "exp_base", "exp_growth", "hp_listed", "hp_base", "hp_growth", "hp_after", "hp_tier_step",
        "hp_tier_after", "hp_tier_every", "time_base", "time_step", "time_every", "attack_least",
        "attack_base", "attack_step", "attack_every", "cooldown_scale", "cooldowns", "damage_scale",
        "damages", "level_damage_upgrade", "level_damage_divisor", "cells_most", "cultivation_upgrades",
        "fever_upgrade", "organelle_speed", "viruses_base", "viruses_upgrade", "steroid_base",
        "steroid_upgrade",
    )
    return {name: held[name] for name in order}


#: The obstruction's attack interval, newest form first, each with whether it falls in steps:
#: by ``attack_step`` every ``attack_every`` obstructions up to 1.23, smoothly from 1.24.
ATTACKS: tuple[tuple[str, bool], ...] = (
    (f"max($attack_least, $attack_base - {T} / $attack_every * $attack_step)", False),
    (f"max($attack_least, $attack_base - $attack_step * floor({T} / $attack_every))", True),
)


def _read(attack: str, stepped: bool) -> Pieces:
    """The block's pieces with ``attack`` for the attack interval's."""
    return Pieces(
        pieces=(
            f"$research_base + ($research_step * {T} + (floor({T} / $research_every)"
            f" + -1 * floor({T} / $research_less_every)))",
            f"{T} == 0 ? 0 : max($cost_floor, DNSM.h.JellzUpgCostDN) * (1 + {T} / $cost_position_divisor)"
            f" * ($cost_constant + $cost_linear * {T} + pow(max(0, {T}), 2))"
            f" * pow($cost_growth_base + max(0, {T} - $cost_growth_after) / $cost_growth_divisor,"
            f" max(0, {T} - $cost_growth_from)) * pow($cost_late_growth, max(0, {T} - $cost_late_from))"
            f" * (1 / (1 + {QTY.format('discount_upgrade')} / 100)) * $$$",
            f"pow($exp_growth, Research[16][{T}]) * $exp_base",
            f'$hp_count > {T} ? $hp_listed.split(" ")[{T}] : (1 + $hp_tier_step * floor(({T} + $hp_tier_after)'
            f" / $hp_tier_every)) * pow($hp_growth, {T} - $hp_after) * $hp_base",
            f"$time_base + $time_step * floor({T} / $time_every)",
            attack,
            f'DNSM.h.JelBaseCD = $cooldowns.split(" ")[{T}] * $cooldown_scale',
            f'DNSM.h.JelBaseCD = $damages.split(" ")[{T}]',
            "DNSM.h.JelBaseCD * $damage_scale * $$$",
            f"1 + Research[16][{T}] * (1 + {QTY.format('level_damage_upgrade')}) / $level_damage_divisor",
            branch("UnitsOwned", "round(min($cells_most, $cultivation_upgrades))"),
            branch("FEVERunlocked", f"{QTY.format('fever_upgrade')} >= 1 ? 1 : 0"),
            "($$$ || $_ == 99) ? $organelle_speed + min($_, $_) : $_",
            branch("VirusesAllowed", f"round($viruses_base + {QTY.format('viruses_upgrade')})"),
            branch("RoidMulti", f"1 + ($steroid_base + {QTY.format('steroid_upgrade')}) / 100"),
        ),
        holes={
            "research_base": Number(0, 1e6), "research_step": Number(0, 1e6), "research_every": Number(0, 1e6),
            "research_less_every": Number(0, 1e6), "cost_floor": Number(0, 1e6),
            "cost_position_divisor": Number(0, 1e6), "cost_constant": Number(0, 1e6),
            "cost_linear": Number(0, 1e6), "cost_growth_base": Number(0, 1e6),
            "cost_growth_after": Number(0, 1e6), "cost_growth_divisor": Number(0, 1e6),
            "cost_growth_from": Number(0, 1e6), "cost_late_growth": Number(0, 1e6),
            "cost_late_from": Number(0, 1e6), "discount_upgrade": Int(0, 1000), "exp_base": Number(0, 1e9),
            "exp_growth": Number(0, 100), "hp_count": Int(1, 1000), "hp_listed": Words(" "),
            "hp_base": Number(0, 1e15), "hp_growth": Number(0, 100), "hp_after": Number(0, 1e6),
            "hp_tier_step": Number(0, 1e6), "hp_tier_after": Number(-1e6, 0), "hp_tier_every": Number(0, 1e6),
            "time_base": Number(0, 1e6), "time_step": Number(0, 1e6), "time_every": Number(0, 1e6),
            "attack_least": Number(0, 1e6), "attack_base": Number(0, 1e6), "attack_step": Number(0, 1e6),
            "attack_every": Number(0, 1e6), "cooldown_scale": Number(0, 1e6), "cooldowns": Words(" "),
            "damage_scale": Number(0, 1e6), "damages": Words(" "), "level_damage_upgrade": Int(0, 1000),
            "level_damage_divisor": Number(0, 1e6), "cells_most": Int(1, 1000),
            "cultivation_upgrades": Calls("JellyOperation", "UpgradeQTY"), "fever_upgrade": Int(0, 1000),
            "organelle_speed": Number(0, 1e6), "viruses_base": Number(0, 1e6), "viruses_upgrade": Int(0, 1000),
            "steroid_base": Number(0, 1e6), "steroid_upgrade": Int(0, 1000), "t": Code(),
        },
        record=lambda holes: {**_record(holes), "attack_stepped": stepped},
    )


JELLY_RULES = Fact(
    name="jelly_rules",
    at=Block("JellyOperation"),
    about="the Jelly Operator's upgrade costs, obstructions, cell stats and level scaling",
    read=Variants(tuple(_read(attack, stepped) for attack, stepped in ATTACKS)),
    gives=JellyRules,
    publish=OneRow("jelly", place=Place("Jelly Operation")),
)
