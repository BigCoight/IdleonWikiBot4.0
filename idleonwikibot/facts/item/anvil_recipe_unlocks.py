"""Where the game's code unlocks an anvil recipe, beyond the drop tables and task unlocks.

A recipe is unlocked while ``AnvilCraftStatus[tab][recipe]`` is not -1. The code
sets it two ways this reads:

- **A dropped recipe**: ``_customBlock_DropSomething("SmithingRecipes<tab>", 0,
  <recipe>, ...)``, its third argument the recipe (a literal, or
  ``Math.round(a + s + Math.floor(s / 3))`` over a loop ``for (...; n > s;)``).
  What gives it is the condition before the call: a quest (``"NPC" == e && q ==
  t``), a monster killed (``"<monster>" == ..._MonsterType``), or an item used
  (``"<item>" == ...InventoryOrder[...] ? 1 == randomInt(1, n)``).
- **A Merit Shop purchase**: the task screen's chain ``k == Tasks[2][world][shop
  item] ? AnvilCraftStatus[tab][recipe] = 0 : ...``, the k-th purchase of the
  world's recipe item unlocking that recipe.
- **An Equinox dream**: ``-1 == WeeklyBoss.d_<n> && (AnvilCraftStatus[tab][recipe]
  = 0)``, where ``d_<n>`` is the cloud task whose completion the screen records,
  dream ``n + 1``.
- **The start of a tab**: the loader's ``<tab> == this._DummyNumber ? <condition on
  d> ? push(Math.max(0, ...))`` for tabs 1 to 3, and for a later tab the block that
  opens it (``<n> > AnvilCraftStatus.length ? push([]) : AnvilCraftStatus[tab] =
  []``), its ``AnvilCraftStatus[tab][recipe] = 0`` and ``for(...; n > i;) ...
  [tab][b + i] = 0``.
- **Crafting the recipe before it**: the anvil's ``<tab> == _ItemToCraftID[0] &&
  ... "Tutorial" ... && (<crafted> == _ItemToCraftID[1] && (AnvilCraftStatus[tab][recipe]
  = Math.max(0, ...), ...), ...)``, outside the tutorial.
- **An achievement**: the achievement chain's ``<n> == e ? AnvilCraftStatus[tab][recipe]
  = 2``, ``n`` the achievement's row in ``RegAchieves``.
- **A map entered**: a scene's ``init`` setting ``AnvilCraftStatus[tab][recipe] = 0``,
  the scene ``scripts.SceneEvents_<id>``.

Each is found from a name or string its code holds and read on the syntax tree;
a giver is the condition that ends last in the code before its drop.
"""

from __future__ import annotations

import math
from collections.abc import Iterator
from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import literal, unwrapped
from idleonwikibot.core.extract.code_reads import text_or_blank
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.facts.shapes.anchors import Literal, Name, canonical_of, occurrences
from idleonwikibot.facts.shapes.holes import Code, Int
from idleonwikibot.facts.shapes.links import read_on
from idleonwikibot.models._core.base import Model

#: The attribute a recipe's state is kept in.
STATUS = "AnvilCraftStatus"
#: A recipe computed in a loop: ``Math.round(base + s + Math.floor(s / 3))``.
COMPUTED = ("round($base + $s + floor($s / 3))", {"base": Int(0, 10**6), "s": Code()})
#: How far before a call its condition is looked for.
REACH = 700
#: How far after a loop's head its recipe drop may be.
LOOP_REACH = 120
#: How far before a Merit Shop chain its world's test is looked for.
WORLD_REACH = 6000
#: How far before a method its class's name is looked for.
OWNER_REACH = 200_000
#: Past the last recipe any tab has.
RECIPES = 200
MERIT_TEST: tuple[str, dict[str, Any]] = ("$_ == Tasks[2][$_][$_]", {})



def _operator(node: Node | None) -> str:
    found = node.child_by_field_name("operator") if node is not None and node.type == "binary_expression" else None
    return found.type if found is not None else ""


def _whole(node: Node | None, source: bytes) -> int | None:
    said = text_or_blank(node, source)
    return int(said) if node is not None and node.type == "number" and said.isdigit() else None


def _word(said: str) -> bool:
    return bool(said) and all(char.isalnum() or char == "_" for char in said)


