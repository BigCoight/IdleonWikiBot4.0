"""What a random event's boss drops besides its unique items, per kill.

The boss-kill branch of ``_customBlock_RandomEvent`` builds a list of drops,
each pushed on its own roll, and drops them all::

    .12 > random.randomFloat() && (1 == random.randomInt(1, 2) ? RandomEventqDL.push("Pearl4")
                                                             : RandomEventqDL.push("Pearl5"), RandomEventqDL2.push(1)),
    .3 > random.randomFloat() && (RandomEventqDL.push("ExpBalloon" + random.randomInt(1, 2)), RandomEventqDL2.push(1)),
    .2 > random.randomFloat() && (RandomEventqDL.push("EquipmentStatues"
                                  + random.randomInt(1, min(18, round(6 * ceil(CurrentMap / 50))))), ...),
    1 == floor(CurrentMap / 50) && .5 > random.randomFloat() && (RandomEventqDL.push("DesertA1b"), ...),
    ...

The branch is the initializer of the loop that drops the list, the one loop
that empties ``RandomEventqDL`` and pushes to it. Each push is read with the conditions it sits under: a ``N > randomFloat()``
roll multiplies its chance by ``N`` (the other branch of a ternary by
``1 - N``), ``1 == randomInt(1, 2)`` by a half, and ``W == floor(CurrentMap / 50)``
sets the world it starts in (``W + 1``). A pushed name ending in
``+ randomInt(1, n)`` is each of ``n`` items at ``1 / n``; one ending in a
``randomInt`` bound by the map (the statues) is a family, each world adding
``per_world`` more up to ``high``, and carries no chance. Its quantity is the
matching ``RandomEventqDL2`` push, where it is a number.
"""

from __future__ import annotations

import re
from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import matched_quietly, text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models._core.base import Model

#: The list the branch pushes its drops to, and the quantities' list.
DROPS = "RandomEventqDL"
QUANTITIES = "RandomEventqDL2"
ROLL = re.compile(r"^([\d.]+)>c\.randomFloat\(\)$")
HALF = re.compile(r"^1==c\.randomInt\(1,2\)$")
WORLD = re.compile(r'^(\d+)==Math\.floor\(a\.engine\.getGameAttribute\("CurrentMap"\)/50\)$')
SPREAD = re.compile(r'^"(\w+)"\+c\.randomInt\(1,(\d+)\)$')
FAMILY = re.compile(r'^"(\w+)"\+c\.randomInt\(1,0\|Math\.min\((\d+),Math\.round\((\d+)\*Math\.ceil\(.*CurrentMap.*\)\)\)$')
NAME = re.compile(r'^"(\w+)"$')


class RandomEventDrop(Model):
    """One item the branch can drop."""

    item: str
    #: One run's chance of at least one; None where it moves with the map.
    chance: float | None
    quantity: int | None
    #: The world it starts in; 1 where every world.
    world: int


class RandomEventFamily(Model):
    """Items named by a prefix and a number the map bounds."""

    family: str
    high: int
    per_world: int


class RandomEventLootRecord(Model):
    """The ``random_event_loot`` record."""

    drops: list[RandomEventDrop]
    families: list[RandomEventFamily]


def _flat(code: str) -> str:
    return re.sub(r"\s+", "", code)


def _pushes(root: Node, source: bytes, wanted: str) -> list[Node]:
    """Each ``<...>.wanted.push(x)`` call."""
    found, stack = [], [root]
    while stack:
        node = stack.pop()
        if node.type == "call_expression":
            called = node.child_by_field_name("function")
            if called is not None and _flat(text_of(called, source)).endswith(f".{wanted}.push"):
                found.append(node)
        stack.extend(node.children)
    return sorted(found, key=lambda one: one.start_byte)


def _field(node: Node, name: str) -> Node:
    """``node``'s child ``name``, which its kind always has."""
    found = node.child_by_field_name(name)
    if found is None:
        raise FactNotFound(f"random event loot: a {node.type} with no {name}")
    return found


def _and(node: Node, source: bytes) -> bool:
    """Whether ``node`` is an ``&&``."""
    return node.type == "binary_expression" and text_of(_field(node, "operator"), source) == "&&"


def _branches(root: Node, source: bytes) -> list[Node]:
    """The initializer of each loop that empties ``DROPS`` and pushes to it: the boss-kill branch."""
    # In the order a walk from the last child first meets them: an enclosing
    # loop before the loops inside it, a later loop before an earlier one.
    loops = sorted(
        (one["loop"] for one in matched_quietly(root, "(for_statement) @loop")),
        key=lambda loop: (-loop.end_byte, loop.start_byte),
    )
    found = []
    for loop in loops:
        start = loop.child_by_field_name("initializer")
        code = _flat(text_of(start, source)) if start is not None else ""
        if start is not None and f".{DROPS}=" in code and f".{DROPS}.push(" in code:
            found.append(start)
    return found


