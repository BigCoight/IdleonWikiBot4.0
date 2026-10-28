"""The opened-box shape: what each box the inventory opens can hold.

A box is an item whose use runs code, not a table. The inventory's handler
names the box (tested against the used slot, :func:`facts.shapes.rolls.used_slot`'s
test), sets a trigger and calls one of its open functions::

    if ("Quest85" == "" + h.string(InventoryOrder[slot]))
        this._TRIGGERtext = "3rdYearAnni", this._customEvent_OpenEventBox2();

and the open function rolls the box's contents in its branch for that trigger.

**A box is read from the statements that test its own trigger**, in the order
the function holds them: the branch that rolls it, and any later statement
that overrides its outcome. The roll reader (:mod:`core.extract.rolls`) runs
them with the trigger known, so the tests settle.

**A box's counter** is the account slot its statements raise by one each time
one is opened. A test of that slot in an outcome's path reads the count *after*
the raise when the raise comes before the roll; ``counter`` records the slot
and whether it is raised before the roll; a box whose statements raise no slot
by one, or more than one, has none.

**A box's rules** are what its own branch states beyond one roll's outcomes: a
prize that replaces the roll on every Nth box (``rare``), and the formulas of a
monster it spawns (``spawned``).
"""

from __future__ import annotations

from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    account_slot,
    literal,
    matches,
    raised_by,
    strings_equal_to,
    text_of,
)
from idleonwikibot.core.extract.facts import FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.nodes import operator
from idleonwikibot.core.extract.rolls.reader import RollReader
from idleonwikibot.core.extract.rolls.tested import tested_statements
from idleonwikibot.core.logic.canonical import Canon, text
from idleonwikibot.facts.shapes.anchors import (
    Screen,
    canonical_of,
    one_screen,
    read_wanted,
)
from idleonwikibot.facts.shapes.holes import Code, HoleType, Int, Number, Text
from idleonwikibot.facts.shapes.links import read_on
from idleonwikibot.facts.shapes.rolls import INVENTORY_ORDER
from idleonwikibot.facts.shapes.values import number, rows, table, whole


@dataclass(frozen=True, eq=False)
class OpenedBoxes:
    """Every box ``screen`` opens, setting ``trigger`` and calling a method
    named from ``opens``: ``{"boxes": [{"box", "trigger", "opens_with",
    "counter", "outcomes", "rules"}]}``. Compared and hashed as itself.

    Raises:
        FactNotFound: If the screen names no box, or names an open function it
            does not define.
    """

    screen: Screen
    trigger: str
    opens: str

    def __call__(self, node: Node, source: bytes) -> Record:
        prototype = one_screen(node, source, self.screen)
        methods = _methods(prototype, source, self.opens)
        boxes = list(dict.fromkeys(_boxes(prototype, source, self.trigger, self.opens)))
        if not boxes:
            raise FactNotFound(f"{self.screen} opens no box")
        found: list[dict[str, Json]] = []
        for box, trigger, method in boxes:
            body = methods.get(method)
            if body is None:
                raise FactNotFound(f"{box} calls {method}, which {self.screen} does not define")
            statements = tested_statements(body, source, self.trigger, trigger)
            leaves = RollReader(source, {self.trigger: trigger}).leaves_of(statements)
            found.append(
                {
                    "box": box,
                    "trigger": trigger,
                    "opens_with": method,
                    "counter": _counter(statements, source, leaves),
                    "outcomes": [*leaves],
                    "rules": _rules(statements, source, self.trigger, trigger),
                }
            )
        return {"boxes": [*found]}


#: A prize that replaces the roll on every Nth box below a count, or on 1 in M
#: others, at K-1 in max(A - B x boxes opened, F), and adds to the count when
#: won: the Easter egg's Bunny Ears, the 2021 Summer Cooler's Summer Shell, the
#: Phone Box's Apple Launch Hat. Each test is one ``if`` of the branch.
NUMBER = Number()
EVERY: tuple[str, dict[str, HoleType]] = ("$_ % $every == 0", {"every": Int()})
FLAG: tuple[str, dict[str, HoleType]] = ("$flag = $below > $_", {"flag": Code(), "below": NUMBER})
ONE_IN: tuple[str, dict[str, HoleType]] = ("$flag || 1 == random.randomInt(1, $one_in)", {"flag": Code(), "one_in": NUMBER})
HITS: tuple[str, dict[str, HoleType]] = ("$hits > random.randomInt(1, max($base - $step * $_, $floor))",
        {"hits": Int(), "base": NUMBER, "step": NUMBER, "floor": NUMBER})
