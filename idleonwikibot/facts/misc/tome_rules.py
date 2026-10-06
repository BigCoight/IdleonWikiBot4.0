"""The Tome's bonuses, read from the rules that compute them.

``Summoning("TomeBonus", t)`` answers each of the Tome's bonuses by its
number, in Tome points (``points``, the Tome screen's ``_GenInfo[84]``)::

    0 == t ? 10 * Math.pow(Math.floor(points / 100), .7) * (1 + ...)
    : 1 == t ? 1 == OptionsListAccount[196] ? 4 * Math.pow(Math.floor(Math.max(0, points - 4e3) / 100), .7) * (...) : 0
    : 3 == t ? DNSM.AlchBubbles.W8
    : 6 == t ? 1 == Summoning("EventShopOwned", 0) ? 4 * Math.pow(Math.floor(points / 1e3), .4) * (...) : 0 ...

so each is a coefficient times a floored, offset, divided point count to a
power, behind an account slot or an event-shop upgrade; or a bubble's value.
The screen draws bonuses 6 and 7 beside 0 and 2, as their multipliers.

The epilogue's bonuses (``Thingies("LoreEpiBon", i)``) share one shape:
``max * x / (half + x)``, ``x = Math.floor(Math.max(0, points - from) / step) ** power``,
``max`` and ``from`` each bonus's own (``Spelunky[21]``).
"""

from __future__ import annotations

import re

from pydantic import Field
from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.rule_expressions import branch_node
from idleonwikibot.facts.world7.table_rules import function_body
from idleonwikibot.models.base import Model

NUMBER = r"\d*\.?\d+(?:e\d+)?"
POINTS = r"c\.asNumber\(n\.__cast\(a\.engine\.getGameAttribute\(\"PixelHelperActor\"\)\[4\]\.behaviors\.getBehavior\(\"ActorEvents_229\"\),mb\)\._GenInfo\[84\]\)"
NEEDS = (r"(?:1==a\.engine\.getGameAttribute\(\"OptionsListAccount\"\)\[(\d+)\]\?"
         r"|1==m\._customBlock_Summoning\(\"EventShopOwned\",(\d+),0\)\?)?")
ARM = re.compile(
    rf"(\d+)==t(?:&&1==m\._customBlock_Summoning\(\"EventShopOwned\",(\d+),0\))?\?{NEEDS}"
    rf"({NUMBER})\*Math\.pow\(Math\.floor\((?:Math\.max\(0,)?{POINTS}(?:-({NUMBER}))?\)?/({NUMBER})\),({NUMBER})\)"
)
BUBBLE = re.compile(r"(\d+)==t\?a\.engine\.getGameAttribute\(\"DNSM\"\)\.h\.AlchBubbles\.h\.(\w+)")
BESIDE = re.compile(
    r"(\d+)==i&&1==m\._customBlock_Summoning\(\"EventShopOwned\",(\d+),0\)&&\(.{0,500}?"
    r"m\._customBlock_Summoning\(\"TomeBonus\",(\d+),0\)", re.S)
EPILOGUE = re.compile(
    rf"Math\.pow\(Math\.floor\(Math\.max\(0,{POINTS}-c\.asNumber\([^;]{{0,200}}?\)\)/({NUMBER})\),({NUMBER})\)"
    rf"/\(({NUMBER})\+Math\.pow"
)


def _number(text: str | None) -> float | None:
    return float(text) if text else None


def read_tome_rules(root: Node, source: bytes) -> Record:
    """``{"bonuses": [...], "beside": {multiplier: base}, "epilogue": {...}}``.

    Raises:
        FactNotFound: If a bonus arm, the multipliers' places or the
            epilogue's shape is not found.
    """
    rule = text_of(branch_node(function_body(root, source, "Summoning"), source, "TomeBonus"), source)
    bonuses = []
    for at, owned, slot, upgrade, coefficient, offset, step, power in ARM.findall(rule):
        bonuses.append({
            "bonus": int(at), "coefficient": float(coefficient), "from": _number(offset) or 0.0,
            "step": float(step), "power": float(power),
            "slot": int(slot) if slot else None,
            "upgrade": int(upgrade or owned) if (upgrade or owned) else None,
        })
    bonuses += [{"bonus": int(at), "bubble": key} for at, key in BUBBLE.findall(rule)]
    if len(bonuses) < 2:
        raise FactNotFound(f"Summoning(\"TomeBonus\") reads as {len(bonuses)} bonuses")
    whole = source.decode("utf-8", "replace")
    beside = {int(multiplier): int(base) for base, _upgrade, multiplier in BESIDE.findall(whole)}
    shapes = set(EPILOGUE.findall(whole))
    if not beside or len(shapes) != 1:
        raise FactNotFound(f"the Tome's multipliers ({len(beside)}) or epilogue shape ({len(shapes)}) is not found once")
    step, power, half = shapes.pop()
    return {
        "bonuses": sorted(bonuses, key=lambda one: one["bonus"]),
        "beside": beside,
        "epilogue": {"step": float(step), "power": float(power), "half": float(half)},
    }


class Bonus(Model):
    """One of ``TomeRulesRecord.bonuses``."""

    bonus: int
    coefficient: float | None = None
    from_: float | None = Field(default=None, alias='from')
    step: float | None = None
    power: float | None = None
    slot: int | None = None
    upgrade: int | None = None
    bubble: str | None = None


class Epilogue(Model):
    """``TomeRulesRecord.epilogue``."""

    step: float
    power: float
    half: float


class TomeRulesRecord(Model):
    """The ``tome_rules`` record."""

    bonuses: list[Bonus]
    beside: dict[str, int]
    epilogue: Epilogue


TOME_RULES = Fact(
    name="tome_rules",
    at=WHOLE_FILE,
    about="the Tome's bonuses and its epilogue's shape, from the rules that compute them",
    read=read_tome_rules,
    gives=TomeRulesRecord,
)