def _conditions(push: Node, source: bytes) -> tuple[float, int]:
    """The chance and the world the conditions over ``push`` set."""
    chance, world, node = 1.0, 1, push
    while node.parent is not None:
        parent = node.parent
        if _and(parent, source):
            if parent.child_by_field_name("right") == node:
                chance, world = _gate(_field(parent, "left"), source, chance, world)
        elif parent.type == "ternary_expression":
            test = _flat(text_of(_field(parent, "condition"), source))
            taken = parent.child_by_field_name("consequence") == node
            if (roll := ROLL.match(test)) is not None:
                chance *= float(roll.group(1)) if taken else 1 - float(roll.group(1))
            elif HALF.match(test):
                chance *= 0.5
            elif parent.child_by_field_name("condition") != node:
                raise FactNotFound(f"random event loot: a drop under `{test[:60]}`")
        elif parent.type == "statement_block" or parent.type == "for_statement":
            break
        node = parent
    return chance, world


def _gate(left: Node, source: bytes, chance: float, world: int) -> tuple[float, int]:
    """Each ``&&``-joined test left of a push."""
    if _and(left, source):
        chance, world = _gate(_field(left, "left"), source, chance, world)
        return _gate(_field(left, "right"), source, chance, world)
    test = _flat(text_of(left, source))
    if (roll := ROLL.match(test)) is not None:
        return chance * float(roll.group(1)), world
    if (where := WORLD.match(test)) is not None:
        return chance, int(where.group(1)) + 1
    raise FactNotFound(f"random event loot: a drop gated by `{test[:60]}`")


def _quantity(push: Node, source: bytes) -> int | None:
    """The quantity pushed beside ``push``: the next ``QUANTITIES`` push in its sequence."""
    node = push
    while node.parent is not None and node.parent.type not in ("parenthesized_expression", "program"):
        node = node.parent
    for call in _pushes(node, source, QUANTITIES):
        argument = call.child_by_field_name("arguments")
        value = _flat(text_of(argument.named_children[0], source)) if argument and argument.named_children else ""
        return int(value) if value.isdigit() else None
    return None


def read_random_event_loot(root: Node, source: bytes) -> Record:
    """Every push of the branch, with its chance, quantity and world.

    Raises:
        FactNotFound: If the branch is not found, or a push or a gate is of a form not read.
    """
    branches = _branches(root, source)
    if len(branches) != 1:
        raise FactNotFound(f"random event loot: {len(branches)} loops start {DROPS} empty and push to it, not one")
    pushes = _pushes(branches[0], source, DROPS)
    chances: dict[tuple[str, int], list[float]] = {}
    quantities: dict[tuple[str, int], int | None] = {}
    families: list[dict[str, Any]] = []
    for push in pushes:
        arguments = push.child_by_field_name("arguments")
        pushed = _flat(text_of(arguments.named_children[0], source)) if arguments else ""
        chance, world = _conditions(push, source)
        quantity = _quantity(push, source)
        if (family := FAMILY.match(pushed)) is not None:
            one = {"family": family.group(1), "high": int(family.group(2)), "per_world": int(family.group(3))}
            if one not in families:
                families.append(one)
            continue
        if (spread := SPREAD.match(pushed)) is not None:
            names = [f"{spread.group(1)}{n}" for n in range(1, int(spread.group(2)) + 1)]
            chance /= len(names)
        elif (name := NAME.match(pushed)) is not None:
            names = [name.group(1)]
        else:
            raise FactNotFound(f"random event loot: a push of `{pushed[:60]}`")
        for item in names:
            chances.setdefault((item, world), []).append(chance)
            quantities[(item, world)] = quantity
    drops = []
    for (item, world), rolls in chances.items():
        missed = 1.0
        for roll in rolls:
            missed *= 1 - roll
        drops.append({"item": item, "chance": round(1 - missed, 6), "quantity": quantities[(item, world)],
                      "world": world})
    return {"drops": drops, "families": families}


RANDOM_EVENT_LOOT = Fact(
    name="random_event_loot",
    at=WHOLE_FILE,
    about="what a random event's boss drops besides its unique items, per kill",
    read=read_random_event_loot,
    gives=RandomEventLootRecord,
)
