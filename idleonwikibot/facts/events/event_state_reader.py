"""The event-state shapes: the status block's comparisons, the name branches, the pity slot's sets.

- ``_customBlock_eventStatus``: each ``"<key>"==u.getServerVarLoadString(...)``
  test, and each comparison of the clock with a number large enough to be an
  epoch, kept whole;
- the ``Event_*`` branches of ``_customBlock_RunCodeOfType``, each the literal
  its branch returns, a branch of two keys naming both;
- the pity slot: the ``OptionsListAccount`` entry the screen shows the jackpot's
  plays left from (``"Jackpot_Guaranteed_in_" + OptionsListAccount[n] + ...``),
  each assignment of a number to it and each of it less one, by the method
  holding it.
"""

from __future__ import annotations

from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    behaviour_prototypes,
    literal,
    matches,
    place_of,
    text_of,
    unwrapped,
)
from idleonwikibot.core.extract.facts import FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import Definition
from idleonwikibot.core.logic.dispatch import scan
from idleonwikibot.facts.shapes.anchors import Prefix, scopes
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.links import read_on
from idleonwikibot.facts.shapes.values import dug


@dataclass(frozen=True, eq=False)
class EventStatus:
    """The server key and every epoch the status test compares with.

    Raises:
        FactNotFound: If no test names the server key.

    Compared and hashed as itself.
    """

    def __call__(self, node: Node, source: bytes) -> Record:
        return _read_event_status(node, source)


@dataclass(frozen=True, eq=False)
class EventNames:
    """Each ``Event_*`` branch and the literal it returns.

    Raises:
        FactNotFound: If the dispatch holds no such branch, which is the case
            in a build older than the block.

    Compared and hashed as itself.
    """

    def __call__(self, node: Node, source: bytes) -> Record:
        return _read_event_names(node, source)


@dataclass(frozen=True, eq=False)
class JackpotPity:
    """Where the pity slot is set to a number, and where it counts down.

    Raises:
        FactNotFound: If the slot is set nowhere.

    Compared and hashed as itself.
    """

    def __call__(self, node: Node, source: bytes) -> Record:
        return _read_jackpot_pity(node, source)


#: The server variable naming the running event.
ACTIVE = "EventActive"

#: An epoch in milliseconds is at least this: 2001-09-09. A smaller number in
#: the status function is something else.
EPOCH_FLOOR = 1e12

#: The prefix of the event-name branches.
NAMES = "Event_"

#: Where the screen shows the jackpot's plays left: the pity count's slot.
SHOWN = '"Jackpot_Guaranteed_in_" + OptionsListAccount[$pity] + $_'


def _read_event_status(body: Node, source: bytes) -> Record:
    keys = matches(
        body,
        "((binary_expression left: (string (string_fragment) @key) right: (call_expression"
        ' arguments: (arguments (string (string_fragment) @var)))) (#eq? @var "' + ACTIVE + '"))',
    )
    names = sorted({text_of(one["key"], source) for one in keys})
    if not names:
        raise FactNotFound(f"no test of {ACTIVE} in the status function")
    epochs: list[dict[str, Json]] = []
    for number in matches(body, "((number) @n)"):
        value = literal(number["n"], source)
        if isinstance(value, (int, float)) and value >= EPOCH_FLOOR:
            epochs.append({"epoch": int(value), "test": text_of(_comparison(number["n"], source), source)})
    return {"server_keys": [*names], "epochs": [*epochs]}


#: The operators that make a comparison.
COMPARISONS = ("<", ">", "<=", ">=", "==", "!=")


def _comparison(node: Node, source: bytes) -> Node:
    """The nearest comparison around ``node``, or ``node`` where there is none."""
    current = node.parent
    while current is not None:
        operator = current.child_by_field_name("operator") if current.type == "binary_expression" else None
        if operator is not None and text_of(operator, source) in COMPARISONS:
            return current
        current = current.parent
    return node


