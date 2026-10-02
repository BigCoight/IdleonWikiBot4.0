"""What each event box can hold, read from the code that opens it.

An event box is an item whose use runs code, not a table. The inventory's
handler (``scripts.ActorEvents_38``) names the box, sets a trigger and calls one
of three open functions::

    if ("Quest85" == "" + h.string(InventoryOrder[slot]))
        this._TRIGGERtext = "3rdYearAnni", this._customEvent_OpenEventBox2();

and the open function rolls the box's contents in its branch for that trigger.

**A box is read from the statements that test its own trigger**, in the order
the function holds them: the branch that rolls it, and any later statement
that overrides its outcome (``"OpenGiftmasGold24"==this._TRIGGERtext&&
(DummyText2="Timecandy9")``). The roll reader (:mod:`core.extract.rolls`) runs
them with the trigger known, so the tests settle. Reading the whole function
instead reads rolls no trigger gates -- a looped card roll shared by several
branches -- into every box.

A box whose contents are a monster rather than an item names it in another
attribute and is not read here; a box whose function holds no outcome for its
trigger is recorded with none, rather than left out.

**A box's counter** is the account slot its statements raise by one each time
one is opened -- ``OptionsListAccount[25]``, which the box's own dialogue calls
"boxes opened". A test of that slot in an outcome's path reads the count *after*
the raise when the raise comes before the roll, so ``400<=slot`` is the 400th
box. ``counter`` records the slot and whether it is raised before the roll; a
box whose statements raise no slot by one, or more than one, has none.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    account_slot,
    behaviour_prototype,
    literal,
    matches,
    raised_by,
    strings_equal_to,
    text_of,
)
from idleonwikibot.core.extract.facts import Fact, FactNotFound, Record
from idleonwikibot.core.extract.rolls import RollReader, tested_statements

#: The inventory's behaviour, which opens the boxes.
INVENTORY = "scripts.ActorEvents_38"

#: The attribute holding the inventory, which a dispatch tests the used slot of.
INVENTORY_ORDER = "InventoryOrder"

#: What an open function's branches test to select a box.
TRIGGER = "this._TRIGGERtext"

#: The open functions' shared prefix.
OPEN = "_customEvent_OpenEventBox"


def read_event_boxes(root: Node, source: bytes) -> Record:
    """Every box the inventory opens: its trigger, function, and outcomes.

    Raises:
        FactNotFound: If the inventory names no box, or names an open function
            its prototype does not define.
    """
    prototype = behaviour_prototype(root, source, INVENTORY)
    methods = _methods(prototype, source)
    boxes = list(dict.fromkeys(_boxes(prototype, source)))
    if not boxes:
        raise FactNotFound(f"{INVENTORY} opens no event box")
    found: list[dict[str, Any]] = []
    for box, trigger, method in boxes:
        body = methods.get(method)
        if body is None:
            raise FactNotFound(f"{box} calls {method}, which {INVENTORY} does not define")
        statements = tested_statements(body, source, TRIGGER, trigger)
        leaves = RollReader(source, {TRIGGER: trigger}).leaves_of(statements)
        found.append(
            {
                "box": box,
                "trigger": trigger,
                "opens_with": method,
                "counter": _counter(statements, source, leaves),
                "outcomes": leaves,
            }
        )
    return {"boxes": found}


def _counter(
    statements: list[Node], source: bytes, leaves: list[dict[str, Any]]
) -> dict[str, Any] | None:
    """``{"slot", "before_roll"}`` for the one slot the statements raise by one.

    The roll is the first draw the leaves' ranges read, where the roll reader
    recorded it; a box opening also calls the random functions to scatter what
    it spawns, and those are not the roll. None where no slot is raised by one,
    or where two different slots are.
    """
    raised: dict[int, int] = {}
    for statement in statements:
        for found in matches(statement, "((assignment_expression left: (_) @slot right: (_) @value) @at)"):
            slot = account_slot(found["slot"], source)
            if slot is not None and raised_by(found["value"], slot, source) == 1:
                raised.setdefault(slot, found["at"].start_byte)
    if len(raised) != 1:
        return None
    draws = [
        span["draw"]["at"]
        for leaf in leaves
        for span in leaf.get("ranges", [])
        if span.get("draw") and "at" in span["draw"]
    ]
    slot, at = next(iter(raised.items()))
    return {"slot": slot, "before_roll": not draws or at < min(draws)}


def _boxes(prototype: Node, source: bytes) -> list[tuple[str, str, str]]:
    """Each ``(box item, trigger, open function)`` the inventory dispatches.

    The handler dispatches twice, once as an ``if`` chain and once as a chain of
    conditionals, and the two do not list the same boxes; both are read.
    """
    dispatches = matches(
        prototype,
        "((if_statement condition: (parenthesized_expression (binary_expression"
        " left: (string (string_fragment) @box) right: (_) @slot)) consequence: (_) @then))",
    ) + matches(
        prototype,
        "((ternary_expression condition: (binary_expression"
        " left: (string (string_fragment) @box) right: (_) @slot) consequence: (_) @then))",
    )
    found: list[tuple[str, str, str]] = []
    for dispatch in dispatches:
        if not strings_equal_to(dispatch["slot"], INVENTORY_ORDER):
            # A test of something else -- the item's type -- names no box.
            continue
        named = dispatch["box"].parent
        if named is None or source[named.end_byte : dispatch["slot"].start_byte].strip() != b"==":
            # `"Quest49"!=…&&(…)` is "not this box, try the next": the
            # branch it guards opens another one.
            continue
        then = dispatch["then"]
        triggers = matches(
            then,
            "((assignment_expression left: (member_expression object: (this)"
            " property: (property_identifier) @field) right: (string) @trigger)"
            ' (#eq? @field "_TRIGGERtext"))',
        )
        calls = matches(
            then,
            "((call_expression function: (member_expression object: (this)"
            " property: (property_identifier) @method))"
            ' (#match? @method "^' + OPEN + '"))',
        )
        if len(triggers) != 1 or len(calls) != 1:
            continue
        if then.named_children and then.named_children[0].type in (
            "if_statement",
            "ternary_expression",
        ):
            continue
        trigger = literal(triggers[0]["trigger"], source)
        if not isinstance(trigger, str):
            continue
        found.append((text_of(dispatch["box"], source), trigger, text_of(calls[0]["method"], source)))
    return found


def _methods(prototype: Node, source: bytes) -> dict[str, Node]:
    """The open functions' bodies, by name."""
    found: dict[str, Node] = {}
    for pair in prototype.named_children:
        if pair.type != "pair":
            continue
        key, value = pair.child_by_field_name("key"), pair.child_by_field_name("value")
        if key is None or value is None or value.type != "function_expression":
            continue
        name = text_of(key, source)
        body = value.child_by_field_name("body")
        if name.startswith(OPEN) and body is not None:
            found[name] = body
    return found


EVENT_BOXES = Fact(
    name="event_boxes",
    block=None,
    about="what each event box rolls when opened, with the chance of each outcome",
    read=read_event_boxes,
)