def _arguments(call: Node | None) -> list[Node]:
    arguments = call.child_by_field_name("arguments") if call is not None and call.type == "call_expression" else None
    return list(arguments.named_children) if arguments is not None else []


def _status(node: Node | None, source: bytes) -> bool:
    """Whether ``node`` is ``a.engine.getGameAttribute("AnvilCraftStatus")``."""
    given = _arguments(node)
    return node is not None and text_or_blank(node.child_by_field_name("function"), source) == "a.engine.getGameAttribute" \
        and len(given) == 1 and given[0].type == "string" and literal(given[0], source) == STATUS


def _cell(node: Node | None, source: bytes) -> tuple[int, int] | None:
    """``(tab, recipe)`` of ``AnvilCraftStatus[tab][recipe]``, both written as whole numbers."""
    if node is None or node.type != "subscript_expression":
        return None
    row = node.child_by_field_name("object")
    if row is None or row.type != "subscript_expression" or not _status(row.child_by_field_name("object"), source):
        return None
    tab, recipe = _whole(row.child_by_field_name("index"), source), _whole(node.child_by_field_name("index"), source)
    return (tab, recipe) if tab is not None and recipe is not None else None


def _set(node: Node, source: bytes, value: str) -> tuple[int, int] | None:
    """``(tab, recipe)`` of ``AnvilCraftStatus[tab][recipe] = value``."""
    if node.type != "assignment_expression" or text_or_blank(node.child_by_field_name("right"), source) != value:
        return None
    return _cell(node.child_by_field_name("left"), source)


def _walk(node: Node, low: int = 0, high: int | None = None) -> Iterator[Node]:
    """Every node under ``node`` that overlaps ``[low, high)``, in the code's order."""
    stack = [node]
    while stack:
        one = stack.pop()
        if one.end_byte <= low or (high is not None and one.start_byte >= high):
            continue
        yield one
        stack.extend(reversed(one.children))


def _covering(root: Node, low: int, high: int) -> Node:
    node = root.descendant_for_byte_range(low, high)
    return node if node is not None else root


def _sets(root: Node, source: bytes, value: str) -> list[tuple[Node, tuple[int, int]]]:
    """Each ``AnvilCraftStatus[tab][recipe] = value``, in the code's order."""
    found = []
    for one in occurrences(root, source, Literal(STATUS)):
        cell = one.parent.parent.parent.parent if one.parent is not None and one.parent.parent is not None \
            and one.parent.parent.parent is not None else None
        assigned = cell.parent if cell is not None else None
        if assigned is not None and assigned.child_by_field_name("left") == cell:
            read = _set(assigned, source, value)
            if read is not None:
                found.append((assigned, read))
    return found


def _giver(root: Node, source: bytes, at: int) -> dict[str, object]:
    """The nearest condition before a drop: a quest, a monster, or an item."""
    low = max(0, at - REACH)
    found: list[tuple[int, dict[str, object]]] = []
    for node in _walk(_covering(root, low, at), low, at):
        if node.type == "ternary_expression" and node.start_byte >= low:
            # The item's test and roll come before the drop; the drop is in the ternary.
            item = _item(node, source)
            if item is not None and item[0] <= at:
                found.append(item)
            continue
        if node.start_byte < low or node.end_byte > at:
            continue
        if node.type == "binary_expression" and _operator(node) == "&&":
            quest = _quest(node, source)
            if quest is not None:
                found.append((node.end_byte, quest))
        elif node.type == "binary_expression" and _operator(node) == "==":
            monster = _monster(node, source)
            if monster is not None:
                found.append((node.end_byte, {"by": "monster", "name": monster}))
    if not found:
        raise FactNotFound("a recipe drop with no quest, monster or item before it")
    return max(found, key=lambda one: one[0])[1]


def _named_test(node: Node | None, source: bytes, name: str) -> str | None:
    """``s`` of ``"s" == name``; a ``name`` starting with ``.`` is any member of that name."""
    if node is None or _operator(node) != "==":
        return None
    left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
    said = str(literal(left, source)) if left is not None and left.type == "string" else ""
    tested = text_or_blank(right, source)
    return said if _word(said) and (tested.endswith(name) if name.startswith(".") else tested == name) else None


