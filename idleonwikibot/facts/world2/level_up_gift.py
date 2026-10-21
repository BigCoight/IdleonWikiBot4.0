"""What the Level Up Gift bubble drops, from the game's level-up handler.

When a character or one of its skills levels up with the bubble equipped, the
handler rolls once and walks a chain of thresholds on that roll::

    30<Lv0[0] && 3e-4>R ? T="EquipmentHats21"
    : 20>Lv0[i] && .35>R || .32>R ? T="PremiumGem"
    : .4037>R ? 100>OptionsList[32] ? T=(.39>R ? "Timecandy1" : ... : "Timecandy5") : T="PremiumGem"
    : .411>R && 4==i ? T="Line6"
    : .6>R ? T="EquipmentStatues"+c.randomInt(1,8)
    : .605>R && 0==StampLevel[0][22] ? T="StampA23"
    : .75>R ? T="FoodPotYe"+Math.min(Math.ceil(Lv0[0]/33),3)
    : ... : T="Quest25"
    ... 0==QuestComplete.h.Goldric4 && DropSomething("Quest26", ...)

(``R`` the roll, ``T`` ``this._DummyText``, ``i`` the skill that levelled, 0
the class). Each step is a band: what it gives below its threshold, above the
step before. A band's conditions are named:

- ``class_level_above``: the character's class level is above it
- ``skill_level_below``: the levelled skill is below it; the band then reaches
  ``below_then`` instead
- ``skill``: the levelled skill is this one (4 is Fishing)
- ``stamp_unowned``: the stamp at ``[row, index]`` of StampLevel is not yet found
- ``gifts_below``: fewer gifts than this have been given today
  (``OptionsList[32]``); otherwise the band gives ``otherwise``

A band that picks among items says how: ``random`` (alike), or
``class_level`` (one tier per ``per`` class levels, up to the last). Its
``bands`` split it further on the same roll. ``while_quest`` names the quest
during which every gift also drops ``also``.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    literal,
    strings_equal_to,
    text_of,
    unwrapped,
)
from idleonwikibot.core.extract.evaluate import parse_number
from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    OneRow,
    Record,
)
from idleonwikibot.core.logic.canonical import text
from idleonwikibot.facts.shapes.anchors import Literal, canonical_of, occurrences
from idleonwikibot.facts.shapes.holes import Code, Int, Number
from idleonwikibot.facts.shapes.links import read_on
from idleonwikibot.models.world2.alchemy_rules import AlchemyLevelUpGift
from idleonwikibot.repos.places import Place

#: The first band's item, which anchors the chain.
FIRST = "EquipmentHats21"
TEXT = "this._DummyText"
ROLL = "this._DummyNumber4"
NUMBER = Number(0, 1e12)
COUNT = Int(0, 10**6)

#: A condition's pattern, its holes in the order its value lists them, and what it is named.
CONDITIONS: tuple[tuple[str, tuple[str, ...], str], ...] = (
    ("$n < Lv0[0]", ("n",), "class_level_above"),
    ("$n > Lv0[i]", ("n",), "skill_level_below"),
    ("$n == i", ("n",), "skill"),
    ("StampLevel[$row][$index] == 0", ("row", "index"), "stamp_unowned"),
    ("$n > OptionsList[32]", ("n",), "gifts_below"),
)
#: How a band picks the number after its prefix: alike, or one tier per class levels.
RANDOM = ("random.randomInt($low, $high)", {"low": COUNT, "high": COUNT})
TIER = ("min(ceil(Lv0[0] / $per), $most)", {"per": COUNT, "most": COUNT})
#: The quest during which every gift also drops an item.
QUEST = ("$quest == 0 && $drop", {"quest": Code(), "drop": Code()})
QUEST_READ = "QuestComplete.h."
#: How far after the chain its quest drop may be written.
QUEST_WITHIN = 3000


def _field(node: Node, name: str) -> Node:
    child = node.child_by_field_name(name)
    if child is None:
        raise FactNotFound(f"a {node.type} with no {name}")
    return child


def _operator(node: Node, source: bytes) -> str:
    return text_of(_field(node, "operator"), source) if node.type == "binary_expression" else ""


def _named(node: Node, source: bytes) -> tuple[str, Any]:
    tree = canonical_of(node)
    for wanted, holes, name in CONDITIONS:
        found = read_on(wanted, tree, dict.fromkeys(holes, NUMBER))
        if found is not None:
            values = [float(found[hole]) for hole in holes]
            return name, values if len(values) > 1 else values[0]
    raise FactNotFound(f"a gift condition of another kind: `{text(tree)[:80]}`")


def _roll(node: Node, source: bytes) -> float | None:
    """The threshold of ``number > R``, or None for another comparison."""
    if _operator(node, source) == ">" and text_of(_field(node, "right"), source) == ROLL:
        left = unwrapped(_field(node, "left"))
        if left.type == "number":
            return float(parse_number(text_of(left, source)))
    return None


def _condition(node: Node, source: bytes) -> dict[str, Any]:
    """A step's threshold and named conditions."""
    node = unwrapped(node)
    if _operator(node, source) == "||":
        # `20>Lv0[i] && .35>R || .32>R`: a wider band while the skill is low.
        wider, plain = _condition(_field(node, "left"), source), _condition(_field(node, "right"), source)
        if set(wider) != {"below", "skill_level_below"} or set(plain) != {"below"}:
            raise FactNotFound(f"an either-or gift condition of another kind: `{text_of(node, source)[:80]}`")
        return {"below": plain["below"], "skill_level_below": wider["skill_level_below"],
                "below_then": wider["below"]}
    parts = [node]
    while parts and _operator(parts[0], source) == "&&":
        first = parts.pop(0)
        parts[:0] = [unwrapped(_field(first, "left")), unwrapped(_field(first, "right"))]
    found: dict[str, Any] = {}
    for part in parts:
        below = _roll(part, source)
        if below is not None:
            found["below"] = below
        else:
            name, value = _named(part, source)
            found[name] = value
    return found