def _read_event_names(body: Node, source: bytes) -> Record:
    function = body.parent
    parameters = function.child_by_field_name("parameters") if function is not None else None
    if parameters is None:
        raise FactNotFound("the block's body is not a function's")
    definition = Definition(
        name="",
        owner="",
        body=body,
        parameters=tuple(text_of(one, source) for one in parameters.named_children),
        offset=body.start_byte,
    )
    names: dict[str, Json] = _either_named(body, source)
    for branch in scan(definition, source).taken:
        if not branch.key.startswith(NAMES):
            continue
        node = branch.body
        while node.type == "statement_block" and len(node.named_children) == 1:
            node = node.named_children[0]
        value = node.named_children[0] if node.type == "return_statement" and node.named_children else node
        if unwrapped(value).type in ("string", "number"):
            names[branch.key] = literal(value, source)
    if not names:
        raise FactNotFound(f"no {NAMES} branch in this build")
    return {"names": names}


def _either_named(body: Node, source: bytes) -> dict[str, Json]:
    """Branches named by several keys (``"Event_EndedSentence"==e||"…2"==e``).

    The dispatch walker takes a branch by one key; a test that is only tests of
    the key against ``Event_*`` literals joined by ``||`` names each of them.
    """
    found: dict[str, Json] = {}
    for statement in matches(body, "((if_statement) @if)"):
        node = statement["if"]
        condition = node.child_by_field_name("condition")
        consequence = node.child_by_field_name("consequence")
        if condition is None or consequence is None:
            continue
        keys = _keys(unwrapped(condition), source)
        if not keys or len(keys) < 2:
            continue
        value = consequence.named_children[0] if consequence.type == "return_statement" and consequence.named_children else None
        if value is not None and unwrapped(value).type in ("string", "number"):
            for key in keys:
                found[key] = literal(value, source)
    return found


def _keys(condition: Node, source: bytes) -> list[str] | None:
    """The ``Event_*`` keys a condition of only ``"key"==e`` tests joins by ``||``."""
    if condition.type != "binary_expression":
        return None
    operator = text_of(condition.child_by_field_name("operator") or condition, source)
    left, right = condition.child_by_field_name("left"), condition.child_by_field_name("right")
    if left is None or right is None:
        return None
    if operator == "||":
        a, b = _keys(unwrapped(left), source), _keys(unwrapped(right), source)
        return a + b if a is not None and b is not None else None
    if operator == "==" and left.type == "string" and right.type == "identifier":
        key = literal(left, source)
        return [key] if isinstance(key, str) and key.startswith(NAMES) else None
    return None


def _pity_slot(root: Node, source: bytes) -> int:
    """The slot the screen shows the jackpot's plays left from.

    Raises:
        FactNotFound: If no screen shows it, or two slots are shown.
    """
    shown = {dug(found["pity"], int) for tree in scopes(root, source, Prefix("Jackpot_Guaranteed_in_"))
             for one in tree.walk() if (found := read_on(SHOWN, one, {"pity": Int()})) is not None}
    if len(shown) != 1:
        raise FactNotFound(f"the jackpot's plays left are shown from {len(shown)} slots")
    return shown.pop()


def _read_jackpot_pity(root: Node, source: bytes) -> Record:
    pity = _pity_slot(root, source)
    prototypes = behaviour_prototypes(root, source)
    sets = matches(
        root,
        "((assignment_expression left: (subscript_expression object: (call_expression"
        " arguments: (arguments (string (string_fragment) @list))) index: (number) @at)"
        ' right: (_) @value) @set (#eq? @list "OptionsListAccount") (#eq? @at "'
        + str(pity)
        + '"))',
    )
    starts: list[dict[str, Json]] = []
    counts: list[str] = []
    for one in sets:
        place = place_of(prototypes, one["set"], source)
        value = unwrapped(one["value"])
        if value.type == "number":
            starts.append({"value": literal(value, source), "set_in": place})
        elif _less_one(value, source):
            counts.append(place)
    if not starts:
        raise FactNotFound(f"OptionsListAccount[{pity}] is set to no number")
    return {"starts": [*starts], "counts_down_in": [*sorted(set(counts))]}


def _less_one(value: Node, source: bytes) -> bool:
    """Whether ``value`` is something minus 1, rounded or not."""
    value = unwrapped(value)
    if value.type == "call_expression":
        arguments = value.child_by_field_name("arguments")
        if arguments is not None and len(arguments.named_children) == 1:
            value = unwrapped(arguments.named_children[0])
    operator = value.child_by_field_name("operator") if value.type == "binary_expression" else None
    right = value.child_by_field_name("right") if value.type == "binary_expression" else None
    return (
        operator is not None
        and text_of(operator, source) == "-"
        and right is not None
        and unwrapped(right).type == "number"
        and literal(right, source) == 1
    )