def _quest(node: Node, source: bytes) -> dict[str, object] | None:
    """``"NPC" == e && q == t``."""
    npc = _named_test(node.child_by_field_name("left"), source, "e")
    step = node.child_by_field_name("right")
    quest = _whole(step.child_by_field_name("left"), source) if step is not None and _operator(step) == "==" else None
    if npc is None or quest is None or step is None or text_or_blank(step.child_by_field_name("right"), source) != "t":
        return None
    return {"by": "quest", "name": npc, "quest": quest}


def _monster(node: Node, source: bytes) -> str | None:
    """``"<monster>" == n.__cast(e.behaviors.getBehavior("ActorEvents_1"), B)._MonsterType``: the
    receiver and the cast's class are the minifier's names, so only the member is tested."""
    return _named_test(node, source, "._MonsterType")


def _item(node: Node, source: bytes) -> tuple[int, dict[str, object]] | None:
    """``"<item>" == "" + h.string(InventoryOrder[...]) ? 1 == c.randomInt(1, n)``: where the roll ends, and the item."""
    test = node.child_by_field_name("condition")
    if test is None or _operator(test) != "==":
        return None
    left, right = test.child_by_field_name("left"), test.child_by_field_name("right")
    item = str(literal(left, source)) if left is not None and left.type == "string" else ""
    read = right.child_by_field_name("right") if right is not None and _operator(right) == "+" else None
    if not _word(item) or right is None or text_or_blank(right.child_by_field_name("left"), source) != '""' \
            or read is None or text_or_blank(read.child_by_field_name("function"), source) != "h.string":
        return None
    held = _arguments(read)
    order = held[0].child_by_field_name("object") if len(held) == 1 and held[0].type == "subscript_expression" else None
    if order is None or text_or_blank(order, source) != 'a.engine.getGameAttribute("InventoryOrder")':
        return None
    # The roll is the first thing the consequence tests: ``? 1 == c.randomInt(1, n) ...``.
    roll = node.child_by_field_name("consequence")
    while roll is not None and _operator(roll) != "==":
        if roll.type == "ternary_expression":
            roll = roll.child_by_field_name("condition")
        elif roll.type == "binary_expression":
            roll = roll.child_by_field_name("left")
        else:
            break
    drawn = roll.child_by_field_name("right") if roll is not None else None
    given = _arguments(drawn)
    if roll is None or text_or_blank(roll.child_by_field_name("left"), source) != "1" \
            or text_or_blank(drawn.child_by_field_name("function") if drawn is not None else None, source) != "c.randomInt" \
            or len(given) != 2 or text_or_blank(given[0], source) != "1" or _whole(given[1], source) is None:
        return None
    return roll.end_byte, {"by": "item", "name": item, "chance": 1 / int(_whole(given[1], source) or 1)}


def _drops(root: Node, source: bytes) -> list[dict[str, object]]:
    drops = []
    for one in occurrences(root, source, Name("_customBlock_DropSomething")):
        call = one.parent.parent if one.parent is not None else None
        given = _arguments(call)
        if call is None or len(given) < 3 or given[0].type != "string" or text_or_blank(given[1], source) != "0":
            continue
        named = str(literal(given[0], source))
        if not named.startswith("SmithingRecipes") or not named.removeprefix("SmithingRecipes").isdigit():
            continue
        tab = int(named.removeprefix("SmithingRecipes")) - 1
        recipe = _whole(given[2], source)
        if recipe is not None:
            recipes = [recipe]
        else:
            computed = read_on(COMPUTED[0], canonical_of(given[2]), COMPUTED[1]) \
                if text_or_blank(given[2].child_by_field_name("function"), source) == "Math.round" else None
            if computed is None or not _word(str(computed["s"])):
                continue
            count = _loop(one, source)
            if count is None:
                raise FactNotFound(f"recipe drop {text_or_blank(call, source)[:80]!r} computes its recipe outside a loop")
            recipes = [round(computed["base"] + s + math.floor(s / 3)) for s in range(count)]
        drops.append({"tab": tab, "recipes": recipes, **_giver(root, source, call.start_byte)})
    return drops


