"""The friend screen's bonuses: which there are, which are offered, and what each is worth.

A friend sends one bonus with their account level; the receiver gets
``FriendBonusQTY(bonus, level)`` times ``FriendBonusXtraMulti``::

    "FriendBonusQTY":  0 == t ? 100 * min(1.5, .25 + min(3e4, max(0, L)) / (min(3e4, max(0, L)) + 12e3) * 1.5)
                     : 1 == t ? 30 * ... : 0
    "FriendBonusXtraMulti": 1 + (100 * Companions(30) + 25 * CompLV2(44)) / 100

so a bonus is ``base * min(cap, floor + scale * Lc / (Lc + half))`` with
``Lc = min(level_cap, max(0, L))`` (builds before 1.19 write no ``* scale``:
``scale`` is 1). The screen's texts are one string pushed into its
``_GeneralINFO`` (``"{%_Total_Damage,{%_Class_EXP_gain,…,{%_filler"``), and the
next push is the offered bonuses: a list in the code (``"0,1,2,3,4,5"``), or the
server variable it is read from (``getServerVarLoadString("A_friendBons")``).
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

NUMBER = r"(\d+(?:\.\d+)?(?:e\d+)?|\.\d+)"

#: One arm of ``FriendBonusQTY``: the bonus, its base and the curve.
ARM = re.compile(
    r"(\d+)==\w\?" + NUMBER + r"\*Math\.min\(" + NUMBER + "," + NUMBER + r"\+Math\.min\(" + NUMBER
    + r",Math\.max\(0,\w\)\)/\(Math\.min\(" + NUMBER + r",Math\.max\(0,\w\)\)\+" + NUMBER + r"\)(?:\*" + NUMBER
    + r")?\)"
)
#: The screen's texts, then the offered bonuses.
SCREEN = re.compile(r'push\("(\{%_Total_Damage[^"]*)"\),this\._GeneralINFO\.push\(("[\d,]*"|\w+\.getServerVarLoadString'
                    r'\("(\w+)"\))\)')
#: A companion's share of the multiplier: ``percent * Companions(n)`` or ``CompLV2(n)``.
SHARE = re.compile(r"(\d+)\*m\._customBlock_(Companions|CompLV2)\((\d+)\)")


class FriendBonus(Model):
    """One bonus: its place, the screen's text (``{`` the value) and its base."""

    index: int
    text: str
    base: float


class FriendCurve(Model):
    """``min(cap, floor + scale * Lc / (Lc + half))``, ``Lc = min(level_cap, max(0, L))``."""

    cap: float
    floor: float
    scale: float
    level_cap: float
    half: float


class FriendShare(Model):
    """``percent``% more of every bonus with companion ``companion`` (its upgraded form where ``plus``)."""

    companion: int
    percent: float
    plus: bool


class FriendBonusesRecord(Model):
    """The ``friend_bonuses`` record."""

    bonuses: list[FriendBonus]
    curve: FriendCurve
    #: The bonuses offered, where the code lists them; None where the server does.
    offered: list[int] | None
    #: The server variable that lists them, where it does.
    offered_by: str | None
    shares: list[FriendShare]


def _branch(text: str, key: str) -> str:
    start = text.find(f'if("{key}"==e)return ')
    if start < 0:
        raise FactNotFound(f"{key}: not in the code")
    end = text.find(";if(", start)
    return text[start + len(f'if("{key}"==e)return '):end]


def read_friend_bonuses(root: Node, source: bytes) -> Record:
    """The bonuses, the curve, what is offered and the companions' shares.

    Raises:
        FactNotFound: If an arm, the screen's texts or the multiplier is not
            the shape above, or the arms disagree on the curve.
    """
    text = text_of(root, source)
    arms = ARM.findall(_branch(text, "FriendBonusQTY"))
    screen = SCREEN.search(text)
    if not arms or screen is None:
        raise FactNotFound("the bonus arms or the screen's texts are not the shape they were")
    curves = {(float(cap), float(floor), float(scale or 1), float(level), float(half))
              for _i, _b, cap, floor, level, level2, half, scale in arms if level == level2}
    if len(curves) != 1 or len({one[0] for one in arms}) != len(arms):
        raise FactNotFound(f"the arms do not share one curve: {curves}")
    cap, floor, scale, level_cap, half = curves.pop()
    texts = screen.group(1).split(",")
    bonuses = [{"index": int(index), "text": texts[int(index)].replace("_", " "), "base": float(base)}
               for index, base, *_rest in arms if int(index) < len(texts)]
    offered = screen.group(2)
    multi = _branch(text, "FriendBonusXtraMulti")
    shares = [{"companion": int(number), "percent": float(percent), "plus": block == "CompLV2"}
              for percent, block, number in SHARE.findall(multi)]
    if not shares:
        raise FactNotFound(f"FriendBonusXtraMulti: another shape: {multi[:80]}")
    return {
        "bonuses": bonuses,
        "curve": {"cap": cap, "floor": floor, "scale": scale, "level_cap": level_cap, "half": half},
        "offered": [int(one) for one in offered.strip('"').split(",")] if offered.startswith('"') else None,
        "offered_by": screen.group(3),
        "shares": shares,
    }


FRIEND_BONUSES = Fact(
    name="friend_bonuses",
    at=WHOLE_FILE,
    about="the friend bonuses: their texts and bases, the level curve, which are offered and the companions' shares",
    read=read_friend_bonuses,
    gives=FriendBonusesRecord,
)