def _items(node: Node, source: bytes) -> dict[str, Any]:
    """An item, or a prefix and how the number after it is picked."""
    node = unwrapped(node)
    if _operator(node, source) != "+":
        value = literal(node, source)
        if not isinstance(value, str):
            raise FactNotFound(f"`{text_of(node, source)[:80]}` is not an item")
        return {"items": [value]}
    prefix = literal(_field(node, "left"), source)
    picked = canonical_of(unwrapped(_field(node, "right")))
    random = read_on(RANDOM[0], picked, RANDOM[1])
    if random:
        low, high = random["low"], random["high"]
        return {"items": [f"{prefix}{n}" for n in range(low, high + 1)], "pick": "random"}
    tier = read_on(TIER[0], picked, TIER[1])
    if tier:
        per, most = tier["per"], tier["most"]
        return {"items": [f"{prefix}{n}" for n in range(1, most + 1)], "pick": "class_level", "per": per}
    raise FactNotFound(f"`{text_of(node, source)[:80]}` picks its item another way")


def _given(node: Node, source: bytes) -> dict[str, Any]:
    """What one step gives: an assignment to T, a chain assigned to T, or a condition between two."""
    node = unwrapped(node)
    if node.type == "assignment_expression" and text_of(_field(node, "left"), source) == TEXT:
        value = unwrapped(_field(node, "right"))
        if value.type == "ternary_expression":
            return {"bands": _bands(value, source)}
        return _items(value, source)
    if node.type == "ternary_expression" and _roll(unwrapped(_field(node, "condition")), source) is None:
        # `100>OptionsList[32] ? T=<chain> : T="PremiumGem"`
        name, value = _named(unwrapped(_field(node, "condition")), source)
        given = _given(_field(node, "consequence"), source)
        given[name] = value
        given["otherwise"] = _given(_field(node, "alternative"), source)["items"]
        return given
    # A step of a chain assigned to T as a whole: the value alone.
    return _items(node, source)


def _bands(node: Node, source: bytes) -> list[dict[str, Any]]:
    bands: list[dict[str, Any]] = []
    node = unwrapped(node)
    while node.type == "ternary_expression":
        condition = _condition(_field(node, "condition"), source)
        if "below" not in condition:
            break
        bands.append({**condition, **_given(_field(node, "consequence"), source)})
        node = unwrapped(_field(node, "alternative"))
    bands.append({"below": None, **_given(node, source)})
    return bands


def _quest(root: Node, source: bytes, chain: Node) -> tuple[str, str] | None:
    """The first ``0 == QuestComplete.h.QUEST && (... DropSomething("ITEM", ...))``
    after the chain: the quest and the item."""
    for one in occurrences(root, source, Literal("QuestComplete")):
        if one.start_byte < chain.end_byte:
            continue
        if one.start_byte > chain.end_byte + QUEST_WITHIN:
            break
        test = one.parent
        while test is not None and not (test.type == "binary_expression" and _operator(test, source) == "&&"):
            test = test.parent
        found = read_on(QUEST[0], canonical_of(test), QUEST[1]) if test is not None else None
        if test is None or found is None or not str(found["quest"]).startswith(QUEST_READ):
            continue
        dropped = canonical_of(_field(test, "right"))
        item = next(
            (str(call.children[0].value) for call in sorted(dropped.walk(), key=lambda node: node.start)
             if call.kind == "call" and call.label == "DropSomething" and call.children
             and call.children[0].kind == "str"),
            None,
        )
        if item is not None:
            return str(found["quest"]).removeprefix(QUEST_READ), item
    return None


def read_level_up_gift(root: Node, source: bytes) -> Record:
    """The bands, and the quest drop beside them.

    Raises:
        FactNotFound: If the chain is missing, found more than once, or a step
            is not one of the shapes above.
    """
    chains = []
    for string in strings_equal_to(root, FIRST):
        assignment = string.parent
        if assignment is None or TEXT not in text_of(assignment, source):
            continue
        chain = assignment.parent
        if chain is None or chain.type != "ternary_expression":
            continue
        while chain.parent is not None and chain.parent.type == "parenthesized_expression":
            chain = chain.parent
        chains.append(unwrapped(chain))
    if len(chains) != 1:
        raise FactNotFound(f"{len(chains)} gift chains start with {FIRST}")
    chain = chains[0]
    quest = _quest(root, source, chain)
    if quest is None:
        raise FactNotFound("the gift's quest drop is not after its chain")
    return {"bands": _bands(chain, source), "while_quest": quest[0], "also": quest[1]}


LEVEL_UP_GIFT = Fact(
    name="level_up_gift",
    at=WHOLE_FILE,
    about="what the Level Up Gift bubble drops, on which roll and under which conditions",
    read=read_level_up_gift,
    gives=AlchemyLevelUpGift,
    publish=OneRow("alchemy", place=Place("Alchemy")),
)
