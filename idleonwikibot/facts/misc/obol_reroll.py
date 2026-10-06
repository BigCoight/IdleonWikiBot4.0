"""What rerolling an obol at the altar can change, and how likely each change is.

The altar's reroll makes ``rolls`` independent rolls on the obol's bonus stats,
each a chain the code walks in order::

    1 == randomInt(0, 10) && Type != CIRCLE_OBOL && Type != SQUARE_OBOL ? Weapon_Power = randomInt(-1, 1)
    : 1 == randomInt(0, 4) ? STR = randomInt(-1, 1 + ID)
    : 1 == randomInt(0, 3) ? AGI = ...
    : 1 == randomInt(0, 2) ? WIS = ...
    : 1 == randomInt(0, 2) ? LUK = ...
    : 1 == randomInt(1, 2) && UQ2txt != "0" ? UQ2val = randomInt(-1, 1)
    : UQ1txt != "0" && UQ1val = randomInt(-1, 1)

``randomInt`` takes both ends. ``ID`` is the obol's rarity from 0. A later roll
on the same stat replaces the earlier, and the bonus map is emptied first, so
a reroll keeps nothing of the last one. The record holds the steps in order,
each with its odds (``1 == randomInt(low, high)``), the obol types it skips,
the misc text it needs, and its range.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

DEF = r'a\.engine\.getGameAttribute\("ItemDefinitionsGET"\)\.h\[e\._DummyText\]\.h'
OBOL = r'a\.engine\.getGameAttribute\("ObolEquippedMap"\)\[2\]\[0\]'
#: The chain, from its first test to the first misc text it writes.
CHAIN = re.compile(r'\w=0;(\d+)>\w;\)if\(\w\+\+,.{0,200}?(1==c\.randomInt\(0,\d+\)&&"CIRCLE_OBOL".*?\.h\.UQ1val=n\))', re.S)
STEP = re.compile(
    r'1==c\.randomInt\((\d+),(\d+)\)((?:&&"(\w+)"!=' + DEF + r'\.Type)*)(?:&&"0"!=' + DEF + r'\.(UQ\dtxt))?'
    r'\)?(?:\{var n=' + OBOL + r';|\?\()[^;]*?c\.randomInt\((-?\d+),((?:[^()]|\((?:[^()]|\([^()]*\))*\))*?)\)(?:\|0)?,\w\.h\.(\w+)=\w'
)
LAST = re.compile(r':"0"!=' + DEF + r'\.(UQ\dtxt)&&\(.*?c\.randomInt\((-?\d+),(-?\d+)\),\w\.h\.(\w+)=\w\)$', re.S)
TYPES = re.compile(r'"(\w+)"!=' + DEF + r'\.Type')


def read_obol_reroll(root: Node, source: bytes) -> Record:
    """``{"rolls", "steps": [{stat, odds, skips, needs, low, high}]}``, ``high`` the code's text.

    Raises:
        FactNotFound: If the chain is not found once, or a step cannot be read.
    """
    text = source.decode("utf-8", "replace")
    found = CHAIN.findall(text)
    if len(found) != 1:
        raise FactNotFound(f"the obol reroll chain is written {len(found)} times, not once")
    rolls, chain = found[0]
    steps = []
    for m in STEP.finditer(chain):
        low_odds, high_odds, skipped, _, needs, low, high, stat = m.groups()
        steps.append({
            "stat": stat, "odds": [int(low_odds), int(high_odds)], "skips": TYPES.findall(skipped or ""),
            "needs": needs or "", "low": int(low), "high": re.sub(r"c\.asNumber\(" + DEF + r"\.ID\)", "ID", high),
        })
    last = LAST.search(chain)
    if last is None or len(steps) < 5:
        raise FactNotFound(f"the obol reroll chain reads {len(steps)} steps and {'no' if last is None else 'a'} last misc step")
    needs, low, high, stat = last.groups()
    steps.append({"stat": stat, "odds": None, "skips": [], "needs": needs, "low": int(low), "high": high})
    return {"rolls": int(rolls), "steps": steps}


class Step(Model):
    """One of ``ObolRerollRecord.steps``."""

    stat: str
    odds: list[int] | None
    skips: list[str]
    needs: str
    low: int
    high: str


class ObolRerollRecord(Model):
    """The ``obol_reroll`` record."""

    rolls: int
    steps: list[Step]


OBOL_REROLL = Fact(
    name="obol_reroll",
    at=WHOLE_FILE,
    about="the stats an obol reroll can change, the odds of each and their range",
    read=read_obol_reroll,
    gives=ObolRerollRecord,
)
