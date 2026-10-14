"""How the talent screen works out a talent's "total bonus", from its ``N == this._GenINFO[1]`` branches.

A talent whose bonus is multiplied by something the player has (ore in storage, max HP, lab levels)
is shown with a total on its screen. The branch sets the quantity and writes the total::

    86 == this._GenINFO[1] ? (this._DummyNumber = PlayerHPmax(),
        this._DummyText2 = "" + NotateNumber(GetTalentNumber(1, 86) * getLOG(this._DummyNumber), "Small"))
    530 == this._GenINFO[1] ? (this._DummyNumber = Lv0[12],
        this._DummyText2 = "" + NotateNumber(GetTalentNumber(1, 530) * Math.floor(this._DummyNumber / 10), "Small"))

Each total is read as its scaling: ``log10`` (``getLOG``, a base-10 logarithm with no steps),
``steps`` of ``per`` (``Math.floor(quantity / per)``), ``linear`` per ``per`` (``quantity / per``) or
``power`` (the bonus raised to the quantity). A logarithm with a term added to it (an Atom
Collider bonus) is still ``log10``. A total of any other shape is left out.
"""

from __future__ import annotations

import re
from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import matches, text_of, unwrapped
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

BRANCHES = "(ternary_expression condition: (binary_expression) @test consequence: (_) @then) @branch"
#: The talent the branch is for: ``N == this._GenINFO[1]``.
TEST = re.compile(r"^(\d+)==this\._GenINFO\[1\]$")
#: The call the total is written through: ``NotateNumber(<total>, "...")``.
NOTATE = "_customBlock_NotateNumber("
#: The talent's own bonus 1, and the quantity, as the total names them.
BONUS = r"\w+\._customBlock_GetTalentNumber\(1,{talent}\)"
QUANTITY = r"this\._DummyNumber"
SHAPES = (
    ("log10", r"^{bonus}\*\w+\._customBlock_getLOG\({quantity}\)$"),
    ("log10", r"^{bonus}\*\(\w+\._customBlock_getLOG\({quantity}\)\+.+\)$"),
    ("steps", r"^{bonus}\*Math\.floor\({quantity}/([\d.e]+)\)$"),
    ("linear", r"^{bonus}\*\({quantity}/([\d.e]+)\)$"),
    ("linear", r"^{bonus}\*{quantity}$"),
    ("power", r"^Math\.pow\({bonus},{quantity}\)$"),
)


def _total(branch: Node, source: bytes) -> str | None:
    """The total a branch writes, without spaces, or None for a branch writing none."""
    for one in matches(branch, "(assignment_expression) @set"):
        said = re.sub(r"\s+", "", text_of(one["set"], source))
        if said.startswith("this._DummyText2=") and NOTATE in said:
            return _first_argument(said[said.index(NOTATE) + len(NOTATE):])
    return None


def _first_argument(text: str) -> str:
    """The first argument of a call whose arguments start ``text``."""
    depth = 0
    for at, char in enumerate(text):
        if char in "([":
            depth += 1
        elif char in ")]":
            if depth == 0:
                return text[:at]
            depth -= 1
        elif char == "," and depth == 0:
            return text[:at]
    return text


def _shape(total: str, talent: str) -> Record | None:
    for scale, pattern in SHAPES:
        found = re.match(pattern.format(bonus=BONUS.format(talent=talent), quantity=QUANTITY), total)
        if found is not None:
            per = float(found.group(1)) if found.groups() else None
            return {"scale": scale, **({"per": per} if per is not None and scale != "log10" else {})}
    return None


def read_talent_total_bonus(root: Node, source: bytes) -> Record:
    """Each talent the screen totals, by id: its scaling.

    Raises:
        FactNotFound: If no branch of the screen totals a talent.
    """
    found: dict[str, Any] = {}
    for one in matches(root, BRANCHES):
        test = TEST.match(re.sub(r"\s+", "", text_of(one["test"], source)))
        if test is None:
            continue
        total = _total(unwrapped(one["then"]), source)
        shape = _shape(total, test.group(1)) if total is not None else None
        if shape is not None:
            found.setdefault(test.group(1), shape)
    if not found:
        raise FactNotFound("no branch of the talent screen writes a total")
    return {"talents": found}


class TalentTotalBonusRecord(Model):
    """The ``talent_total_bonus`` record: each totalled talent's scaling, by id."""

    talents: dict[str, dict[str, Any]]


TALENT_TOTAL_BONUS = Fact(
    name="talent_total_bonus",
    at=WHOLE_FILE,
    about="how the talent screen totals a talent's bonus: log10, steps or linear in a quantity",
    read=read_talent_total_bonus,
    gives=TalentTotalBonusRecord,
)