def _loop(named: Node, source: bytes) -> int | None:
    """``n`` of the ``for (i = 0; n > i;) j = i++, ...`` the call named ``named`` is in, its step shortly before it."""
    loop = named.parent
    while loop is not None and loop.type != "for_statement":
        loop = loop.parent
    if loop is None:
        return None
    condition = loop.child_by_field_name("condition")
    test = _tested(condition)
    count = _whole(test.child_by_field_name("left"), source) if test is not None and _operator(test) == ">" else None
    body = loop.child_by_field_name("body")
    listed = body.named_children[0] if body is not None and body.type == "expression_statement" and body.named_children else None
    step = listed.named_children[0] if listed is not None and listed.type == "sequence_expression" else None
    counted = text_or_blank(step.child_by_field_name("right"), source) if step is not None and step.type == "assignment_expression" else ""
    if count is None or step is None or not counted.endswith("++") or named.start_byte - (step.end_byte + 1) > LOOP_REACH:
        return None
    return count


def _tested(condition: Node | None) -> Node | None:
    """A loop's test: its condition, or the expression in its condition's statement."""
    if condition is not None and condition.type == "expression_statement":
        return condition.named_children[0] if condition.named_children else None
    return condition


def _merit(root: Node, source: bytes) -> dict[tuple[int, int], list[int]]:
    """Each world's Merit Shop chain: ``5 == this._TriggerNUM && (k == Tasks[2][w][i] ? AnvilCraftStatus[t][r] = 0 : ...)``."""
    merit: dict[tuple[int, int], list[int]] = {}
    worlds = sorted(
        (node.start_byte, node.end_byte, _whole(node.child_by_field_name("left"), source) or 0)
        for one in occurrences(root, source, Name("_GenINFO"))
        if (node := _world_test(one, source)) is not None
    )
    for one in occurrences(root, source, Name("_TriggerNUM")):
        test = one.parent.parent if one.parent is not None else None
        if test is None or _operator(test) != "==" or text_or_blank(test.child_by_field_name("left"), source) != "5" \
                or text_or_blank(test.child_by_field_name("right"), source) != "this._TriggerNUM":
            continue
        parent = test.parent
        if parent is not None and _operator(parent) == "&&" and parent.child_by_field_name("left") == test:
            chain: Node | None = parent
        elif parent is not None and _operator(parent) == "&&" and parent.child_by_field_name("right") == test and (
                parent.parent is not None and _operator(parent.parent) == "&&"
                and parent.parent.child_by_field_name("left") == parent):
            chain = parent.parent
        else:
            continue
        group = chain.child_by_field_name("right") if chain is not None else None
        if group is None or group.type != "parenthesized_expression":
            continue
        before = [world for start, end, world in worlds if test.start_byte - WORLD_REACH <= start and end <= test.start_byte]
        world = before[-1] if before else 0
        for node in _walk(group):
            cell = _set(node, source, "0")
            if cell is not None and _merit_guarded(node, source):
                merit.setdefault((world, cell[0]), []).append(cell[1])
    return merit


def _world_test(one: Node, source: bytes) -> Node | None:
    """``n == this._GenINFO[2]`` around a ``_GenINFO`` name."""
    read = one.parent.parent if one.parent is not None else None
    test = read.parent if read is not None else None
    if test is None or _operator(test) != "==" or test.child_by_field_name("right") != read \
            or text_or_blank(read, source) != "this._GenINFO[2]" or _whole(test.child_by_field_name("left"), source) is None:
        return None
    return test


def _merit_guarded(node: Node, source: bytes) -> bool:
    """Whether a recipe set is a Merit Shop link's: a ternary's consequence, or the right of an ``&&``,
    under ``k == Tasks[2][w][i]``."""
    child, parent = node, node.parent
    while parent is not None and parent.type == "parenthesized_expression":
        child, parent = parent, parent.parent
    if parent is None:
        return False
    if parent.type == "ternary_expression" and parent.child_by_field_name("consequence") == child:
        test = parent.child_by_field_name("condition")
    elif _operator(parent) == "&&" and parent.child_by_field_name("right") == child and child.type == "parenthesized_expression":
        test = parent.child_by_field_name("left")
    else:
        return False
    return test is not None and read_on(MERIT_TEST[0], canonical_of(test), MERIT_TEST[1]) is not None


