"""What the Royal Armory's descriptions are filled with, as the Armory screen computes it.

The screen draws each upgrade's text with ``{`` replaced by the upgrade's bonus
(its level times ``ArmoryUpg`` column 5), ``}`` by one plus that bonus in
hundredths, and ``$`` by a value computed per upgrade in a chain of branches
keyed by the upgrade's row::

    0==ROW && replace("$", RoyalG("ResNodes_LVUPbon"))
    1==ROW && replace("$", round(100 * (1 + RoyalG("OutpostPurifyBonus")/100)) / 100)
    ...
    68==ROW && (36==RoyalG[2][68] ? "None._You've_recruited_them_all!" :
                ["Commander","Knight","Priest"][DT2[level]] + "_for_World_" + DT3[level])

**A branch computes from constants held nowhere else**, in the ``RoyalG``
functions it calls (``UnitSpecEffect``, ``SupportEXP``, ``MarbleDrop`` ...).
This reads the rows the chain has a branch for and each constant a branch's
formula is built on; the formulas' shapes are the subject module's
(:mod:`core.wiki.subjects.royal_armory`), which states them.

The reader matches the minified text after naming the three expressions every
branch repeats (the row, the game-attribute call, ``c.asNumber``), and refuses
rather than guessing when a shape is not found exactly once.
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
from idleonwikibot.models.world7.armory_fills import ArmoryFills

#: The row a drawn shelf holds, as every branch of the chain spells it.
ROW = (
    'c.asNumber(a.engine.getGameAttribute("CustomLists").h.Research[43]'
    "[Math.round(s+c.asNumber(this._GenINFO[196]))])"
)

#: Where the chain starts and stops: the bonus it fills `{` with, and the line
#: wrapping that follows the last branch.
START = 'this._DN3=m._customBlock_RoyalG("ArmoryUpgBonus",' + ROW
STOP = "this._DL1.push(421)"

NUMBER = r"(\d*\.?\d+(?:e\d+)?)"
RG = r'm\._customBlock_RoyalG\('


def _plain(text: str) -> str:
    """The code with its repeated wrappers named: `ROW`, `GA(`, and no `c.asNumber`."""
    return (
        text.replace(ROW, "ROW")
        .replace("a.engine.getGameAttribute(", "GA(")
        .replace("c.asNumber", "")
    )


def _one(pattern: str, text: str, what: str) -> tuple[str, ...]:
    found = set(re.findall(pattern, text))
    if len(found) != 1:
        raise FactNotFound(f"{what}: {len(found)} matches of the known shape")
    one = found.pop()
    return one if isinstance(one, tuple) else (one,)


def _number(pattern: str, text: str, what: str) -> float:
    return float(_one(pattern, text, what)[0])


def _strings(listed: str) -> list[str]:
    return re.findall(r'"([^"]*)"', listed)


def _chain(code: str) -> str:
    start = code.find(START)
    if start < 0 or code.find(START, start + 1) >= 0:
        raise FactNotFound("the Armory screen's fill chain is not found exactly once")
    stop = code.find(STOP, start)
    if stop < 0:
        raise FactNotFound("the Armory screen's fill chain has no end")
    return _plain(code[start:stop])


def _rows(chain: str) -> Record:
    """The rows with a `$` branch: single rows and inclusive ranges."""
    single = sorted({int(one) for one in re.findall(r"(\d+)==ROW", chain)})
    ranges = sorted(
        (int(low), int(high))
        for low, high in set(re.findall(r"(\d+)<=ROW&&(\d+)>=ROW", chain))
    )
    return {"rows": single, "ranges": [list(one) for one in ranges]}


def _units(chain: str) -> Record:
    """Kingdom Sovereignty's next unit: its kind and world at each level."""
    kinds = _one(r'REPL\("\$",(\[[^\]]*\])\[0\|\(this\._DT2', chain.replace(
        "y.replace(this._DT1,", "REPL("), "the unit kinds")[0]
    return {
        "kinds": _strings(kinds),
        "kind_by_level": [int(one) for one in _one(r'this\._DT2="([\d,]+)"', chain, "DT2")[0].split(",")],
        "world_by_level": [int(one) for one in _one(r'this\._DT3="([\d,]+)"', chain, "DT3")[0].split(",")],
        "all_recruited": int(_one(r'(\d+)==GA\("RoyalG"\)\[2\]\[68\]', chain, "the last level")[0]),
    }


def _outposting(chain: str, code: str) -> Record:
    """Compounding Outposting's four choices and the curve each follows."""
    names = _one(r'(\["x_[A-Za-z_]+"(?:,"x_[A-Za-z_]+")*\])\[0\|\(GA\("RoyalG"\)\[3\]\[2\]\)\]',
                 chain, "the outposting choices")[0]
    body = _plain(code[code.find('if("OutpostROGbon"==e)'):][:1200])
    curve = r'1\+Math\.max\(1,' + RG + r'"TotalStatz",4,0\)-(\d+)\)/\((\d+)\+Math\.max\(1,' + RG
    curve += r'"TotalStatz",4,0\)-\d+\)\)'
    found = re.findall(r"(\d)==t\?" + curve + r"(?:\*(\d+(?:\.\d+)?))?", body)
    if len(found) != len(_strings(names)):
        raise FactNotFound(f"OutpostROGbon: {len(found)} curves for {len(_strings(names))} choices")
    by_choice = sorted(found)
    offsets = {int(one[1]) for one in by_choice}
    halves = {int(one[2]) for one in by_choice}
    if len(offsets) != 1 or len(halves) != 1:
        raise FactNotFound("OutpostROGbon's curves do not share one offset and half")
    return {
        "names": [one.removeprefix("x_").replace("_", " ") for one in _strings(names)],
        "most": [float(one[3] or 1) for one in by_choice],
        "outposts_offset": offsets.pop(),
        "half": halves.pop(),
    }


