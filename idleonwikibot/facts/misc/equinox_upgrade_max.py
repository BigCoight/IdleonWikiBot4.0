"""What raises each Equinox upgrade's most levels past its own: dream clouds, a summoning win bonus, a super bit.

``Dreamstuff("UpgMaxLV", t)`` is upgrade ``t``'s most levels, a chain on ``t``
whose every arm adds to the upgrade's own (``DreamUpg[t][2]``)::

    if ("UpgMaxLV" == e) return 3 == t ? round(DreamUpg[t][2] + (3 * Dreamstuff("CloudBonus", 6) + ...)) :
        4 == t ? round(DreamUpg[t][2] + (Summoning("WinBonus", 24, 0)
                 + 10 * GamingStatType("SuperBitType", 35, 0) + 5 * Dreamstuff("CloudBonus", 12) + ...)) :
        ... : round(DreamUpg[t][2])

- ``k * Dreamstuff("CloudBonus", c)``: completing dream cloud ``c + 1`` adds
  ``k`` levels (cloud ``c`` is the ``c``-th from 0; the screen numbers them
  from 1);
- ``Summoning("WinBonus", n, 0)``: the summoning win bonus ``n`` adds its
  value, which grows with the player's wins;
- ``k * GamingStatType("SuperBitType", b, 0)``: owning super bit ``b`` adds
  ``k`` levels.

An upgrade the chain names in no arm takes its own most levels alone.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    literal,
    strings_equal_to,
    text_of,
    unwrapped,
)
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

#: The branch of ``Dreamstuff`` that gives an upgrade's most levels.
BRANCH = "UpgMaxLV"

#: The three kinds of addition, by the call and its first argument.
CLOUD = ("_customBlock_Dreamstuff", "CloudBonus")
WIN = ("_customBlock_Summoning", "WinBonus")
BIT = ("_customBlock_GamingStatType", "SuperBitType")


def read_equinox_upgrade_max(root: Node, source: bytes) -> Record:
    """Each named upgrade's additions, by its number as text.

    Raises:
        FactNotFound: If the branch is not found once, an arm tests no number,
            or an addition is not one of the three kinds.
    """
    branches = [one for one in strings_equal_to(root, BRANCH) if _is_branch_test(one, source)]
    if len(branches) != 1:
        raise FactNotFound(f"`if (\"{BRANCH}\" == e) return ...` is in {len(branches)} places, not one")
    statement = branches[0]
    while statement.type != "if_statement":
        if statement.parent is None:
            raise FactNotFound(f"the {BRANCH} test is in no if statement")
        statement = statement.parent
    returned = _field(statement, "consequence")
    if returned.type != "return_statement" or not returned.named_children:
        raise FactNotFound(f"the {BRANCH} branch returns nothing")
    upgrades: dict[str, dict[str, object]] = {}
    arm = unwrapped(returned.named_children[0])
    while arm.type == "ternary_expression":
        upgrade = _tested(_field(arm, "condition"), source)
        upgrades[str(upgrade)] = _additions(_field(arm, "consequence"), source)
        arm = unwrapped(_field(arm, "alternative"))
    if not upgrades:
        raise FactNotFound(f"the {BRANCH} branch names no upgrade")
    return {"upgrades": upgrades}


def _is_branch_test(string: Node, source: bytes) -> bool:
    test = string.parent
    return (test is not None and test.type == "binary_expression"
            and text_of(_field(test, "operator"), source) in ("==", "===")
            and test.parent is not None and test.parent.type == "parenthesized_expression"
            and test.parent.parent is not None and test.parent.parent.type == "if_statement")


def _tested(condition: Node, source: bytes) -> int:
    condition = unwrapped(condition)
    if condition.type == "binary_expression" and text_of(_field(condition, "operator"), source) in ("==", "==="):
        for side in (_field(condition, "left"), _field(condition, "right")):
            if side.type == "number":
                return int(literal(side, source))
    raise FactNotFound(f"an arm tests no upgrade number: `{text_of(condition, source)[:80]}`")


def _additions(expression: Node, source: bytes) -> dict[str, object]:
    """An arm's additions: clouds as ``[cloud number, levels]``, the win bonus, the super bit."""
    clouds: list[list[int]] = []
    win: int | None = None
    bit: list[int] | None = None
    for call in _calls(expression):
        callee = text_of(_field(call, "function"), source).split(".")[-1]
        # The upgrade's own levels are read through the engine's accessors and rounded.
        if not callee.startswith("_customBlock_"):
            continue
        arguments = list(_field(call, "arguments").named_children)
        kind = (callee, literal(arguments[0], source) if arguments else None)
        times = _times(call, source)
        if kind == CLOUD:
            clouds.append([int(literal(arguments[1], source)) + 1, times])
        elif kind == WIN:
            win = int(literal(arguments[1], source))
        elif kind == BIT:
            bit = [int(literal(arguments[1], source)), times]
        else:
            raise FactNotFound(f"an addition is none of the three kinds: `{text_of(call, source)[:80]}`")
    return {"clouds": clouds, "win_bonus": win, "super_bit": bit}


def _calls(node: Node) -> list[Node]:
    found, stack = [], [node]
    while stack:
        one = stack.pop()
        if one.type == "call_expression":
            found.append(one)
        stack.extend(reversed(one.named_children))
    return found


def _times(call: Node, source: bytes) -> int:
    """The number a call is multiplied by, 1 where it stands alone."""
    parent = call.parent
    if parent is not None and parent.type == "binary_expression" and text_of(_field(parent, "operator"), source) == "*":
        other = _field(parent, "left") if _field(parent, "right") == call else _field(parent, "right")
        if other.type == "number":
            return int(literal(other, source))
    return 1


def _field(node: Node, name: str) -> Node:
    found = node.child_by_field_name(name)
    if found is None:
        raise FactNotFound(f"`{node.type}` has no {name}")
    return found


class EquinoxUpgradeMaxRecord(Model):
    """The ``equinox_upgrade_max`` record: each named upgrade's additions, keyed by its number as text."""

    upgrades: dict[str, dict[str, object]]


#: What raises each Equinox upgrade's most levels.
EQUINOX_UPGRADE_MAX = Fact(
    name="equinox_upgrade_max",
    at=WHOLE_FILE,
    about="what raises each Equinox upgrade's most levels: dream clouds, a summoning win bonus, a super bit",
    read=read_equinox_upgrade_max,
    gives=EquinoxUpgradeMaxRecord,
)
