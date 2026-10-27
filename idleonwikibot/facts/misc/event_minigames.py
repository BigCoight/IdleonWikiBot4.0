"""The event screen: its minigame, the minigame's prizes and odds, and the shop lineup.

All of it is in one behaviour, ``scripts.ActorEvents_670``. Its ``init`` builds
the actor's ``_GenINFO`` by ``push`` from an empty list, so an entry's index is
its push's position, and three of them are the event's:

- ``[38]``, the shop's lineup (``"10 7 53 30 …".split(" ")``), the
  ``NinjaInfo[39]`` upgrades on sale, four to a page;
- ``[213]``, the minigame on offer (0 to 4);
- ``[242]``, the odds the screen shows for the minigame's prizes
  (``"1.318%,2.561%,…"``). A build without it wrote the odds as a draw-time
  literal (``this._DT1="1.108%,…"``) instead; that form is read where the push
  is absent.

**The wheel** draws no odds string before the selector existed: it lands by a
chain of angle tests, read as its slices (``wheel``).

**An index is proved by use**: each is read back, by the same index, in the same
behaviour. An entry this cannot prove is refused.

**A prize chain** is a chain of tests on the minigame's score -- conditionals,
or an ``if``/``else`` chain, or the one running into the other -- each arm naming
its row on the prize card (``this._DN4 = n``, absent on the wheel, whose arms
test the slot it landed on) and paying out: account slots
raised (``OptionsListAccount[310] += 10``), items given, a cooking ribbon. A
ribbon is given in one of two forms: the action
(``_customBlock_ActionBlock("GiveCookRibbon","none",16,0)``), or, in 1.04, the
ribbon's number set into ``DummyNumber2`` by an arm whose loop places it on the
``Ribbon`` shelf. Each
chain is tied to the minigame it pays for by the code: the selector test
around it (``1 == this._GenINFO[213]``), or, where it is reached by a trigger
letter (``"l" == this._TRIGGEREDtext``), the selector tests around the code that
sets that letter.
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
    text_of,
    unwrapped,
)
from idleonwikibot.core.extract.errors import UnknownIdentifier, UnsupportedConstruct
from idleonwikibot.core.extract.evaluate import Evaluator
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models._core.base import Model

#: The event screen's behaviour.
SCREEN = "scripts.ActorEvents_670"

#: The entries of its ``_GenINFO`` this reads, by push position.
LINEUP, SELECTOR, ODDS = 38, 213, 242

#: The row of the prize card an arm highlights.
ROW = "_DN4"

#: The account slot holding the Event Points the shop
#: spends (a purchase subtracts the upgrade's `NinjaInfo[39]` price from it).
#: Every prize arm raises it, so an arm that does is a prize arm even where it
#: highlights no row (the wheel).
EVENT_POINTS = 310

#: The call that hands an item over, and the action that gives a ribbon.
GIVE, ACTION, RIBBON = "_customBlock_GiveItem", "_customBlock_ActionBlock", "GiveCookRibbon"


def read_event_screen(root: Node, source: bytes) -> Record:
    """The lineup, the minigame, its odds, and every prize chain.

    Raises:
        FactNotFound: If the behaviour or its ``init`` is not there, or an
            entry read is not proved by a read of the same index.
    """
    prototype = behaviour_prototype(root, source, SCREEN)
    init = _method(prototype, source, "init")
    pushes = _pushed(init, source)
    reads = _scratch_reads(prototype, source)
    record: dict[str, Any] = {}
    for name, index in (("lineup", LINEUP), ("selector", SELECTOR), ("odds", ODDS)):
        if index >= len(pushes):
            continue
        if index not in reads:
            raise FactNotFound(f"{SCREEN} pushes _GenINFO[{index}] and never reads it")
        record[name] = _constant(pushes[index], source)
    if isinstance(record.get("lineup"), list):
        record["lineup"] = [int(one) for one in record["lineup"]]
    if isinstance(record.get("odds"), str):
        record["odds"] = record["odds"].split(",")
    elif "odds" not in record:
        record["odds"] = _drawn_odds(prototype, source)
    record["chains"] = _chains(prototype, source)
    wheel = _wheel(prototype, source)
    if wheel is not None:
        record["wheel"] = wheel
    return record


def _method(prototype: Node, source: bytes, name: str) -> Node:
    for pair in prototype.named_children:
        key = pair.child_by_field_name("key")
        value = pair.child_by_field_name("value")
        if key is not None and value is not None and text_of(key, source) == name:
            return value
    raise FactNotFound(f"{SCREEN} has no {name}")


def _pushed(init: Node, source: bytes) -> list[Node]:
    """The values ``init`` pushes onto ``this._GenINFO``, in order, after it empties it.

    Pushes inside a function ``init`` defines run later, not in this order, and
    are not counted.
    """
    resets = matches(
        init,
        "((assignment_expression left: (member_expression object: (this)"
        ' property: (property_identifier) @p) right: (array) @empty) (#eq? @p "_GenINFO"))',
    )
    if len(resets) != 1:
        raise FactNotFound(f"{SCREEN}.init empties _GenINFO {len(resets)} times, not once")
    start = resets[0]["empty"].start_byte
    pushes = matches(
        init,
        "((call_expression function: (member_expression object: (member_expression"
        " object: (this) property: (property_identifier) @p) property:"
        " (property_identifier) @m) arguments: (arguments (_) @value)) @call"
        ' (#eq? @p "_GenINFO") (#eq? @m "push"))',
    )
    found = [
        one
        for one in pushes
        if one["call"].start_byte > start and not _in_nested_function(one["call"], init)
    ]
    return [one["value"] for one in sorted(found, key=lambda one: one["call"].start_byte)]


def _in_nested_function(node: Node, outer: Node) -> bool:
    parent = node.parent
    while parent is not None and parent != outer:
        if parent.type in ("function_expression", "arrow_function", "function_declaration"):
            return True
        parent = parent.parent
    return False


def _scratch_reads(prototype: Node, source: bytes) -> set[int]:
    """Every ``_GenINFO`` index the behaviour reads, on ``this`` or an alias of it."""
    found = matches(
        prototype,
        "((subscript_expression object: (member_expression property:"
        ' (property_identifier) @p) index: (number) @at) (#eq? @p "_GenINFO"))',
    )
    return {int(literal(one["at"], source)) for one in found}


def _constant(node: Node, source: bytes) -> Any:
    try:
        return Evaluator().evaluate(node)
    except (UnsupportedConstruct, UnknownIdentifier) as error:
        raise FactNotFound(f"`{text_of(node, source)[:60]}` is not a constant") from error


def _drawn_odds(prototype: Node, source: bytes) -> list[str] | None:
    """The odds a build wrote at draw time, ``this._DT1 = "1.108%,…"``, if it did."""
    found = matches(
        prototype,
        "((assignment_expression left: (member_expression object: (this) property:"
        ' (property_identifier) @p) right: (string) @odds) (#eq? @p "_DT1"))',
    )
    texts = {
        str(literal(one["odds"], source))
        for one in found
        if "%," in str(literal(one["odds"], source))
    }
    if len(texts) > 1:
        raise FactNotFound(f"{SCREEN} draws {len(texts)} odds strings")
    return texts.pop().split(",") if texts else None


# ----------------------------------------------------------------------
# The wheel


#: The wheel's resting angle, in degrees from 0 to 360, and the slice it lands on.
ANGLE, LANDED = "_DN1", "_DN2"

#: A full turn of the wheel.
TURN = 360


def _wheel(prototype: Node, source: bytes) -> dict[str, Any] | None:
    """The wheel's slices, from the code that reads where it stopped; None if it has none.

    The wheel draws no odds. It turns to a resting angle and a chain of tests on
    it names the prize slot it stopped in -- ``this._DN2 = 2.5 >= this._DN1 ? 1 :
    40.3 >= this._DN1 ? 2 : … : 5`` -- which is written to the ``_GenINFO`` entry
    the prize chain tests (``this._GenINFO[146] = this._DN2``). Each slice is
    ``[upper bound, slot]``, ascending; a slot can own several slices. **The
    slices are the odds only if the resting angle is uniform**, which the caller
    is told by the angle's own source being the spin; this records the chain.

    Raises:
        FactNotFound: Two different chains, a chain whose bounds do not rise to
            a full turn, or a chain whose slot is never written to ``_GenINFO``.
    """
    found = matches(
        prototype,
        "((assignment_expression left: (member_expression object: (this) property:"
        ' (property_identifier) @p) right: (ternary_expression) @chain) (#eq? @p "'
        + LANDED
        + '"))',
    )
    wheels: dict[str, dict[str, Any]] = {}
    for one in found:
        slices = _slices(one["chain"], source)
        if slices is None:
            continue
        bounds = [upper for upper, _slot in slices]
        if bounds != sorted(bounds) or bounds[-1] != TURN:
            raise FactNotFound(f"{SCREEN}'s wheel slices do not rise to {TURN}: {bounds}")
        wheels[text_of(one["chain"], source)] = {
            "slot": _landed_in(one["chain"], source),
            "slices": slices,
        }
    if not wheels:
        return None
    if len(wheels) > 1:
        raise FactNotFound(f"{SCREEN} lands its wheel by {len(wheels)} different chains")
    return next(iter(wheels.values()))


def _landed_in(chain: Node, source: bytes) -> int:
    """The ``_GenINFO`` entry the chain's slot is written to: the first write after it.

    ``_DN2`` is a scratch variable the behaviour writes everywhere, and the
    chain can sit inside a long ``if`` condition whose statement writes it again
    further on, so only the first write that follows the chain in its statement
    is the wheel's (``this._GenINFO[146] = this._DN2``, read back by the prize
    chain's tests).

    Raises:
        FactNotFound: If that statement writes it to no entry.
    """
    statement: Node | None = chain
    while statement is not None and statement.type != "expression_statement":
        statement = statement.parent
    if statement is None:
        raise FactNotFound(f"{SCREEN}'s wheel chain is not in a statement")
    written = sorted(
        (one["set"].start_byte, int(literal(one["at"], source)))
        for one in matches(
            statement,
            "((assignment_expression left: (subscript_expression object: (member_expression"
            " property: (property_identifier) @p) index: (number) @at) right:"
            " (member_expression object: (this) property: (property_identifier) @v)) @set"
            ' (#eq? @p "_GenINFO") (#eq? @v "' + LANDED + '"))',
        )
        if one["set"].start_byte > chain.end_byte
    )
    if not written:
        raise FactNotFound(f"{SCREEN} writes its wheel's slot to no _GenINFO entry")
    return written[0][1]


def _slices(chain: Node, source: bytes) -> list[list[float | int]] | None:
    """``[[upper, slot], …]`` for a chain testing ``N >= this._DN1``; None for any other."""
    out: list[list[float | int]] = []
    node = unwrapped(chain)
    while node.type == "ternary_expression":
        condition = node.child_by_field_name("condition")
        consequence = node.child_by_field_name("consequence")
        alternative = node.child_by_field_name("alternative")
        if condition is None or consequence is None or alternative is None:
            return None
        test = unwrapped(condition)
        left = test.child_by_field_name("left")
        right = test.child_by_field_name("right")
        operator = test.child_by_field_name("operator")
        if (
            test.type != "binary_expression"
            or operator is None
            or text_of(operator, source) != ">="
            or left is None
            or right is None
            or left.type != "number"
            or text_of(right, source) != f"this.{ANGLE}"
            or unwrapped(consequence).type != "number"
        ):
            return None
        out.append([float(literal(left, source)), int(literal(unwrapped(consequence), source))])
        node = unwrapped(alternative)
    return out if len(out) > 1 else None


# ----------------------------------------------------------------------
# Prize chains


def _chains(prototype: Node, source: bytes) -> list[dict[str, Any]]:
    rows = matches(
        prototype,
        "((assignment_expression left: (member_expression property:"
        ' (property_identifier) @p) right: (number)) @set (#eq? @p "' + ROW + '"))',
    )
    points = [
        {"set": one["set"]}
        for one in matches(
            prototype,
            "((assignment_expression left: (subscript_expression index: (number) @at)) @set"
            ' (#eq? @at "' + str(EVENT_POINTS) + '"))',
        )
        if account_slot(one["set"].child_by_field_name("left") or one["set"], source) == EVENT_POINTS
    ]
    tops: dict[int, Node] = {}
    for row in [*rows, *points]:
        arm = _arm_of(row["set"])
        if arm is None:
            continue
        tops[_top(arm).start_byte] = _top(arm)
    triggers = _trigger_selectors(prototype, source)
    found: list[dict[str, Any]] = []
    for top in sorted(tops.values(), key=lambda one: one.start_byte):
        tiers = _tiers(top, source)
        if len(tiers) < 2 or not any(
            tier["slots"] or tier["items"] or tier["ribbons"] for tier in tiers
        ):
            # A chain that pays nothing highlights rows for something else.
            continue
        selector, letter = _enclosing(top, source)
        if selector is None and letter is not None:
            selector = triggers.get(letter)
        found.append(
            {
                "method": _method_name(top, prototype, source),
                "selector": selector,
                "trigger": letter,
                "tiers": tiers,
            }
        )
    return found


#: What sits between an arm's test and the statements it runs: a sequence the
#: minifier folded them into, a block, and a loop whose initializer took them.
WRAPPERS = ("sequence_expression", "parenthesized_expression", "expression_statement", "statement_block")


def _arm_of(assignment: Node) -> Node | None:
    """The conditional or ``if`` whose arm holds ``assignment``, directly in its statements."""
    node = assignment
    while node.parent is not None and (
        node.parent.type in WRAPPERS
        or (node.parent.type == "for_statement" and node.parent.child_by_field_name("initializer") == node)
    ):
        node = node.parent
    parent = node.parent
    if parent is not None and parent.type == "else_clause":
        return parent.parent if parent.parent is not None and parent.parent.type == "if_statement" else None
    if parent is not None and parent.type in ("ternary_expression", "if_statement"):
        if parent.child_by_field_name("consequence") == node:
            return parent
        if parent.child_by_field_name("alternative") == node:
            return parent
    return None


def _top(arm: Node) -> Node:
    """The first test of the chain ``arm`` is in: up through each ``else``."""
    top = arm
    while top.parent is not None:
        parent = top.parent
        if parent.type == "ternary_expression" and parent.child_by_field_name("alternative") == top:
            top = parent
            continue
        holder = parent
        if holder.type in ("expression_statement", "parenthesized_expression") and holder.parent is not None:
            holder = holder.parent
        if holder.type == "else_clause" and holder.parent is not None and holder.parent.type == "if_statement":
            top = holder.parent
            continue
        break
    return top


def _tiers(top: Node, source: bytes) -> list[dict[str, Any]]:
    """Each arm of a chain: its test, row and payout, the last with no test."""
    tiers: list[dict[str, Any]] = []
    node: Node | None = top
    while node is not None and node.type in ("ternary_expression", "if_statement"):
        condition = node.child_by_field_name("condition")
        consequence = node.child_by_field_name("consequence")
        alternative = node.child_by_field_name("alternative")
        if condition is None or consequence is None:
            break
        tiers.append({"test": text_of(unwrapped(condition), source), **_payout(consequence, source)})
        if alternative is not None and alternative.type == "else_clause":
            alternative = alternative.named_children[0] if alternative.named_children else None
        while alternative is not None and alternative.type == "expression_statement" and alternative.named_children:
            alternative = alternative.named_children[0]
        node = unwrapped(alternative) if alternative is not None else None
    if node is not None and tiers:
        tiers.append({"test": None, **_payout(node, source)})
    return [
        tier
        for tier in tiers
        if tier.get("row") is not None or tier["slots"] or tier["items"] or tier["ribbons"]
    ]


def _payout(arm: Node, source: bytes) -> dict[str, Any]:
    """What one arm pays: its row, slots raised, items and ribbons given."""
    payout: dict[str, Any] = {"row": None, "slots": {}, "items": [], "ribbons": [], "computed": []}
    stack = [arm]
    while stack:
        node = stack.pop()
        if (
            node.type == "ternary_expression"
            and node != arm
            and node.child_by_field_name("condition") is not None
            and _sets_row(node, source)
        ):
            # A nested chain is another tier's, not this arm's.
            continue
        if node.type == "assignment_expression":
            _assignment(node, source, payout)
            _shelved(node, arm, source, payout)
        elif node.type == "call_expression":
            _call(node, source, payout)
        stack.extend(reversed(node.named_children))
    return payout


def _sets_row(node: Node, source: bytes) -> bool:
    return bool(
        matches(
            node,
            "((assignment_expression left: (member_expression property:"
            ' (property_identifier) @p)) (#eq? @p "' + ROW + '"))',
        )
    )


def _assignment(node: Node, source: bytes, payout: dict[str, Any]) -> None:
    left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
    if left is None or right is None:
        return
    field = left.child_by_field_name("property")
    if field is not None and text_of(field, source) == ROW and unwrapped(right).type == "number":
        if payout["row"] is None:
            payout["row"] = literal(right, source)
        return
    slot = account_slot(left, source)
    if slot is None:
        return
    added = raised_by(right, slot, source)
    if added is None:
        payout["computed"].append(text_of(node, source))
    else:
        payout["slots"][str(slot)] = payout["slots"].get(str(slot), 0) + added


#: The attribute the 1.04 form sets a ribbon's number into, and the shelf its
#: loop places it on.
SHELVED, SHELF = "DummyNumber2", "Ribbon"


def _shelved(node: Node, arm: Node, source: bytes, payout: dict[str, Any]) -> None:
    """A ribbon given the 1.04 way: ``DummyNumber2 = n`` in an arm that places it on the shelf."""
    left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
    field = left.child_by_field_name("property") if left is not None else None
    if field is None or right is None or text_of(field, source) != SHELVED or unwrapped(right).type != "number":
        return
    shelf = matches(arm, f'((string (string_fragment) @s) (#eq? @s "{SHELF}"))')
    if shelf:
        payout["ribbons"].append(literal(right, source))


def _call(node: Node, source: bytes, payout: dict[str, Any]) -> None:
    callee = node.child_by_field_name("function")
    arguments = node.child_by_field_name("arguments")
    if callee is None or arguments is None:
        return
    name = text_of(callee, source)
    values = arguments.named_children
    if name.endswith(GIVE) and len(values) >= 2:
        item, count = unwrapped(values[0]), unwrapped(values[1])
        if item.type == "string" and count.type == "number":
            payout["items"].append([literal(item, source), literal(count, source)])
        else:
            payout["computed"].append(text_of(node, source))
    elif name.endswith(ACTION) and values and unwrapped(values[0]).type == "string":
        if literal(values[0], source) == RIBBON and len(values) >= 3:
            ribbon = unwrapped(values[2])
            if ribbon.type == "number":
                payout["ribbons"].append(literal(ribbon, source))


def _enclosing(node: Node, source: bytes) -> tuple[int | None, str | None]:
    """The selector value and the trigger letter that guard ``node``.

    A guard is the test of an ``if`` or conditional whose consequence holds
    ``node``, or the left of an ``&&`` whose right holds it. **A test merely
    beside it is not one**: the minifier folds whole statements into a
    condition, so a chain can sit inside a condition that tests other things.
    """
    selector: int | None = None
    letter: str | None = None
    current = node
    while current.parent is not None and (selector is None or letter is None):
        parent = current.parent
        tests: list[Node] = []
        if parent.type in ("if_statement", "ternary_expression"):
            condition = parent.child_by_field_name("condition")
            if condition is not None and parent.child_by_field_name("consequence") == current:
                tests.append(_last_test(condition))
        if parent.type == "binary_expression" and parent.child_by_field_name("right") == current:
            operator = parent.child_by_field_name("operator")
            left = parent.child_by_field_name("left")
            if operator is not None and text_of(operator, source) == "&&" and left is not None:
                tests.append(left)
        for test in tests:
            found_selector, found_letter = _tested(test, source)
            selector = selector if selector is not None else found_selector
            letter = letter if letter is not None else found_letter
        current = parent
    return selector, letter


def _last_test(condition: Node) -> Node:
    """A condition's test: the last element of one the minifier folded statements into."""
    node = unwrapped(condition)
    while node.type == "sequence_expression" and node.named_children:
        node = unwrapped(node.named_children[-1])
    return node