def _scaled(name: str, lead: str, plain: str) -> Record:
    """``base * (1 + bonus/100)``: the base, and the upgrade row whose bonus scales it."""
    base, row = _one(lead + NUMBER + r"\*\(1\+" + RG + r'"ArmoryUpgBonus",(\d+),0\)/100\)', plain, name)
    return {f"{name}_base": float(base), f"{name}_row": int(row)}


def _parchment(plain: str) -> Record:
    """The Parchment chance once its upgrade is bought, and the row that raises it."""
    unlock, base, row = _one(r'"ParchmentDrop"==e\)return 1<=' + RG + r'"ArmoryUpgBonus",(\d+),0\)\?'
                             + NUMBER + r"\*\(1\+\(" + RG + r'"ArmoryUpgBonus",(\d+),0\)', plain,
                             "parchments")
    return {"parchment_row": int(unlock), "parchment_chance": float(base), "surplus_row": int(row)}


def _peacetime(chain: str) -> Record:
    """Peacetime Militia's EXP/hr: one rank's rate, divided."""
    rate, divisor = _one(r'"BarExpRate_Base",(\d+),0\)/(\d+)', chain, "Peacetime Militia")
    return {"peacetime_rate": int(rate), "peacetime_divisor": float(divisor)}


def _unit_rows(plain: str) -> dict[str, int]:
    """`UnitSpecEffect(n)`'s row, for each `n` that is one upgrade's bonus alone."""
    body = plain[plain.find('if("UnitSpecEffect"==e)'):][:900]
    found = re.findall(r"(\d)==t\?" + RG + r'"ArmoryUpgBonus",(\d+),0\)[:;]', body)
    if not found:
        raise FactNotFound("UnitSpecEffect: no unit is one upgrade's bonus")
    return {unit: int(row) for unit, row in found}


def read_armory_fills(root: Node, source: bytes) -> Record:
    """The `$` rows, and each constant their formulas stand on.

    Raises:
        FactNotFound: If the chain or a constant is not found once in the
            shape above.
    """
    code = text_of(root, source)
    chain = _chain(code)
    plain = _plain(code)
    rank = _one(r'"(_@_You_now_get_\+1_additional_PTS_every_)"\+Math\.round\((\d+)-' + RG
                + r'"ArmoryUpgBonus",71,0\)\)\+"(_Ranks)"', chain, "Trading Rank's line")
    unit_bar = _one(r'"BarExpRate_Base",\("(\d+)"\.split\(""\)\[Math\.round\(ROW-(\d+)\)\]\)', chain,
                    "the rank-EXP rows' map")
    bar_units = _one(r'1\+' + RG + r'"UnitSpecEffect",\((\[[^\]]*\])\[0\|t\]\),0\)/100\)', plain,
                     "BarExpRate_Base's units")[0]
    return {
        **_rows(chain),
        "units": _units(chain),
        "outposting": _outposting(chain, code),
        "rank_line": {"text": rank[0] + "X" + rank[2], "step_from": int(rank[1])},
        "rank_exp_rows": {"first": int(unit_bar[1]), "rate": [int(one) for one in unit_bar[0]]},
        "rate_units": [int(one) for one in _strings(bar_units)],
        "unit_rows": _unit_rows(plain),
        **_peacetime(chain),
        "worker_base": _number(r"0==t\?(\d+)\+" + RG + r'"ArmoryUpgBonus",19,0\)', plain, "workers"),
        "guard_base": _number(r"2==t\?(\d+)\+" + RG + r'"ArmoryUpgBonus",21,0\)', plain, "guards"),
        **_scaled("militia", r"4==t\?", plain),
        **_scaled("support", r'"SupportCollection"==e\)return ', plain),
        **_scaled("savage", r'"SavageCollection"==e\)return ', plain),
        "purify_base": _number(r'"OutpostPurifyBonus"==e\)return ' + NUMBER + r"\+" + RG
                               + r'"ArmoryUpgBonus",1,0\)', plain, "purification"),
        "grade_bonus": _number(r'"ResNodes_LVUPbon"==e\)return ' + NUMBER + ";", plain, "grades"),
        **_parchment(plain),
        "recycle_cap": _number(r'"ParchmentRecycle"==e\)return Math\.min\(' + NUMBER, plain, "recycling"),
        "marble_base": _number(r'"MarbleDrop"==e\)return 1/\(' + NUMBER + r"\+", plain, "marbles"),
    }


ARMORY_FILLS = Fact(
    name="armory_fills",
    at=WHOLE_FILE,
    about="what the Royal Armory's upgrade texts are filled with",
    read=read_armory_fills,
    gives=ArmoryFills,
    publish=OneRow("armory", category="Worlds/7"),
)
