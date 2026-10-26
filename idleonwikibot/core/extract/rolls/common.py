"""What reading a roll shares: the names the code rolls with, one path's state through a branch, and the small helpers on conditions and values."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import unwrapped

#: The engine attributes a roll draws into, and hands its result out through.
DRAW, ITEM = "DummyNumber", "DummyText2"


#: Where a summoning box names the monster it spawns. The dialogue box writes
#: its text here too, so only a literal counts.
MONSTER = "DummyText"


#: The call that spawns a monster.
SPAWN = "_customBlock_CreateMonster"


#: The engine's random calls.
RANDOM_INT, RANDOM_FLOAT, RANDOM_BETWEEN = "randomInt", "randomFloat", "randomFloatBetween"


#: The calls that hand something over, kept as effects where a branch makes one
#: beyond its item and quantity.
GRANTS = ("_customBlock_GiveItem", "_customBlock_DropSomething", "_customBlock_CreateMonster")


@dataclass
class Path:
    """The state of one path through a branch."""

    conditions: list[dict[str, Any]] = field(default_factory=list)
    item: Any = None
    quantity: Any = None
    #: The draw the next threshold tests: its bounds, and whether it is whole.
    draw: dict[str, Any] | None = None
    effects: list[str] = field(default_factory=list)
    env: dict[str, Node] = field(default_factory=dict)
    monster: Any = None
    spawns: bool = False
    #: How many times the outcome is handed out, where a loop repeats it.
    times: Any = None
    #: The account slot the outcome raises, where it is one.
    slot: int | None = None
    #: Account slots the path sets to a literal: ``{"slot", "value"}``.
    settings: list[dict[str, Any]] = field(default_factory=list)
    #: How many monsters a loop spawns, each through its own pass.
    spawn_count: Any = None

    def fork(self, *added: dict[str, Any]) -> Path:
        return Path(
            [*self.conditions, *added],
            self.item,
            self.quantity,
            self.draw,
            list(self.effects),
            dict(self.env),
            self.monster,
            self.spawns,
            self.times,
            self.slot,
            list(self.settings),
            self.spawn_count,
        )


class _Pending:
    """The test left over from a condition whose statements have run.

    Stands in as a step so the statements before it run on the path in order,
    and the draw they make is recognised by the test that reads it.
    """

    type = "pending_test"

    def __init__(self, test: Node, yes: list[Node], no: list[Node]) -> None:
        self.test = test
        self.yes = yes
        self.no = no
        self.named_children: list[Node] = []


def _flattened(sequence: Node) -> list[Node]:
    """A comma sequence's elements, however the parser nested them."""
    found: list[Node] = []
    for child in sequence.named_children:
        if unwrapped(child).type == "sequence_expression":
            found += _flattened(unwrapped(child))
        else:
            found.append(child)
    return found


class _Assignment:
    """An assignment the reader makes up for one side of a chosen value.

    ``target = test ? a : b`` is read as two paths, one assigning ``a`` and one
    ``b``; this stands in for each as a step, with the attributes the reader
    asks of an assignment node.
    """

    type = "assignment_expression"

    def __init__(self, target: Node, value: Node) -> None:
        self.fields = {"left": target, "right": value}
        self.named_children: list[Node] = []

    def child_by_field_name(self, name: str) -> Node | None:
        return self.fields.get(name)


def _outside_family(wanted: Any, item: Any) -> bool:
    """Whether a literal cannot be any member of a family the path picked."""
    if not isinstance(item, dict) or "family" not in item or not isinstance(wanted, str):
        return False
    prefix = str(item["family"])
    if not wanted.startswith(prefix):
        return True
    suffix = wanted[len(prefix) :]
    if not suffix.isdigit():
        return True
    return not item["low"] <= int(suffix) <= item["high"]


def _merged(leaves: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Leaves with the state tests that decide nothing taken out."""
    changed = True
    while changed:
        changed = False
        seen: dict[str, int] = {}
        out: list[dict[str, Any]] = []
        for leaf in leaves:
            states = leaf["states"]
            merged = False
            for index, state in enumerate(states):
                rest = states[:index] + states[index + 1 :]
                partner = _key(leaf, rest, _negated(state))
                if partner in seen:
                    other = out[seen[partner]]
                    other["states"] = rest
                    seen = {_key(one, one["states"]): at for at, one in enumerate(out)}
                    merged = changed = True
                    break
            if merged:
                continue
            key = _key(leaf, states)
            if key in seen:
                changed = True
                continue
            seen[key] = len(out)
            out.append(leaf)
        leaves = out
    return leaves


def _key(leaf: dict[str, Any], states: list[str], extra: str | None = None) -> str:
    """A leaf's identity: its outcome and the rest of its conditions."""
    shown = sorted({*states, extra} if extra is not None else set(states))
    return repr(
        (
            leaf["item"],
            leaf["monster"],
            leaf["spawns"],
            leaf["quantity"],
            leaf["ranges"],
            sorted(leaf["picks"]),
            leaf["effects"],
            leaf["account_settings"],
            leaf.get("times"),
            leaf.get("slot"),
            leaf.get("spawn_count"),
            shown,
        )
    )


def _negated(state: str) -> str:
    """``!(x)`` for ``x``, and ``x`` for ``!(x)``."""
    if state.startswith("!(") and state.endswith(")"):
        return state[2:-1]
    return f"!({state})"


def _is_number(node: Node) -> bool:
    """A number literal, negative ones included."""
    node = unwrapped(node)
    if node.type == "number":
        return True
    return (
        node.type == "unary_expression"
        and node.named_children != []
        and unwrapped(node.named_children[-1]).type == "number"
        and node.text is not None
        and node.text.startswith(b"-")
    )


def _rounded(node: Node) -> Node:
    """The argument of ``Math.round(x)``, or ``node`` itself."""
    node = unwrapped(node)
    if node.type == "call_expression":
        arguments = node.child_by_field_name("arguments")
        callee = node.child_by_field_name("function")
        if (
            callee is not None
            and callee.text is not None
            and callee.text.endswith(b".round")
            and arguments is not None
            and len(arguments.named_children) == 1
        ):
            return unwrapped(arguments.named_children[0])
    return node


def _comparison(operator: str, flipped: bool) -> Any:
    """``test(number, value)`` for ``number <op> value`` (or ``value <op> number``)."""
    tests = {
        "==": lambda n, v: n == v,
        "!=": lambda n, v: n != v,
        "<": lambda n, v: n < v,
        ">": lambda n, v: n > v,
        "<=": lambda n, v: n <= v,
        ">=": lambda n, v: n >= v,
    }
    test = tests.get(operator)
    if test is None:
        return None
    return (lambda n, v: test(v, n)) if flipped else test


def _share(span: dict[str, Any]) -> float | None:
    """The chance a draw lands in ``[from, below)``."""
    draw = span["draw"]
    if not draw or draw.get("random") not in (RANDOM_INT, RANDOM_BETWEEN):
        return None
    low, high = float(draw["low"]), float(draw["high"])
    start = low if span["from"] is None else max(low, float(span["from"]))
    stop = span["below"]
    if draw["random"] == RANDOM_INT:
        last = high if stop is None else min(high, stop - 1e-9)
        count = sum(1 for value in range(int(low), int(high) + 1) if start <= value <= last)
        return count / (int(high) - int(low) + 1)
    end = high if stop is None else min(high, stop)
    return max(0.0, end - start) / (high - low)