def _tested(test: Node, source: bytes) -> tuple[int | None, str | None]:
    selectors = matches(
        test,
        "((binary_expression left: (number) @n right: (subscript_expression object:"
        " (member_expression property: (property_identifier) @p) index: (number) @at))"
        ' (#eq? @p "_GenINFO") (#eq? @at "' + str(SELECTOR) + '"))',
    )
    letters = matches(
        test,
        "((binary_expression left: (string (string_fragment) @s) right: (member_expression"
        ' property: (property_identifier) @p)) (#eq? @p "_TRIGGEREDtext"))',
    )
    selector = int(literal(selectors[0]["n"], source)) if len(selectors) == 1 else None
    letter = text_of(letters[0]["s"], source) if len(letters) == 1 else None
    return selector, letter


def _trigger_selectors(prototype: Node, source: bytes) -> dict[str, int]:
    """For each trigger letter, the one selector value that guards setting it.

    A letter set by the handler of another letter inherits that letter's
    selector: ``"l"`` is set in the handler for ``"DealCard"``, which is set
    under ``4 == this._GenINFO[213]``. A letter whose settings disagree has none.
    """
    sets = matches(
        prototype,
        "((assignment_expression left: (member_expression property: (property_identifier) @p)"
        ' right: (string (string_fragment) @s)) @set (#eq? @p "_TRIGGEREDtext"))',
    )
    direct: dict[str, set[int]] = {}
    inherits: dict[str, set[str]] = {}
    for one in sets:
        selector, letter = _enclosing(one["set"], source)
        name = text_of(one["s"], source)
        if selector is not None:
            direct.setdefault(name, set()).add(selector)
        elif letter is not None and letter != name:
            inherits.setdefault(name, set()).add(letter)
    changed = True
    while changed:
        changed = False
        for name, parents in inherits.items():
            for parent in parents:
                before = len(direct.get(name, set()))
                direct.setdefault(name, set()).update(direct.get(parent, set()))
                changed = changed or len(direct[name]) != before
    return {letter: next(iter(values)) for letter, values in direct.items() if len(values) == 1}


