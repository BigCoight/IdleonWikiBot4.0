"""The size of each bonus Orion's and Poppy's bonus upgrades grant.

The ``OwlBonuses`` branch of ``_customBlock_Summoning2`` and the ``RooBonuses``
branch of ``_customBlock_Summoning`` compute them, one assignment per bonus::

    DNSM.h.OwlBonus[1] = 10*(1+LegendPTS_bonus(26)/100)*(1+Companions(51))*(1+OwlBonusAll/100)
                         *Math.max(0,Math.ceil((OptionsListAccount[255]-1)/6))

so bonus ``k`` is its base (the product's leading literal; 1 where the product
starts with the multipliers) for every ``cycle`` levels of the upgrade in the
account slot, counted from level ``k + 1``: the levels grant the bonuses in turn.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    account_slot,
    literal,
    matches,
    text_of,
    unwrapped,
)
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

#: The list each branch fills, and the record it is filed under.
LISTS = {"OwlBonus": "orion", "RooBonus": "poppy"}


def read_bonuses(root: Node, source: bytes) -> Record:
    """``{"orion": {"slot", "cycle", "bases"}, "poppy": {...}}``.

    Raises:
        FactNotFound: If a list has no assignments, its indexes are not 0 to
            n - 1, or an assignment has no ``Math.ceil((slot - k) / cycle)``,
            or the slots or cycles of one list differ.
    """
    out: dict[str, dict[str, object]] = {}
    for name, owner in LISTS.items():
        assigned = matches(
            root,
            "((assignment_expression left: (subscript_expression object: (member_expression"
            " property: (property_identifier) @list) index: (number) @at) right: (_) @value)"
            f' (#eq? @list "{name}"))',
        )
        bases: dict[int, float] = {}
        slots, cycles = set(), set()
        for one in assigned:
            at = literal(one["at"], source)
            if not isinstance(at, int):
                continue
            bases[at] = _base(one["value"], source)
            slot, cycle = _cycle(one["value"], source, at)
            slots.add(slot)
            cycles.add(cycle)
        if not bases or sorted(bases) != list(range(len(bases))):
            raise FactNotFound(f"{name} is assigned at {sorted(bases)}")
        if len(slots) != 1 or len(cycles) != 1:
            raise FactNotFound(f"{name}: slots {sorted(slots)}, cycles {sorted(cycles)}")
        out[owner] = {"slot": slots.pop(), "cycle": cycles.pop(), "bases": [bases[k] for k in sorted(bases)]}
    return out


def _base(value: Node, source: bytes) -> float:
    """The leading literal of a ``*`` chain, or 1 where it starts with anything else."""
    node = unwrapped(value)
    while (pair := _operands(node, "*", source)) is not None:
        node = pair[0]
    if node.type == "number":
        return float(literal(node, source))
    return 1.0


def _cycle(value: Node, source: bytes, at: int) -> tuple[int, float]:
    """``(slot, cycle)`` from the ``Math.ceil((slot - k) / cycle)`` in ``value``; ``- k`` is absent for 0."""
    for call in matches(
        value,
        "((call_expression function: (member_expression object: (identifier) @math"
        ' property: (property_identifier) @f) arguments: (arguments (_) @inner)) (#eq? @f "ceil"))',
    ):
        divided = _operands(call["inner"], "/", source)
        if divided is None or divided[1].type != "number":
            continue
        top = divided[0]
        offset: object = 0
        less = _operands(top, "-", source)
        if less is not None:
            top, taken = less
            offset = literal(taken, source) if taken.type == "number" else None
        slot = _slot(top, source)
        if slot is None or offset != at:
            continue
        return slot, float(literal(divided[1], source))
    raise FactNotFound(f"bonus {at} has no Math.ceil((slot - {at}) / cycle)")


def _slot(node: Node, source: bytes) -> int | None:
    """The account slot ``node`` reads, through a ``c.asNumber(...)`` wrapper."""
    node = unwrapped(node)
    if node.type == "call_expression":
        arguments = node.child_by_field_name("arguments")
        if arguments is not None and len(arguments.named_children) == 1:
            node = arguments.named_children[0]
    return account_slot(node, source)


def _operands(node: Node, operator: str, source: bytes) -> tuple[Node, Node] | None:
    """``(left, right)`` of ``node`` where it is a binary ``operator``, both unwrapped."""
    node = unwrapped(node)
    if node.type != "binary_expression":
        return None
    said, left, right = (node.child_by_field_name(field) for field in ("operator", "left", "right"))
    if said is None or left is None or right is None or text_of(said, source) != operator:
        return None
    return unwrapped(left), unwrapped(right)


class OrionPoppyBonusesOrion(Model):
    """``OrionPoppyBonusesRecord.orion``."""

    slot: int
    cycle: float
    bases: list[float]


class OrionPoppyBonusesPoppy(Model):
    """``OrionPoppyBonusesRecord.poppy``."""

    slot: int
    cycle: float
    bases: list[float]


class OrionPoppyBonusesRecord(Model):
    """The ``orion_poppy_bonuses`` record."""

    orion: OrionPoppyBonusesOrion
    poppy: OrionPoppyBonusesPoppy


ORION_POPPY_BONUSES = Fact(
    name="orion_poppy_bonuses",
    at=WHOLE_FILE,
    about="the size of each bonus Orion's and Poppy's bonus upgrades grant, and how the levels cycle",
    read=read_bonuses,
    gives=OrionPoppyBonusesRecord,
)
