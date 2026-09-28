"""What a build says about its running event: the server key, the end, the names, the pity.

Three small facts, each read where the game keeps it:

- **the running event**, ``_customBlock_eventStatus``: the server key the event
  runs under (``"CropFun"==u.getServerVarLoadString("EventActive")``) and the
  epochs, in milliseconds, it compares the clock with. Each epoch is kept with
  the comparison it sits in, because which one is the start and which the end
  is the comparison's to say, not this reader's;
- **the event's names**, the ``Event_*`` branches of ``_customBlock_RunCodeOfType``
  (from 1.09a): the game's name for it, the box item and its plural, the end
  sentence, the big pet and the spectacular pet's type and cost, each the
  literal its branch returns;
- **the jackpot pity**, ``OptionsListAccount[344]``: the value it is set to, and
  where it is set and counted down.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    behaviour_prototypes,
    enclosing_behaviour,
    literal,
    matches,
    text_of,
    unwrapped,
)
from idleonwikibot.core.extract.facts import Fact, FactNotFound, Record
from idleonwikibot.core.extract.locate import Definition
from idleonwikibot.core.logic.dispatch import scan

#: The server variable naming the running event.
ACTIVE = "EventActive"

#: An epoch in milliseconds is at least this: 2001-09-09. A smaller number in
#: the status function is something else.
EPOCH_FLOOR = 1e12

#: The prefix of the event-name branches.
NAMES = "Event_"

#: The account slot holding the jackpot pity count.
PITY = 344


def read_event_status(body: Node, source: bytes) -> Record:
    """The server key and every epoch the status test compares with.

    Raises:
        FactNotFound: If no test names the server key.
    """
    keys = matches(
        body,
        "((binary_expression left: (string (string_fragment) @key) right: (call_expression"
        ' arguments: (arguments (string (string_fragment) @var)))) (#eq? @var "' + ACTIVE + '"))',
    )
    names = sorted({text_of(one["key"], source) for one in keys})
    if not names:
        raise FactNotFound(f"no test of {ACTIVE} in the status function")
    epochs = []
    for number in matches(body, "((number) @n)"):
        value = literal(number["n"], source)
        if isinstance(value, (int, float)) and value >= EPOCH_FLOOR:
            epochs.append({"epoch": int(value), "test": text_of(_comparison(number["n"], source), source)})
    return {"server_keys": names, "epochs": epochs}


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


def read_event_names(body: Node, source: bytes) -> Record:
    """Each ``Event_*`` branch and the literal it returns.

    Raises:
        FactNotFound: If the dispatch holds no such branch, which is the case
            in a build older than the block.
    """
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
    names: dict[str, Any] = _either_named(body, source)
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


def _either_named(body: Node, source: bytes) -> dict[str, Any]:
    """Branches named by several keys (``"Event_EndedSentence"==e||"…2"==e``).

    The dispatch walker takes a branch by one key; a test that is only tests of
    the key against ``Event_*`` literals joined by ``||`` names each of them.
    """
    found: dict[str, Any] = {}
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


def read_jackpot_pity(root: Node, source: bytes) -> Record:
    """Where ``OptionsListAccount[344]`` is set to a number, and where it counts down.

    Raises:
        FactNotFound: If the slot is set nowhere.
    """
    prototypes = behaviour_prototypes(root, source)
    sets = matches(
        root,
        "((assignment_expression left: (subscript_expression object: (call_expression"
        " arguments: (arguments (string (string_fragment) @list))) index: (number) @at)"
        ' right: (_) @value) @set (#eq? @list "OptionsListAccount") (#eq? @at "'
        + str(PITY)
        + '"))',
    )
    starts: list[dict[str, Any]] = []
    counts: list[str] = []
    for one in sets:
        place = _place(prototypes, one["set"], source)
        value = unwrapped(one["value"])
        if value.type == "number":
            starts.append({"value": literal(value, source), "set_in": place})
        elif _less_one(value, source):
            counts.append(place)
    if not starts:
        raise FactNotFound(f"OptionsListAccount[{PITY}] is set to no number")
    return {"starts": starts, "counts_down_in": sorted(set(counts))}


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


def _place(prototypes: dict[str, Node], node: Node, source: bytes) -> str:
    """``<behaviour>.<method>`` holding ``node``, where a behaviour holds it."""
    try:
        name = enclosing_behaviour(prototypes, node).removeprefix("scripts.")
    except FactNotFound:
        return _function_name(node, source)
    method = "?"
    current: Node | None = node
    while current is not None:
        if current.type == "pair" and current.parent is not None and any(
            current.parent == one for one in prototypes.values()
        ):
            key = current.child_by_field_name("key")
            method = text_of(key, source) if key is not None else "?"
            break
        current = current.parent
    return f"{name}.{method}"


def _function_name(node: Node, source: bytes) -> str:
    """``<behaviour>.<block>`` for a static block: ``w._customBlock_OnPlayStart4=function``.

    A behaviour's static blocks are assigned in the sequence that names it
    (``w.__name__="scripts.ActorEvents_266",w._customBlock_…=function``); the
    nearest ``__name__`` assignment to the same variable before the block names
    the behaviour. Without one the block's name stands alone.
    """
    current: Node | None = node
    while current is not None:
        if current.type == "assignment_expression":
            left, right = current.child_by_field_name("left"), current.child_by_field_name("right")
            field = left.child_by_field_name("property") if left is not None else None
            owner = left.child_by_field_name("object") if left is not None else None
            if right is not None and right.type == "function_expression" and field is not None and owner is not None:
                block = text_of(field, source)
                behaviour = _named_before(current, text_of(owner, source), source)
                return f"{behaviour}.{block}" if behaviour else block
        current = current.parent
    return "?"


def _named_before(assignment: Node, variable: str, source: bytes) -> str | None:
    """The behaviour ``<variable>.__name__`` is set to earlier in ``assignment``'s sequence."""
    current: Node | None = assignment
    while current is not None and current.parent is not None and current.parent.type == "sequence_expression":
        current = current.parent
    if current is None or current.type != "sequence_expression":
        return None
    named: str | None = None
    for one in matches(current, '((assignment_expression left: (member_expression object: (identifier) @var property: (property_identifier) @field) right: (string (string_fragment) @name)) @set (#eq? @field "__name__"))'):
        if one["set"].start_byte > assignment.start_byte:
            break
        if text_of(one["var"], source) == variable:
            named = text_of(one["name"], source).removeprefix("scripts.")
    return named


EVENT_STATUS = Fact(
    name="event_status",
    block="eventStatus",
    about="the running event's server key and the epochs its status test compares",
    read=read_event_status,
)

EVENT_NAMES = Fact(
    name="event_names",
    block="RunCodeOfType",
    about="the running event's names: game name, box item, sentences, pets",
    read=read_event_names,
)

JACKPOT_PITY = Fact(
    name="jackpot_pity",
    block=None,
    about="the jackpot pity count's start value, and where it counts down",
    read=read_jackpot_pity,
)
