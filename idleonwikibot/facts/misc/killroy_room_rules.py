"""Killroy's room upgrades as the code runs them: the choice, and each upgrade's effect.

At the end of a run the HUD (``scripts.ActorEvents_481``, ``_event_killroy``)
offers a grid of upgrades. Choosing the one at position ``n`` adds 1 to
``OptionsListAccount[first + n]`` and 1 to ``OptionsListAccount[runs]``, the
runs finished; position ``n`` may be chosen only when
``runs >= Math.pow(2 * n, Math.min(n, 2))`` or ``n == 0``, and only below
``Math.round(3 + Dream[4])`` positions::

    1 == this._GenINFO[68] && (OLA[runs] >= Math.pow(2*n, Math.min(n, 2)) || 0 == n)
        && n < Math.round(3 + Dream[4]) && 0 <= n
    ... OLA[Math.round(n + first)] = OLA[Math.round(n + first)] + 1, OLA[runs] = OLA[runs] + 1

**An upgrade is a slot, and what it does is wherever that slot is read.** Each
slot between ``first`` and ``runs`` is read in one of three shapes, recorded
with the expression the game writes:

- ``chance``: ``c.randomFloat() < expression && (drops)``, a chance per kill;
- ``count``: ``Math.floor(c.randomFloat() + expression)``, extra spawns, the
  expression's whole part for certain and its fraction as a chance;
- ``value``: ``.push(expression)``, a value the run starts with.

A read conjoined with ``.5 < OLA[slot]`` needs a level; ``needs_level`` says
so. The drops are listed with the share each gets of a drop: a
``p > c.randomFloat() ? A : B`` splits ``p`` and ``1 - p``, an item named
``"X" + c.randomInt(a, b)`` is each of ``Xa`` to ``Xb`` evenly, and any other
choice keeps its condition as ``when`` and its item as ``item_rule``, for the
repository to run.

**The upgrades have no names in the code.** Their names are drawn on their
pictures, so the repository names them.
"""

from __future__ import annotations

from typing import Any

from pydantic import Field
from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    account_slot,
    behaviour_prototype,
    literal,
    matches,
    raised_by,
    text_of,
    unwrapped,
    written,
)
from idleonwikibot.core.extract.code_shapes import bare, conjuncts, field, operator_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record, walk
from idleonwikibot.models._core.base import Model

#: The HUD behaviour whose ``_event_killroy`` takes the choice.
HUD = "scripts.ActorEvents_481"

#: The function that drops an item where a monster died.
DROP = "_customBlock_DropSomething"


def read_killroy_room(root: Node, source: bytes) -> Record:
    """The choice and the six upgrades, as named fields.

    Raises:
        FactNotFound: If the choice is not in the shape above, or an upgrade's
            slot is read in none of the three shapes.
    """
    choice = _choice(behaviour_prototype(root, source, HUD), source)
    slots = range(choice["first_slot"], choice["runs_slot"])
    reads = _reads(root, tuple(slots), source)
    upgrades = []
    for slot in slots:
        if not reads.get(slot):
            raise FactNotFound(f"room upgrade slot {slot} is read in none of the known shapes")
        upgrades.append({"slot": slot, "reads": list(reads[slot].values())})
    return {**choice, "upgrades": upgrades}


def _choice(hud: Node, source: bytes) -> dict[str, Any]:
    """The choosing test and the slots it raises.

    Raises:
        FactNotFound: If no test, or two different ones, gate a choice.
    """
    found = []
    for one in matches(
        hud,
        '((binary_expression operator: ">=") @gate)',
    ):
        gate = one["gate"]
        if not written(gate, source, ("Math", ".", "pow", "(", "2", "*")):
            continue
        runs = account_slot(bare(field(gate, "left")), source)
        rule = unwrapped(field(gate, "right"))
        if runs is None or rule.type != "call_expression":
            continue
        chain = gate
        while chain.parent is not None and chain.parent.type in ("binary_expression", "parenthesized_expression"):
            chain = chain.parent
        top = chain
        while top.parent is not None and top.parent.type in (
            "binary_expression",
            "parenthesized_expression",
            "sequence_expression",
        ):
            top = top.parent
        # The HUD draws the same test to grey out what is locked; the choice is
        # the one an `if` takes.
        if top.parent is not None and top.parent.type == "if_statement":
            found.append((runs, rule, chain, top.parent, gate))
    if len({(slot, text_of(formula, source)) for slot, formula, _, _, _ in found}) != 1:
        raise FactNotFound(f"{HUD}: {len(found)} tests gate a room upgrade, not one")
    runs_slot, unlock, chain, statement, gate = found[0]
    variable = _base(unlock, source)
    return {
        "runs_slot": runs_slot,
        "unlock": {
            "input": variable,
            "expression": text_of(unlock, source),
            "always": _always(gate, variable, source),
        },
        "offered": _offered(chain, variable, source),
        "first_slot": _first_slot(statement, variable, runs_slot, source),
    }