def _dreams(root: Node, source: bytes) -> list[dict[str, int]]:
    """``-1 == c.asNumber(WeeklyBoss.h.d_<n>) && (AnvilCraftStatus[t][r] = 0)``."""
    dreams = []
    for one in occurrences(root, source, Literal("WeeklyBoss")):
        call = one.parent.parent if one.parent is not None else None
        held = call.parent if call is not None else None
        task = held.parent if held is not None else None
        number = task.parent.parent if task is not None and task.parent is not None else None
        test = number.parent if number is not None else None
        joined = test.parent if test is not None else None
        named = text_or_blank(task.child_by_field_name("property") if task is not None else None, source)
        if joined is None or test is None or _operator(test) != "==" or text_or_blank(test.child_by_field_name("left"), source) != "-1" \
                or text_or_blank(number.child_by_field_name("function") if number is not None else None, source) != "c.asNumber" \
                or not named.startswith("d_") or not named[2:].isdigit() or _operator(joined) != "&&" \
                or joined.child_by_field_name("left") != test:
            continue
        group = joined.child_by_field_name("right")
        cell = _set(unwrapped(group), source, "0") if group is not None and group.type == "parenthesized_expression" else None
        if cell is not None:
            dreams.append({"tab": cell[0], "recipe": cell[1], "dream": int(named[2:]) + 1})
    return dreams


def _holds(node: Node, source: bytes, name: str, value: int) -> bool | int:
    """The loader's condition on its recipe variable, for one recipe.

    Raises:
        FactNotFound: If the condition holds more than whole numbers, the name,
            comparisons, ``&&``, ``||`` and brackets.
    """
    if node.type == "parenthesized_expression":
        return _holds(unwrapped(node), source, name, value)
    if node.type == "number" and _whole(node, source) is not None:
        return _whole(node, source) or 0
    if node.type == "identifier" and text_or_blank(node, source) == name:
        return value
    if node.type == "binary_expression":
        left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
        operator = _operator(node)
        if left is not None and right is not None:
            if operator == "&&":
                return bool(_holds(left, source, name, value)) and bool(_holds(right, source, name, value))
            if operator == "||":
                return bool(_holds(left, source, name, value)) or bool(_holds(right, source, name, value))
            a, b = _holds(left, source, name, value), _holds(right, source, name, value)
            compared = {"==": a == b, "!=": a != b, "<": a < b, ">": a > b, "<=": a <= b, ">=": a >= b}
            if operator in compared:
                return compared[operator]
    raise FactNotFound(f"a start-of-tab condition the reader cannot evaluate: {text_or_blank(node, source)!r}")


def _names(node: Node, source: bytes) -> set[str]:
    return {text_or_blank(one, source) for one in _walk(node) if one.type == "identifier" and (text_or_blank(one, source)[:1].islower()
                                                                                      or text_or_blank(one, source)[:1] == "_")}


def _starts(root: Node, source: bytes) -> dict[int, set[int]]:
    """Each tab's recipes unlocked from the start: the loader's tabs and each opened tab."""
    found: dict[int, set[int]] = {}
    for one in occurrences(root, source, Name("_DummyNumber")):
        test = one.parent.parent if one.parent is not None else None
        if test is None or _operator(test) != "==" or text_or_blank(test.child_by_field_name("right"), source) != "this._DummyNumber":
            continue
        tab = _whole(test.child_by_field_name("left"), source)
        loaded = _loaded(test, source)
        if tab is None or tab > 9 or loaded is None:
            continue
        names = _names(loaded, source)
        if len(names) != 1:
            raise FactNotFound(f"a start-of-tab condition over {sorted(names)}: {text_or_blank(loaded, source)!r}")
        name = names.pop()
        found.setdefault(tab, set()).update(d for d in range(RECIPES) if _holds(loaded, source, name, d))
    for one in occurrences(root, source, Literal(STATUS)):
        opened = _opened(one, source)
        if opened is None:
            continue
        tab, ternary = opened
        block = ternary.parent
        while block is not None and block.type not in ("statement_block", "program"):
            block = block.parent
        if block is None:
            continue
        end = block.end_byte
        recipes = {cell[1] for node in _walk(block, ternary.end_byte, end) if node.start_byte >= ternary.end_byte
                   and (cell := _set(node, source, "0")) is not None and cell[0] == tab}
        for loop in _walk(block, ternary.end_byte, end):
            if loop.type == "for_statement" and loop.start_byte >= ternary.end_byte:
                recipes.update(_span(loop, source, tab))
        found.setdefault(tab, set()).update(recipes)
    return found