ADDS: tuple[str, dict[str, HoleType]] = ("$_ = $_ + $adds", {"adds": NUMBER})
PRIZE: tuple[str, dict[str, HoleType]] = ("DummyText2 = $item", {"item": Text()})

#: A spawned monster's HP or EXP from the character's level:
#: ``floor(add + mul * Lv0[0] ^ power)``, written to the monster's definition
#: by the next assignment (past one copy of a name), or written there directly
#: where the canonical tree carries the value into the assignment.
STATS = {"MonsterHPTotal": "hp", "ExpGiven": "exp"}
FORMULAS = (
    "floor($add + $mul * pow($level, $power))", "floor($mul * pow($level, $power))",
    "floor($add + pow($level, $power))", "floor(pow($level, $power))",
)


def _rules(statements: list[Node], source: bytes, field: str, trigger: str) -> dict[str, Json]:
    """The rules a box's own branch states that are not one roll's outcomes.

    Read from the branch: from the test of ``trigger`` to the next test of the
    trigger, since one statement can hold a chain of every box's branch.

    ``rare``: the replacing prize above, or None. ``spawned``: the spawned
    monster's HP and EXP formulas, ``{"hp"|"exp": {"add", "mul", "power"}}``,
    where the level read is the character's (``Lv0``); empty if it spawns none.
    """
    low, high = _branch(statements, source, field, trigger)
    inside = [
        one for statement in statements for one in canonical_of(statement).walk()
        if low <= one.start and one.end <= high
    ]
    inside.sort(key=lambda one: one.start)
    return {"rare": _rare(inside), "spawned": _spawned(inside)}


def _branch(statements: list[Node], source: bytes, field: str, trigger: str) -> tuple[int, int]:
    """The bytes from the test of ``trigger`` to the next test of the trigger,
    or all the statements where none tests it."""
    tests = sorted(
        (one for statement in statements for one in _walk(statement)
         if one.type == "binary_expression" and operator(one) == "=="
         and _text(one.child_by_field_name("right"), source) == field),
        key=lambda one: one.start_byte,
    )
    own = next((one for one in tests if _said(one.child_by_field_name("left"), source) == trigger), None)
    whole = (statements[0].start_byte, statements[-1].end_byte) if statements else (0, 0)
    if own is None:
        return whole
    after = next((one for one in tests if one.start_byte > own.start_byte), None)
    return own.start_byte, (after.start_byte if after is not None else whole[1])


def _walk(node: Node) -> list[Node]:
    found, stack = [], [node]
    while stack:
        one = stack.pop()
        found.append(one)
        stack.extend(one.children)
    return found


def _text(node: Node | None, source: bytes) -> str:
    return text_of(node, source) if node is not None else ""


def _said(node: Node | None, source: bytes) -> str | None:
    """The string a node writes, or None for anything else."""
    return str(literal(node, source)) if node is not None and node.type == "string" else None


def _first(wanted: tuple[str, dict[str, HoleType]], nodes: list[Canon]) -> dict[str, Json] | None:
    return next((found for one in nodes if (found := read_wanted(wanted, one)) is not None), None)


def _rare(inside: list[Canon]) -> dict[str, Json] | None:
    """The replacing prize: an ``if`` on every Nth box setting a flag, an ``if``
    on the flag or 1 in M, and in it an ``if`` on the hits that adds to the
    count and names the prize."""
    for every_if in (one for one in inside if one.kind == "if" and len(one.children) == 3):
        every = read_wanted(EVERY, every_if.children[0])
        flag = _first(FLAG, sorted(every_if.children[1].walk(), key=lambda one: one.start)) if every else None
        if every is None or flag is None:
            continue
        for picked_if in (one for one in inside if one.kind == "if" and one.start >= every_if.end):
            one_in = read_wanted(ONE_IN, picked_if.children[0])
            if one_in is None or one_in["flag"] != flag["flag"]:
                continue
            held = sorted(picked_if.walk(), key=lambda one: one.start)
            for hits_if in (one for one in held if one.kind == "if"):
                hits = read_wanted(HITS, hits_if.children[0])
                body = sorted(hits_if.children[1].walk(), key=lambda one: one.start) if hits else []
                adds, prize = _first(ADDS, body), _first(PRIZE, body)
                if hits is None or adds is None or prize is None:
                    continue
                return {
                    "item": prize["item"], "every": every["every"], "below": whole(flag["below"]),
                    "one_in": whole(one_in["one_in"]), "hits": number(hits["hits"]) - 1, "base": hits["base"],
                    "step": hits["step"], "floor": hits["floor"], "adds": whole(adds["adds"]),
                }
    return None


