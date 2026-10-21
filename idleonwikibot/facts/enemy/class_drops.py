"""What a monster drops for the three Master Classes, as ``MonsterKill`` and the class blocks decide.

Each class rolls once per kill, and only on a monster whose first drop is its
coins (``MonsterDrops[mob][0][0] == "COIN"``) and whose id holds none of the
class's ``excluded`` fragments, off map ``excluded_map``::

    Death Bringer   GrimoireWraith:    chance > random  ->  1..most x "Bone" + GrimoireBoneType(coins),
                                                            GrimoireBoneQTYbase(coins) each
    Wind Walker     CompassTempest:    chance > random  ->  1..most x "Dust" + CompassDustType(coins)
    Arcane Cultist  TesseractArcanist: chance > random  ->  1..most x "Tach" + ArcaneTachyonType(coins),
                                                            ArcaneTachyonQTYbase(coins) each

A type rule is the kind whose ``listed`` coin amounts hold the coins, else the
first of ``ranges`` the coins reach (``min(⌊coins / per⌋ % modulo, most)``),
else ``otherwise``. A quantity rule is the first step whose ``type_from`` the
type reaches: a ``listed`` amount, else
``max(least, (max(1, coins - after) / divide) ** power)``.

The Wind Walker's dust rules are `tempest_drops`'. Outside its roll, and with
no exclusion, a Wind Walker's kill also drops Novadust (``novadust_item``) and
a medallion (``medallion_item``) from a monster ``RANDOlist[medallion_list]``
names.

The rules and the rolls are read on the canonical tree: a roll is the ``if``
testing its class's switch, down through the ``if``s it holds to the loop that
drops.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import function_body
from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    OneRow,
    Record,
)
from idleonwikibot.core.extract.rule_expressions import find_branch
from idleonwikibot.core.logic.canonical import Canon, text
from idleonwikibot.facts.shapes.anchors import Literal, canonical_of, occurrences
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.holes import Int, Number, Text
from idleonwikibot.facts.shapes.links import (
    kind_rule,
    listed_by,
    number_of,
    read_on,
    subject_of,
)
from idleonwikibot.models.enemy.class_drops import ClassDrops
from idleonwikibot.repos.places import Place

NUMBER = Number(-1e12, 1e12)
#: Each quantity curve, the fullest first: ``[max(least,] pow(max(1, t[ - after])[ / divide], power)[)]``.
CURVES = tuple(
    (f"max($least, {curve})" if least else curve)
    for least in (True, False)
    for curve in (
        "pow(max(1, $_ - $after) / $divide, $power)", "pow(max(1, $_ - $after), $power)",
        "pow(max(1, $_) / $divide, $power)", "pow(max(1, $_), $power)",
    )
)
#: A Wind Walker's medallion: the monsters a list names, and the item's text.
MEDALLION = Collect(
    "$$$ && engine.contains(CustomLists.h.RANDOlist[$list], $_) && (DummyText3 = $item, $$$)",
    holes={"list": Int(0, 999), "item": Text()}, anchor=Literal("TempestMedallionDropChance"),
)
#: A Wind Walker's Novadust: the item it drops.
NOVADUST = Collect(
    'Windwalker("TempestNovadustChance", 0, 0) > random.randomFloat() && $_ && DropSomething($item, $$$)',
    holes={"item": Text()}, anchor=Literal("TempestNovadustChance"),
)


def _branch(root: Node, source: bytes, block: str, key: str) -> Canon:
    """The canonical expression the branch ``key`` of ``block`` returns.

    Raises:
        FactNotFound: If the branch is missing or returns nothing.
    """
    node = find_branch(function_body(root, source, block), source, key).body
    while node.type == "statement_block" and len(node.named_children) == 1:
        node = node.named_children[0]
    if node.type == "return_statement" and node.named_children:
        node = node.named_children[0]
    return canonical_of(node)


def _types(chain: Canon, key: str) -> dict[str, Any]:
    rule = kind_rule(chain)
    if rule is None or not rule["ranges"]:
        raise FactNotFound(f"{key}: another shape: {text(chain)[:120]}")
    return rule


def _curve(node: Canon) -> dict[str, float] | None:
    for wanted in CURVES:
        found = read_on(wanted, node, {"least": NUMBER, "after": NUMBER, "divide": NUMBER, "power": NUMBER})
        if found is not None:
            return {"least": found.get("least", 0.0), "after": found.get("after", 0.0),
                    "divide": found.get("divide", 1.0), "power": found["power"]}
    return None


def _step(node: Canon, kind: int, key: str) -> dict[str, Any]:
    """One quantity step: its ``coins == n ? amount :`` links, then its curve."""
    listed: dict[str, float] = {}
    while node.kind == "ternary" and len(node.children) == 3:
        test, arm, rest = node.children
        subject = subject_of(test)
        coins = listed_by(test, subject) if subject is not None else None
        amount = number_of(arm)
        if coins is None or len(coins) != 1 or amount is None:
            break
        listed[str(coins[0])] = amount
        node = rest
    curve = _curve(node)
    if curve is None:
        raise FactNotFound(f"{key}: step {kind} is another shape: {text(node)[:80]}")
    return {"type_from": kind, **curve, "listed": listed}


def _quantities(chain: Canon, key: str, block: str, type_key: str) -> list[dict[str, Any]]:
    """Each ``TYPE >= type_from ? amount :`` step, then the fallback after the last."""
    steps = []
    node = chain
    while node.kind == "ternary" and len(node.children) == 3:
        test, arm, rest = node.children
        found = read_on(f'{block}("{type_key}", $_, 0) >= $type', test, {"type": Int(0, 99)})
        if found is None:
            break
        steps.append(_step(arm, found["type"], key))
        node = rest
    if not steps:
        raise FactNotFound(f"{key}: another shape: {text(chain)[:120]}")
    return [*steps, _step(node, 0, key)]


def _parts(test: Canon) -> list[Canon]:
    """A test's value's parts, each part of an ``&&`` on its own."""
    if test.kind == "seq" and test.children:
        test = test.children[-1]
    if test.kind == "binary" and test.label == "&&":
        return [part for one in test.children for part in _parts(one)]
    return [test]


def _down(node: Canon) -> tuple[list[Canon], Canon] | None:
    """The tests from the ``if`` ``node`` down to the loop it drops in, through
    the ``if``s it holds; None where no loop is reached."""
    if node.kind == "for":
        return [], node
    if node.kind == "block":
        for one in node.children:
            found = _down(one)
            if found is not None:
                return found
        return None
    if node.kind != "if" or len(node.children) < 2:
        return None
    found = _down(node.children[1])
    return None if found is None else ([*_parts(node.children[0]), *found[0]], found[1])


def _switched(node: Canon, switch: str) -> bool:
    """Whether the test holds ``Block("switch", 0, 0) == 1``."""
    return any(
        part.kind == "binary" and part.label == "==" and any(number_of(one) == 1 for one in part.children)
        and any(one.kind == "call" and one.children and one.children[0].value == switch for one in part.children)
        for part in _parts(node)
    )


def _read_roll(tests: list[Canon], loop: Canon) -> dict[str, Any] | None:
    """A roll's chance, how many drop, what it skips and the item it names;
    None where the tests draw no chance or the loop drops no class item."""
    chance = next((found["chance"] for part in tests
                   if (found := read_on("$chance > random.randomFloat()", part, {"chance": NUMBER})) is not None), None)
    most = next((int(number_of(one.children[-1]) or 0) for one in sorted(loop.walk(), key=lambda one: one.start)
                 if one.kind == "method" and one.label == "randomInt" and number_of(one.children[-2]) == 1), None)
    item = next((str(part.value) for one in sorted(loop.walk(), key=lambda one: one.start)
                 if one.kind == "call" and one.label == "DropSomething"
                 for given in one.children[:1] if given.kind == "binary" and given.label == "+"
                 for part in given.children if part.kind == "str"), None)
    coins = any(one.kind == "str" and one.value == "COIN" for part in tests for one in part.walk())
    if chance is None or most is None or item is None or not coins:
        return None
    excluded = [
        str(found["fragment"]) for part in tests
        if (found := read_on("$_.indexOf($fragment) == -1", part, {"fragment": Text()})) is not None
    ]
    excluded_map = next((found["map"] for part in tests
                         if (found := read_on("CurrentMap != $map", part, {"map": Int(0, 9999)})) is not None), None)
    return {"chance": chance, "most": most, "excluded": excluded, "excluded_map": excluded_map, "item_prefix": item}


def _roll(root: Node, source: bytes, switch: str, name: str) -> dict[str, Any]:
    """The class's roll: the one ``if`` testing its switch that leads to a loop
    dropping an item named by a prefix."""
    rolls: dict[tuple[int, int], dict[str, Any]] = {}
    for one in occurrences(root, source, Literal(switch)):
        statement = one.parent
        while statement is not None and statement.type != "if_statement":
            statement = statement.parent
        condition = statement.child_by_field_name("condition") if statement is not None else None
        if statement is None or condition is None or not condition.start_byte <= one.start_byte < condition.end_byte:
            continue
        tree = canonical_of(statement)
        found = _down(tree) if _switched(tree.children[0], switch) else None
        roll = _read_roll(*found) if found is not None else None
        if roll is not None:
            rolls[(statement.start_byte, statement.end_byte)] = roll
    if len(rolls) != 1:
        raise FactNotFound(f"{name}: the class's kill roll is written {len(rolls)} times, not once")
    return next(iter(rolls.values()))


def read_class_drops(root: Node, source: bytes) -> Record:
    """The rules above.

    Raises:
        FactNotFound: If a rule is missing or not the shape above.
    """
    bones = _roll(root, source, "GrimoireWraith", "bones")
    dust = _roll(root, source, "CompassTempest", "dust")
    tachyons = _roll(root, source, "TesseractArcanist", "tachyons")
    bones["types"] = _types(_branch(root, source, "Summoning", "GrimoireBoneType"), "GrimoireBoneType")
    bones["quantities"] = _quantities(_branch(root, source, "Summoning", "GrimoireBoneQTYbase"), "GrimoireBoneQTYbase",
                                      "Summoning", "GrimoireBoneType")
    tachyons["types"] = _types(_branch(root, source, "ArcaneType", "ArcaneTachyonType"), "ArcaneTachyonType")
    tachyons["quantities"] = _quantities(_branch(root, source, "ArcaneType", "ArcaneTachyonQTYbase"),
                                         "ArcaneTachyonQTYbase", "ArcaneType", "ArcaneTachyonType")
    medallion = [one.found.values for one in MEDALLION.entries(root, source)]
    novadust = [one.found.values for one in NOVADUST.entries(root, source)]
    if len(medallion) != 1 or len(novadust) != 1:
        raise FactNotFound("the medallion or Novadust drop is not the shape it was")
    return {
        "bones": bones,
        "dust": dust,
        "tachyons": tachyons,
        "medallion_list": medallion[0]["list"],
        "medallion_item": medallion[0]["item"],
        "novadust_item": novadust[0]["item"],
    }


CLASS_DROPS = Fact(
    name="class_drops",
    at=WHOLE_FILE,
    about="the Death Bringer, Wind Walker and Arcane Cultist kill drops: who gives them, which, and how many",
    read=read_class_drops,
    gives=ClassDrops,
    publish=OneRow("classes", place=Place("Classes")),
)