def _base(rule: Node, source: bytes) -> str:
    """``n`` of ``Math.pow(2 * n, ...)``.

    Raises:
        FactNotFound: If the power's base is not twice one name.
    """
    arguments = field(rule, "arguments").named_children
    base = unwrapped(arguments[0]) if arguments else rule
    if (
        base.type == "binary_expression"
        and operator_of(base, source) == "*"
        and literal(field(base, "left"), source) == 2
    ):
        return text_of(unwrapped(field(base, "right")), source)
    raise FactNotFound(f"`{text_of(rule, source)[:80]}` is not Math.pow(2 * n, ...)")


def _always(gate: Node, variable: str, source: bytes) -> int | None:
    """``k`` of the ``gate || k == n`` that lets position ``k`` be chosen at any count."""
    current = gate
    while current.parent is not None and current.parent.type == "parenthesized_expression":
        current = current.parent
    parent = current.parent
    if parent is None or parent.type != "binary_expression" or operator_of(parent, source) != "||":
        return None
    other = unwrapped(field(parent, "right"))
    if (
        other.type == "binary_expression"
        and operator_of(other, source) == "=="
        and text_of(unwrapped(field(other, "right")), source) == variable
    ):
        value = literal(field(other, "left"), source)
        return value if isinstance(value, int) else None
    return None


def _offered(chain: Node, variable: str, source: bytes) -> str:
    """``limit`` of the ``n < limit`` conjoined with the gate."""
    for one in conjuncts(chain, source):
        if (
            one.type == "binary_expression"
            and operator_of(one, source) == "<"
            and text_of(unwrapped(field(one, "left")), source) == variable
        ):
            return text_of(unwrapped(field(one, "right")), source)
    raise FactNotFound(f"{HUD}: the room upgrade gate bounds `{variable}` by nothing")


def _first_slot(statement: Node, variable: str, runs: int, source: bytes) -> int:
    """``first`` of the ``OLA[Math.round(n + first)] += 1`` the gated choice makes.

    Raises:
        FactNotFound: If the choice raises no such slot, or the runs slot is not
            raised with it.
    """
    body = field(statement, "consequence")
    firsts, runs_raised = set(), False
    for node in walk(body):
        if node.type != "assignment_expression":
            continue
        target = unwrapped(field(node, "left"))
        if account_slot(target, source) == runs and raised_by(field(node, "right"), runs, source) == 1:
            runs_raised = True
        if target.type == "subscript_expression" and variable in text_of(field(target, "index"), source):
            index = unwrapped(field(target, "index"))
            for number in walk(index):
                if number.type == "number":
                    value = literal(number, source)
                    if isinstance(value, int):
                        firsts.add(value)
    if len(firsts) != 1 or not runs_raised:
        raise FactNotFound(f"{HUD}: the choice raises slots at {sorted(firsts)}, runs raised {runs_raised}")
    return firsts.pop()


def _reads(root: Node, slots: tuple[int, ...], source: bytes) -> dict[int, dict[tuple[str, str], Any]]:
    """Every read of each slot in one of the three shapes, by slot."""
    wanted = {str(one) for one in slots}
    found: dict[int, dict[tuple[str, str], Any]] = {}
    for one in matches(root, "((subscript_expression index: (number) @n) @read)"):
        if text_of(one["n"], source) not in wanted:
            continue
        read = one["read"]
        slot = account_slot(read, source)
        if slot not in slots:
            continue
        shaped = _shape(read, source)
        if shaped is not None:
            found.setdefault(slot, {}).setdefault((shaped["kind"], shaped["expression"]), shaped)
    return found


def _shape(read: Node, source: bytes) -> dict[str, Any] | None:
    """The chance, count or value ``read`` is part of, or None."""
    current = read
    while current.parent is not None:
        parent = current.parent
        if parent.type in ("expression_statement", "statement_block", "assignment_expression"):
            return None
        if (
            parent.type == "binary_expression"
            and operator_of(parent, source) == "<"
            and _is_random(field(parent, "left"), source)
            and field(parent, "right") == current
        ):
            return {
                "kind": "chance",
                "expression": text_of(unwrapped(current), source),
                "needs_level": _needs_level(parent, read, source),
                "drops": _drops(_after(parent, source), source),
            }
        if parent.type == "binary_expression" and operator_of(parent, source) == "+":
            caller = parent.parent.parent if parent.parent is not None else None
            if (
                _is_random(field(parent, "left"), source)
                and caller is not None
                and caller.type == "call_expression"
                and text_of(field(caller, "function"), source) == "Math.floor"
            ):
                return {
                    "kind": "count",
                    "expression": text_of(unwrapped(current), source),
                    "needs_level": False,
                    "drops": [],
                }
        if parent.type == "arguments" and parent.parent is not None:
            function = text_of(field(parent.parent, "function"), source)
            if function.endswith(".push"):
                return {
                    "kind": "value",
                    "expression": text_of(unwrapped(current), source),
                    "needs_level": False,
                    "drops": [],
                }
            if not function.startswith("Math.") and not function.endswith(".asNumber"):
                return None
        current = parent
    return None