def _loaded(test: Node, source: bytes) -> Node | None:
    """The condition after ``<tab> == this._DummyNumber``, ``?`` or ``&&``, that puts a recipe in at 0."""
    parent = test.parent
    if parent is not None and parent.type == "ternary_expression" and parent.child_by_field_name("condition") == test:
        inner = parent.child_by_field_name("consequence")
        ternary = unwrapped(inner) if inner is not None else None
        condition = ternary.child_by_field_name("condition") if ternary is not None and ternary.type == "ternary_expression" else None
    elif parent is not None and _operator(parent) == "&&" and parent.child_by_field_name("left") == test:
        ternary = parent.parent
        condition = parent.child_by_field_name("right")
        if ternary is None or ternary.type != "ternary_expression" or ternary.child_by_field_name("condition") != parent:
            return None
    else:
        return None
    pushed = ternary.child_by_field_name("consequence") if ternary is not None else None
    if condition is None or pushed is None or text_or_blank(pushed.child_by_field_name("function"), source) != "this._dummyList.push":
        return None
    given = _arguments(pushed)
    floor = given[0] if len(given) == 1 else None
    first = _arguments(floor)[:1]
    if floor is None or text_or_blank(floor.child_by_field_name("function"), source) != "Math.max" or not first or text_or_blank(first[0], source) != "0":
        return None
    return condition


def _opened(one: Node, source: bytes) -> tuple[int, Node] | None:
    """``n > AnvilCraftStatus.length ? AnvilCraftStatus.push([]) : AnvilCraftStatus[tab] = []``: the tab, and the ternary."""
    call = one.parent.parent if one.parent is not None else None
    length = call.parent if call is not None else None
    test = length.parent if length is not None else None
    ternary = test.parent if test is not None else None
    if ternary is None or test is None or ternary.type != "ternary_expression" or ternary.child_by_field_name("condition") != test \
            or _operator(test) != ">" or _whole(test.child_by_field_name("left"), source) is None \
            or text_or_blank(length.child_by_field_name("property") if length is not None else None, source) != "length":
        return None
    pushed = ternary.child_by_field_name("consequence")
    opened = ternary.child_by_field_name("alternative")
    target = opened.child_by_field_name("left") if opened is not None and opened.type == "assignment_expression" else None
    if pushed is None or not text_or_blank(pushed, source).endswith(".push([])") or target is None \
            or text_or_blank(opened.child_by_field_name("right") if opened is not None else None, source) != "[]" \
            or not _status(target.child_by_field_name("object"), source):
        return None
    tab = _whole(target.child_by_field_name("index"), source)
    return (tab, ternary) if tab is not None and tab <= 9 else None


def _span(loop: Node, source: bytes, tab: int) -> list[int]:
    """``for (...; n > i;) t = i++, AnvilCraftStatus[tab][b + t] = 0``: recipes ``b`` to ``b + n - 1``."""
    condition = loop.child_by_field_name("condition")
    test = _tested(condition)
    count = _whole(test.child_by_field_name("left"), source) if test is not None and _operator(test) == ">" else None
    counter = text_or_blank(test.child_by_field_name("right"), source) if test is not None else ""
    body = loop.child_by_field_name("body")
    listed = body.named_children[0] if body is not None and body.type == "expression_statement" and body.named_children else None
    items = listed.named_children if listed is not None and listed.type == "sequence_expression" else []
    if count is None or len(items) != 2 or not _word(counter):
        return []
    step, assigned = items
    name = text_or_blank(step.child_by_field_name("left"), source)
    if step.type != "assignment_expression" or text_or_blank(step.child_by_field_name("right"), source) != f"{counter}++" \
            or assigned.type != "assignment_expression" or text_or_blank(assigned.child_by_field_name("right"), source) != "0":
        return []
    cell = assigned.child_by_field_name("left")
    row = cell.child_by_field_name("object") if cell is not None and cell.type == "subscript_expression" else None
    index = cell.child_by_field_name("index") if cell is not None else None
    if row is None or index is None or row.type != "subscript_expression" or not _status(row.child_by_field_name("object"), source) \
            or _whole(row.child_by_field_name("index"), source) != tab or _operator(index) != "+" \
            or text_or_blank(index.child_by_field_name("right"), source) != name:
        return []
    base = _whole(index.child_by_field_name("left"), source)
    return [base + at for at in range(count)] if base is not None else []


