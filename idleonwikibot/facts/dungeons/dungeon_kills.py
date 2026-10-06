"""Which dungeon a kill is in, and what it drops there, from the kill function.

`_customBlock_dungeonKill` splits on the dungeon the party is in::

    1 == p._customBlock_Dungon() ? ( "frogG" == e._MonsterType ? DropSomething("DungeonA1", ...) : ... )
    : 3 == p._customBlock_Dungon() ? ( "flake" == e._MonsterType || ... ) : ...

**A dungeon is the monsters its branch tests and the items its branch drops.**
Each test of the dungeon number guards the statement it selects -- the
consequence of its ``if`` or conditional, or the rest of its ``&&`` chain -- and
inside that statement every string compared with a monster's type is one of the
dungeon's monsters, and every literal first argument of ``DropSomething`` one
of its drops. What the function drops outside every dungeon test belongs to all
of them and is not here.

The dungeon number is the game's own (`Dungon()` answers 1, 2 or 3); what the
wiki calls each dungeon is not the bundle's to say.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import literal, text_of, unwrapped
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.facts.world7.table_rules import function_body
from idleonwikibot.models.base import Model

#: The kill function's block name.
KILL = "dungeonKill"

#: The block that answers which dungeon the party is in.
WHICH = "_customBlock_Dungon"

#: The block that drops an item, its first argument the item's id.
DROP = "_customBlock_DropSomething"

#: The field a monster's type is read from.
TYPE = "._MonsterType"


def read_dungeon_kills(root: Node, source: bytes) -> Record:
    """``{"dungeons": [{"dungeon", "monsters", "items"}]}``, one entry per dungeon.

    Raises:
        FactNotFound: If the kill function tests no dungeon number.
    """
    body = function_body(root, source, KILL)
    found: dict[int, dict[str, list[str]]] = {}
    for test, number in _dungeon_tests(body, source):
        guarded = _guarded(test, source)
        if guarded is None:
            continue
        held = found.setdefault(number, {"monsters": [], "items": []})
        for monster in _monsters(guarded, source):
            if monster not in held["monsters"]:
                held["monsters"].append(monster)
        for item in _drops(guarded, source):
            if item not in held["items"]:
                held["items"].append(item)
    if not found:
        raise FactNotFound(f"_customBlock_{KILL} tests no dungeon number")
    return {
        "dungeons": [
            {"dungeon": number, **held} for number, held in sorted(found.items())
        ]
    }


def _walk(node: Node) -> list[Node]:
    """Every node under ``node``, ``node`` first, in source order."""
    out: list[Node] = []
    stack = [node]
    while stack:
        one = stack.pop()
        out.append(one)
        stack.extend(reversed(one.named_children))
    return out


def _dungeon_tests(body: Node, source: bytes) -> list[tuple[Node, int]]:
    """Each ``N == <...>._customBlock_Dungon()`` in ``body``, with its ``N``."""
    tests: list[tuple[Node, int]] = []
    for node in _walk(body):
        if node.type != "binary_expression":
            continue
        operator = node.child_by_field_name("operator")
        left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
        if operator is None or text_of(operator, source) != "==" or left is None or right is None:
            continue
        number, call = unwrapped(left), unwrapped(right)
        if number.type != "number" or call.type != "call_expression":
            continue
        function = call.child_by_field_name("function")
        if function is None or not text_of(function, source).endswith(WHICH):
            continue
        value = literal(number, source)
        if isinstance(value, (int, float)):
            tests.append((node, int(value)))
    return tests


def _guarded(test: Node, source: bytes) -> Node | None:
    """The statement a dungeon test selects: its consequence, or its ``&&`` chain.

    The test may sit inside its condition: in brackets, on the right of an
    ``&&``, or as the last element of a condition the minifier folded
    statements into (``if (a = b, 1 == Dungon())``).
    """
    node = test
    while node.parent is not None and (
        node.parent.type == "parenthesized_expression"
        or (node.parent.type == "sequence_expression" and node.parent.named_children[-1] == node)
        or (_operator(node.parent, source) == "&&" and node.parent.child_by_field_name("right") == node)
    ):
        node = node.parent
    owner = node.parent
    if owner is None:
        return None
    if owner.type in ("if_statement", "ternary_expression"):
        condition = owner.child_by_field_name("condition")
        if condition is not None and condition.start_byte <= node.start_byte <= condition.end_byte:
            return owner.child_by_field_name("consequence")
        return None
    if owner.type == "binary_expression" and owner.child_by_field_name("left") == node:
        return owner.child_by_field_name("right")
    return None


def _operator(node: Node, source: bytes) -> str:
    """A binary expression's operator, or '' for any other node."""
    operator = node.child_by_field_name("operator") if node.type == "binary_expression" else None
    return text_of(operator, source) if operator is not None else ""


def _monsters(node: Node, source: bytes) -> list[str]:
    """The strings compared with a monster's type anywhere under ``node``."""
    out: list[str] = []
    for one in _walk(node):
        if one.type != "binary_expression":
            continue
        operator = one.child_by_field_name("operator")
        left, right = one.child_by_field_name("left"), one.child_by_field_name("right")
        if operator is None or text_of(operator, source) != "==" or left is None or right is None:
            continue
        for value, other in ((left, right), (right, left)):
            value = unwrapped(value)
            if value.type == "string" and text_of(other, source).endswith(TYPE):
                text = literal(value, source)
                if isinstance(text, str) and text not in out:
                    out.append(text)
    return out


def _drops(node: Node, source: bytes) -> list[str]:
    """The literal first arguments of ``DropSomething`` anywhere under ``node``."""
    out: list[str] = []
    for one in _walk(node):
        if one.type != "call_expression":
            continue
        function = one.child_by_field_name("function")
        arguments = one.child_by_field_name("arguments")
        if function is None or arguments is None or not text_of(function, source).endswith(DROP):
            continue
        first = arguments.named_children[0] if arguments.named_children else None
        if first is not None and unwrapped(first).type == "string":
            text = literal(unwrapped(first), source)
            if isinstance(text, str) and text not in out:
                out.append(text)
    return out


class Dungeon(Model):
    """One of ``DungeonKillsRecord.dungeons``."""

    dungeon: int
    monsters: list[str]
    items: list[str]


class DungeonKillsRecord(Model):
    """The ``dungeon_kills`` record."""

    dungeons: list[Dungeon]


DUNGEON_KILLS = Fact(
    name="dungeon_kills",
    at=WHOLE_FILE,
    about="which dungeon's monsters a kill tests and what each dungeon's kills drop",
    read=read_dungeon_kills,
    gives=DungeonKillsRecord,
)