def _spawned(inside: list[Canon]) -> dict[str, Json]:
    """Each stat written to a monster's definition from a formula on the character's level."""
    spawned: dict[str, Json] = {}
    for listed in (one for one in inside if one.kind in ("seq", "block")):
        items = list(listed.children)
        for at, one in enumerate(items):
            target = one.children[0] if one.kind == "assign" and one.children else None
            if target is None or target.kind != "member" or target.label not in STATS:
                continue
            before = at - 1
            if before >= 1 and _copies_a_name(items[before]):
                before -= 1
            formula = _formula(one) or (_formula(items[before]) if before >= 0 else None)
            if formula is None:
                continue
            level, read = formula
            if "Lv0" not in level and not any("Lv0" in text(item) for item in items[max(0, before - 3):before]):
                continue
            spawned.setdefault(STATS[target.label], read)
    return spawned


def _copies_a_name(node: Canon) -> bool:
    return node.kind == "assign" and len(node.children) == 2 and all(one.kind == "name" for one in node.children)


def _formula(node: Canon) -> tuple[str, dict[str, Json]] | None:
    """The level read and ``{add, mul, power}`` of a formula, or of an assignment of one."""
    value = node.children[-1] if node.kind == "assign" and node.children else node
    holes: dict[str, HoleType] = {"add": NUMBER, "mul": NUMBER, "level": Code(), "power": NUMBER}
    for wanted in FORMULAS:
        found = read_on(wanted, value, holes)
        if found is not None:
            return str(found["level"]), {"add": found.get("add", 0.0), "mul": found.get("mul", 1.0),
                                         "power": found["power"]}
    return None


def _counter(
    statements: list[Node], source: bytes, leaves: list[dict[str, Json]]
) -> dict[str, Json] | None:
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
        number(table(span["draw"])["at"])
        for leaf in leaves
        for span in rows(leaf.get("ranges", []))
        if isinstance(span.get("draw"), dict) and "at" in table(span["draw"])
    ]
    slot, at = next(iter(raised.items()))
    return {"slot": slot, "before_roll": not draws or at < min(draws)}


def _boxes(prototype: Node, source: bytes, field: str, opens: str) -> list[tuple[str, str, str]]:
    """Each ``(box item, trigger, open function)`` the inventory dispatches.

    The handler dispatches as an ``if`` chain, as a chain of conditionals, and
    -- for the last box of a chain -- as ``"CardPack7"==item && (trigger, open)``;
    they do not list the same boxes, and all three are read.
    """
    dispatches = matches(
        prototype,
        "((if_statement condition: (parenthesized_expression (binary_expression"
        " left: (string (string_fragment) @box) right: (_) @slot)) consequence: (_) @then))",
    ) + matches(
        prototype,
        "((ternary_expression condition: (binary_expression"
        " left: (string (string_fragment) @box) right: (_) @slot) consequence: (_) @then))",
    ) + matches(
        prototype,
        "((binary_expression left: (binary_expression left: (string (string_fragment) @box)"
        ' right: (_) @slot) operator: "&&" right: (_) @then))',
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
            f' (#eq? @field "{field.split(".")[-1]}"))',
        )
        calls = matches(
            then,
            "((call_expression function: (member_expression object: (this)"
            " property: (property_identifier) @method)))",
        )
        calls = [one for one in calls if text_of(one["method"], source).startswith(opens)]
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


def _methods(prototype: Node, source: bytes, opens: str) -> dict[str, Node]:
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
        if name.startswith(opens) and body is not None:
            found[name] = body
    return found
