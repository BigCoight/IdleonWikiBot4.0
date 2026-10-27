"""How a Sneak Mastery rank rescales the sneaking floors' figures.

When the account's Sneak Mastery rank (an ``OptionsListAccount`` slot) is not
zero, ``_customBlock_changemonsterDEF`` rebuilds ``NinjaInfo`` and rescales four
of its per-floor lists in place, one loop each::

    for(e=0,t=CL.NinjaInfo[3].length;e<t;){var i=e++;
        CL.NinjaInfo[3][i]=.01*c.asNumber(CL.NinjaInfo[3][i])
            *Math.pow(c.asNumber(CL.NinjaInfo[3][10]),c.asNumber(G("OptionsListAccount")[231]))}
    for(CL.NinjaInfo[3][0]=1,e=0,...

so floor *i*'s value becomes ``factor * value * list[base] ** rank``, and after a
list's loop its first floor is set to a literal. **The loop writes the list it
reads**: entry ``base`` is rescaled at its own turn, and every later floor is
raised to the rescaled one.
"""

from __future__ import annotations

from pydantic import Field
from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    account_slot,
    literal,
    matches,
    text_of,
    unwrapped,
)
from idleonwikibot.core.extract.facts import Block, Fact, FactNotFound, Record
from idleonwikibot.models._core.base import Model

#: The list the loops rescale.
LISTS = "NinjaInfo"


def read_mastery_scaling(root: Node, source: bytes) -> Record:
    """Each rescaled list's factor and base entry, and the first-floor literals.

    Raises:
        FactNotFound: If no loop rescales a list by an account slot, the loops
            read more than one slot, or a list is rescaled twice.
    """
    assignments = matches(
        root,
        "((assignment_expression left: (subscript_expression object: (subscript_expression"
        " object: (member_expression property: (property_identifier) @lists) index: (number) @list)"
        " index: (_) @entry) right: (_) @value) @set"
        f' (#eq? @lists "{LISTS}"))',
    )
    scaled: dict[int, dict[str, object]] = {}
    fixed: list[dict[str, object]] = []
    slots: set[int] = set()
    for one in assignments:
        index = literal(one["list"], source)
        if not isinstance(index, int):
            continue
        if unwrapped(one["entry"]).type == "number":
            if unwrapped(one["value"]).type == "number":
                fixed.append(
                    {
                        "list": index,
                        "entry": literal(one["entry"], source),
                        "value": literal(one["value"], source),
                    }
                )
            continue
        rule = _rule(one["value"], index, source)
        if rule is None:
            continue
        factor, base, slot = rule
        if index in scaled:
            raise FactNotFound(f"NinjaInfo[{index}] is rescaled twice")
        slots.add(slot)
        scaled[index] = {"list": index, "factor": factor, "base": base}
    if not scaled:
        raise FactNotFound("no loop rescales a NinjaInfo list by an account slot")
    if len(slots) != 1:
        raise FactNotFound(f"the rescaling reads account slots {sorted(slots)}")
    return {
        "rank_slot": slots.pop(),
        "lists": [scaled[index] for index in sorted(scaled)],
        "first_floor": [one for one in fixed if one["list"] in scaled],
    }


def _rule(value: Node, index: int, source: bytes) -> tuple[float, int, int] | None:
    """``(factor, base, slot)`` of ``factor * value * Math.pow(list[base], account[slot])``."""
    powers = matches(
        value,
        "((call_expression function: (member_expression object: (identifier) @math"
        " property: (property_identifier) @pow) arguments: (arguments) @args) @call"
        ' (#eq? @math "Math") (#eq? @pow "pow"))',
    )
    if len(powers) != 1:
        return None
    base_arg, exponent_arg = (powers[0]["args"].named_children + [None, None])[:2]
    if base_arg is None or exponent_arg is None:
        return None
    bases = matches(
        base_arg,
        "((subscript_expression object: (subscript_expression object: (member_expression"
        " property: (property_identifier) @lists) index: (number) @list) index: (number) @base)"
        f' (#eq? @lists "{LISTS}"))',
    )
    if len(bases) != 1 or literal(bases[0]["list"], source) != index:
        return None
    exponent = unwrapped(exponent_arg)
    arguments = (
        exponent.child_by_field_name("arguments")
        if exponent.type == "call_expression"
        else None
    )
    inner = arguments.named_children if arguments is not None else []
    slot = account_slot(inner[0], source) if len(inner) == 1 else None
    factors = [
        one["n"]
        for one in matches(value, "((number) @n)")
        if not _inside(one["n"], powers[0]["call"])
    ]
    factors = [
        one
        for one in factors
        if one.parent is not None and text_of(one.parent, source).count("*")
    ]
    if slot is None or len(factors) != 1:
        return None
    base = literal(bases[0]["base"], source)
    factor = literal(factors[0], source)
    if not isinstance(base, int) or isinstance(factor, str):
        return None
    return float(factor), base, slot


def _inside(node: Node, outer: Node) -> bool:
    return outer.start_byte <= node.start_byte and node.end_byte <= outer.end_byte


class List(Model):
    """One of ``SneakingMasteryScalingRecord.lists``."""

    list_: int = Field(alias='list')
    factor: float
    base: int


class FirstFloor(Model):
    """One of ``SneakingMasteryScalingRecord.first_floor``."""

    list_: int = Field(alias='list')
    entry: int
    value: int | float


class SneakingMasteryScalingRecord(Model):
    """The ``sneaking_mastery_scaling`` record."""

    rank_slot: int
    lists: list[List]
    first_floor: list[FirstFloor]


SNEAKING_MASTERY_SCALING = Fact(
    name="sneaking_mastery_scaling",
    at=Block("changemonsterDEF"),
    about="how a Sneak Mastery rank rescales the sneaking floors' door, detection, coin and EXP figures",
    read=read_mastery_scaling,
    gives=SneakingMasteryScalingRecord,
)