def _crafted(root: Node, source: bytes) -> list[dict[str, int]]:
    """Each recipe the anvil unlocks when the one named before it is crafted."""
    out: list[dict[str, int]] = []
    for one in occurrences(root, source, Literal("Tutorial")):
        tutorial = _tutorial_test(one, source)
        joined = tutorial.parent if tutorial is not None else None
        if tutorial is None or joined is None or _operator(joined) != "&&" or joined.child_by_field_name("right") != tutorial:
            continue
        crafted = joined.child_by_field_name("left")
        tab = _crafted_test(crafted, source, 0)
        chain = joined.parent
        group = chain.child_by_field_name("right") if chain is not None and _operator(chain) == "&&" \
            and chain.child_by_field_name("left") == joined else None
        if tab is None or group is None or group.type != "parenthesized_expression":
            continue
        steps = sorted((node.start_byte, node, after) for node in _walk(group) if _operator(node) == "&&"
                       and (after := _crafted_test(node.child_by_field_name("left"), source, 1)) is not None
                       and (node.child_by_field_name("right") or node).type == "parenthesized_expression")
        for at, (_, step, after) in enumerate(steps):
            begin = (step.child_by_field_name("right") or step).start_byte + 1
            end = steps[at + 1][1].start_byte if at + 1 < len(steps) else group.end_byte - 1
            for node in _walk(group, begin, end):
                if node.start_byte < begin or node.end_byte > end or node.type != "assignment_expression":
                    continue
                cell = _cell(node.child_by_field_name("left"), source)
                raised = node.child_by_field_name("right")
                first = _arguments(raised)[:1]
                if cell is not None and text_or_blank(raised.child_by_field_name("function") if raised is not None else None,
                                              source) == "Math.max" and first and text_or_blank(first[0], source) == "0":
                    out.append({"tab": cell[0], "recipe": cell[1], "after_tab": tab, "after": after})
    return out


def _tutorial_test(one: Node, source: bytes) -> Node | None:
    """``-1 == c.getCurrentSceneName().indexOf("Tutorial")`` around the string."""
    call = one.parent.parent if one.parent is not None else None
    test = call.parent if call is not None else None
    if test is None or _operator(test) != "==" or text_or_blank(test.child_by_field_name("left"), source) != "-1" \
            or text_or_blank(call, source) != 'c.getCurrentSceneName().indexOf("Tutorial")':
        return None
    return test


def _crafted_test(node: Node | None, source: bytes, at: int) -> int | None:
    """``n`` of ``n == this._ItemToCraftID[at]``."""
    if node is None or _operator(node) != "==" or text_or_blank(node.child_by_field_name("right"), source) != f"this._ItemToCraftID[{at}]":
        return None
    return _whole(node.child_by_field_name("left"), source)


def _achievements(root: Node, source: bytes) -> list[dict[str, int]]:
    """``<n> == e ? AnvilCraftStatus[tab][recipe] = 2``."""
    out = []
    for assigned, (tab, recipe) in _sets(root, source, "2"):
        ternary = assigned.parent
        test = ternary.child_by_field_name("condition") if ternary is not None and ternary.type == "ternary_expression" \
            and ternary.child_by_field_name("consequence") == assigned else None
        achievement = _whole(test.child_by_field_name("left"), source) if test is not None and _operator(test) == "==" \
            and text_or_blank(test.child_by_field_name("right"), source) == "e" else None
        if achievement is not None:
            out.append({"tab": tab, "recipe": recipe, "achievement": achievement})
    return out


def _entered(root: Node, source: bytes) -> list[dict[str, int]]:
    """Each recipe a scene's ``init`` unlocks, before any function it holds, with the scene's id."""
    owners = []
    for one in occurrences(root, source, Name("__name__")):
        assigned = one.parent.parent if one.parent is not None else None
        value = assigned.child_by_field_name("right") if assigned is not None and assigned.type == "assignment_expression" else None
        said = str(literal(value, source)) if value is not None and value.type == "string" else ""
        for kind in ("Scene", "Actor"):
            prefix = f"scripts.{kind}Events_"
            if said.startswith(prefix) and said[len(prefix):].isdigit() and assigned is not None:
                owners.append((assigned.start_byte, kind, int(said[len(prefix):])))
    owners.sort()
    out: list[dict[str, int]] = []
    inits: dict[int, tuple[Node, list[tuple[int, int]]]] = {}
    for assigned, cell in _sets(root, source, "0"):
        function = assigned.parent
        while function is not None and function.type != "function_expression":
            function = function.parent
        pair = function.parent if function is not None else None
        parameters = function.child_by_field_name("parameters") if function is not None else None
        if pair is None or function is None or pair.type != "pair" or text_or_blank(pair.child_by_field_name("key"), source) != "init" \
                or parameters is None or parameters.named_children:
            continue
        inits.setdefault(pair.start_byte, (function, []))[1].append(cell)
    for start in sorted(inits):
        function, cells = inits[start]
        body = function.child_by_field_name("body")
        nested = next((node.start_byte for node in _walk(body) if node.type == "function_expression"), None) \
            if body is not None else None
        kept = [cell for assigned, cell in _sets(function, source, "0")
                if nested is None or assigned.end_byte <= nested]
        if not kept:
            continue
        before = [owner for owner in owners if start - OWNER_REACH <= owner[0] < start]
        if not before or before[-1][1] != "Scene":
            raise FactNotFound("an init that unlocks a recipe outside a scene")
        out.extend({"tab": tab, "recipe": recipe, "scene": before[-1][2]} for tab, recipe in kept)
    return out