def _method_name(node: Node, prototype: Node, source: bytes) -> str:
    current: Node | None = node
    while current is not None and current.parent is not None and current.parent != prototype:
        current = current.parent
    key = current.child_by_field_name("key") if current is not None else None
    return text_of(key, source) if key is not None else "?"


class Tier(Model):
    """One of ``Chain.tiers``."""

    test: str | None
    row: int | None
    slots: dict[str, float]
    items: list[list[int | float | str]]
    ribbons: list[int]
    computed: list[str]


class Chain(Model):
    """One of ``EventScreenRecord.chains``."""

    method: str
    #: None in a build whose screen offers the wheel alone.
    selector: int | None
    trigger: str | None
    tiers: list[Tier]


class Wheel(Model):
    """``EventScreenRecord.wheel``."""

    slot: int
    slices: list[list[int | float]]


class EventScreenRecord(Model):
    """The ``event_screen`` record."""

    lineup: list[int]
    #: None, as the odds, in a build whose screen offers the wheel alone (``wheel``).
    selector: int | None = None
    odds: list[str] | None = None
    chains: list[Chain]
    wheel: Wheel | None = None


EVENT_SCREEN = Fact(
    name="event_screen",
    at=WHOLE_FILE,
    about="the event screen's shop lineup, minigame, odds and prize chains",
    read=read_event_screen,
    gives=EventScreenRecord,
)