def _is_random(node: Node, source: bytes) -> bool:
    return text_of(unwrapped(node), source).endswith(".randomFloat()")


def _needs_level(test: Node, read: Node, source: bytes) -> bool:
    """Whether ``test`` is conjoined with ``.5 < OLA[slot]`` of the slot ``read`` reads."""
    chain = test
    while chain.parent is not None and chain.parent.type in ("binary_expression", "parenthesized_expression"):
        if chain.parent.type == "binary_expression" and operator_of(chain.parent, source) != "&&":
            break
        chain = chain.parent
    slot = account_slot(read, source)
    for one in conjuncts(chain, source):
        if one.type == "binary_expression" and operator_of(one, source) == "<":
            bound = unwrapped(field(one, "left"))
            if bound.type == "number" and account_slot(bare(field(one, "right")), source) == slot:
                return True
    return False


def _after(test: Node, source: bytes) -> Node | None:
    """What the ``&&`` chain holding ``test`` runs when every part up to it passes."""
    current = test
    while current.parent is not None:
        parent = current.parent
        if parent.type == "parenthesized_expression":
            current = parent
            continue
        if parent.type != "binary_expression" or operator_of(parent, source) != "&&":
            return None
        if parent.child_by_field_name("left") == current:
            return field(parent, "right")
        current = parent
    return None


def _drops(node: Node | None, source: bytes, share: float = 1.0, when: str | None = None) -> list[dict[str, Any]]:
    """The items ``node`` drops, with the share of a drop each gets."""
    if node is None:
        return []
    node = unwrapped(node)
    if node.type == "sequence_expression":
        return [drop for part in node.named_children for drop in _drops(part, source, share, when)]
    if node.type == "ternary_expression":
        test = unwrapped(field(node, "condition"))
        consequence, alternative = field(node, "consequence"), field(node, "alternative")
        if (
            test.type == "binary_expression"
            and operator_of(test, source) == ">"
            and _is_random(field(test, "right"), source)
            and unwrapped(field(test, "left")).type == "number"
        ):
            chance = float(literal(field(test, "left"), source))
            return _drops(consequence, source, share * chance, when) + _drops(
                alternative, source, share * (1 - chance), when
            )
        condition = text_of(test, source)
        return _drops(consequence, source, share, condition) + _drops(
            alternative, source, share, f"!({condition})"
        )
    if node.type == "binary_expression" and operator_of(node, source) == "&&":
        condition = text_of(unwrapped(field(node, "left")), source)
        return _drops(field(node, "right"), source, share, condition)
    if node.type == "call_expression" and text_of(field(node, "function"), source).endswith(DROP):
        return _items(field(node, "arguments").named_children[0], source, share, when)
    return []


def _items(name: Node, source: bytes, share: float, when: str | None) -> list[dict[str, Any]]:
    name = unwrapped(name)
    if name.type == "string":
        return [{"item": literal(name, source), "item_rule": None, "share": share, "when": when}]
    if name.type == "binary_expression" and operator_of(name, source) == "+":
        prefix, suffix = unwrapped(field(name, "left")), unwrapped(field(name, "right"))
        if (
            prefix.type == "string"
            and suffix.type == "call_expression"
            and text_of(field(suffix, "function"), source).endswith(".randomInt")
        ):
            low, high = (literal(one, source) for one in field(suffix, "arguments").named_children)
            if isinstance(low, int) and isinstance(high, int):
                count = high - low + 1
                return [
                    {"item": f"{literal(prefix, source)}{one}", "item_rule": None, "share": share / count, "when": when}
                    for one in range(low, high + 1)
                ]
    return [{"item": None, "item_rule": text_of(name, source), "share": share, "when": when}]


class Unlock(Model):
    """``KillroyRoomRecord.unlock``."""

    input_: str = Field(alias='input')
    expression: str
    always: int


class Drop(Model):
    """One of ``Read.drops``."""

    item: str | None
    item_rule: str | None
    share: float
    when: str | None


class Read(Model):
    """One of ``Upgrade.reads``."""

    kind: str
    expression: str
    needs_level: bool
    drops: list[Drop]


class Upgrade(Model):
    """One of ``KillroyRoomRecord.upgrades``."""

    slot: int
    reads: list[Read]


class KillroyRoomRecord(Model):
    """The ``killroy_room`` record."""

    runs_slot: int
    unlock: Unlock
    offered: str
    first_slot: int
    upgrades: list[Upgrade]


KILLROY_ROOM = Fact(
    name="killroy_room",
    at=WHOLE_FILE,
    about="Killroy's room upgrades: which may be chosen, and what each slot's level does",
    read=read_killroy_room,
    gives=KillroyRoomRecord,
)