def read_anvil_recipe_unlocks(root: Node, source: bytes) -> Record:
    """``{"drops": [{tab, recipes, by, name, ...}], "merit": [{world, tab, recipes}], "dreams": [{tab, recipe, dream}],
    "starts": [{tab, recipes}], "crafted": [{tab, recipe, after_tab, after}],
    "achievements": [{tab, recipe, achievement}], "scenes": [{tab, recipe, scene}]}``.

    Tabs and recipes are from 0; a dream is numbered from 1, as the Equinox shows
    it; an achievement is its row in ``RegAchieves``.

    Raises:
        FactNotFound: If a drop's recipe or giver cannot be read, or no Merit Shop chain is found.
    """
    drops = _drops(root, source)
    merit = _merit(root, source)
    starts = _starts(root, source)
    if not drops or not merit or not starts:
        raise FactNotFound(f"{len(drops)} recipe drops, {len(merit)} Merit Shop chains and {len(starts)} starting tabs")
    return {
        "drops": drops,
        "merit": [{"world": world, "tab": tab, "recipes": recipes} for (world, tab), recipes in sorted(merit.items())],
        "dreams": _dreams(root, source),
        "starts": [{"tab": tab, "recipes": sorted(recipes)} for tab, recipes in sorted(starts.items())],
        "crafted": _crafted(root, source),
        "achievements": _achievements(root, source),
        "scenes": _entered(root, source),
    }


class Drop(Model):
    """One of ``AnvilRecipeUnlocksRecord.drops``."""

    tab: int
    recipes: list[int]
    by: str
    name: str
    quest: int | None = None
    chance: float | None = None


class AnvilRecipeUnlocksMerit(Model):
    """One of ``AnvilRecipeUnlocksRecord.merit``."""

    world: int
    tab: int
    recipes: list[int]


class Dream(Model):
    """One of ``AnvilRecipeUnlocksRecord.dreams``."""

    tab: int
    recipe: int
    dream: int


class Start(Model):
    """One of ``AnvilRecipeUnlocksRecord.starts``."""

    tab: int
    recipes: list[int]


class Crafted(Model):
    """One of ``AnvilRecipeUnlocksRecord.crafted``."""

    tab: int
    recipe: int
    after_tab: int
    after: int


class Achievement(Model):
    """One of ``AnvilRecipeUnlocksRecord.achievements``."""

    tab: int
    recipe: int
    achievement: int


class AnvilRecipeUnlocksScene(Model):
    """One of ``AnvilRecipeUnlocksRecord.scenes``."""

    tab: int
    recipe: int
    scene: int


class AnvilRecipeUnlocksRecord(Model):
    """The ``anvil_recipe_unlocks`` record."""

    drops: list[Drop]
    merit: list[AnvilRecipeUnlocksMerit]
    dreams: list[Dream]
    starts: list[Start]
    crafted: list[Crafted]
    achievements: list[Achievement]
    scenes: list[AnvilRecipeUnlocksScene]


ANVIL_RECIPE_UNLOCKS = Fact(
    name="anvil_recipe_unlocks",
    at=WHOLE_FILE,
    about="the anvil recipes the code unlocks: dropped, bought, dreamt, at a tab's start, by crafting, an achievement or a map",
    read=read_anvil_recipe_unlocks,
    gives=AnvilRecipeUnlocksRecord,
)
