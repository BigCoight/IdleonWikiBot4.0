"""What the game's code decides about a monster that its tables do not say.

Five rules, each read where the engine applies it:

**Damage** (``MonsterDamage``). A monster with attack ``A`` hitting a player
with defence ``D`` deals::

    (A - defence_times * D ** defence_power) / max(1 + D / max(A, 1) * D ** scale_power / scale_divide, 1)

and nothing at all below ``zero_below``; the rest is rounded up.

**Crystals** (``MonsterKill``). A crystal spawned on map ``M`` is
``"Crystal" + ⌊M / per_world⌋``, and its definition is rewritten from the monster
that spawned it::

    coins = coins * 100;  HP = 15 * HP;  EXP = 30 * CrystalEmbiggener * EXP
    Defence = 2.5 * Defence;  Damages[0] = 2.5 * Damages[0]

**Monsters scaled to the player** (item triggers). A few event monsters are
spawned from an item with their HP and EXP set from the player's level ``Lv``::

    MonsterHPTotal = ⌊Lv ** hp_power⌋;  ExpGiven = ⌊exp_times * Lv ** exp_power⌋

**Ninja hats** (``performETCaction``). With Jade Emporium upgrade
``emporium_bonus`` bought, each hat ``e`` found in the Ninja Castle
(``owned_prefix + e`` in ``Ninja[owned_slot]``) is spliced second from the end
of the drop list of the monster ``RANDOlist[monster_list][e]``::

    item = item_prefix + (first + e);  chance = base * ratio ** e  (or an override);  quantity 1

**Drops handed over by code** (``MonsterKill`` and a map's actor): a monster
that drops an item only while the player holds none, and an NPC fight that
hands over cards.

Each rule is found from a name or string its code holds and read by patterns
on the canonical tree.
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
from idleonwikibot.core.logic.canonical import Canon
from idleonwikibot.facts.shapes.anchors import Literal, Name, canonical_of, occurrences
from idleonwikibot.facts.shapes.holes import Int, Number, Text
from idleonwikibot.facts.shapes.links import climb, number_of, read_on
from idleonwikibot.models.enemy.enemy_rules import EnemyRules
from idleonwikibot.repos.places import Place

NUMBER = Number(-1e12, 1e12)
COUNT = Int(0, 10**6)
#: How far after the crystal's spawn its definition is rewritten.
REWRITE_WITHIN = 2500
#: The monster the crystal copies, as the rewrite reads it.
SPAWNER = 'e.behaviors.getBehavior("ActorEvents_1")._MonsterType'
CRYSTAL = ("DummyText = $prefix + floor(CurrentMap / $per)", {"prefix": Text(), "per": COUNT})
CRYSTAL_NAME = ("$prefix + floor(CurrentMap / $per)", {"prefix": Text(), "per": COUNT})
#: The syntax a read is built of: reads, calls and arithmetic, short of a statement.
READ_THROUGH = frozenset({
    "member_expression", "subscript_expression", "call_expression", "arguments", "binary_expression",
    "parenthesized_expression",
})
CRYSTAL_RULES: dict[str, str] = {
    "coins": f"CustomMaps.h.MonsterDrops.h[DummyText][0][2] = CustomMaps.h.MonsterDrops.h[{SPAWNER}][0][2] * $value",
    "hp": f"$_.h.MonsterHPTotal = MonsterDefinitionsGET.h[{SPAWNER}].h.MonsterHPTotal * $value",
    "exp": "$_ = ArbitraryCode($bonus) * $value",
    "defence": f"$_.h.Defence = MonsterDefinitionsGET.h[{SPAWNER}].h.Defence * $value",
    "damage": f"MonsterDefinitionsGET.h[DummyText].h.Damages[0] = MonsterDefinitionsGET.h[{SPAWNER}].h.Damages[0] * $value",
}
#: A monster scaled to the player: its definition, then its HP and EXP from the class level.
DEFINED = "$_ = MonsterDefinitionsGET.h[DummyText]"
SCALED_HP = ("$_.h.MonsterHPTotal = floor(pow(Lv0[0], $hp))", {"hp": NUMBER})
SCALED_EXP = ("$_.h.ExpGiven = floor($times * pow(Lv0[0], $power))", {"times": NUMBER, "power": NUMBER})
#: The Mob Cosplay Craze splice of a hat into a monster's drops.
HATS_BONUS = ('Ninja("EmporiumBonus", $bonus, 0) == 1', {"bonus": COUNT})
HATS_LOOP = ("$count > $_", {"count": COUNT})
HATS_OWNED = ("engine.contains(Ninja[$slot], $owned + $_)", {"slot": COUNT, "owned": Text()})
HATS_ITEM = ("DNSM.h.AddLewtzL.push($prefix + round($first + $_))", {"prefix": Text(), "first": COUNT})
HATS_CHANCE = (
    "$_ == $special ? DNSM.h.AddLewtzL.push($special_chance) : DNSM.h.AddLewtzL.push(pow($ratio, $_) * $base)",
    {"special": COUNT, "special_chance": NUMBER, "ratio": NUMBER, "base": NUMBER},
)
HATS_PUSH = "DNSM.h.AddLewtzL.push($pushed)"
HATS_LIST = ("CustomLists.h.RANDOlist[$list][$_]", {"list": COUNT})
#: A drop only while the player holds none.
UNLESS_HELD = (
    "$_._MonsterType == $monster && (engine.contains(InventoryOrder, $item) || DropSomething($item, $quantity, $$$))",
    {"monster": Text(), "item": Text(), "quantity": NUMBER},
)
#: An NPC fight's first meeting: the node it is fought on, and what it hands over.
MEETING = ("$_._PlayerNode == $node ? engine.runLater(200, $_, $$$) : $_", {"node": COUNT})
HANDED = ("DropSomething($item, $quantity, $$$)", {"item": Text(), "quantity": NUMBER})
#: The damage a monster deals, in ``MonsterDamage``.
DAMAGE_TIMES = ("$_ = $_ - pow(DNSM.h.MonsterDmgRedux2, $power) * $times", {"power": NUMBER, "times": NUMBER})
DAMAGE_SCALE = (
    "DNSM.h.MonsterDmgRedux = $_ / max(DNSM.h.MonsterDmgRedux2 / max($_, 1) * (pow(DNSM.h.MonsterDmgRedux2, $scale)"
    " / $divide) + 1, 1)",
    {"scale": NUMBER, "divide": NUMBER},
)
DAMAGE_FLOOR = ("$zero > DNSM.h.MonsterDmgRedux && (DNSM.h.MonsterDmgRedux = 0)", {"zero": NUMBER})


def _on(wanted: tuple[str, dict[str, Any]], node: Canon) -> dict[str, Any] | None:
    return read_on(wanted[0], node, wanted[1])


def _first(wanted: tuple[str, dict[str, Any]], nodes: Any) -> dict[str, Any] | None:
    return next((found for one in nodes if (found := _on(wanted, one)) is not None), None)


def _ordered(node: Canon) -> list[Canon]:
    return sorted(node.walk(), key=lambda one: one.start)


def _around(node: Node, kind: str) -> Node | None:
    found = node.parent
    while found is not None and found.type != kind:
        found = found.parent
    return found


def _crystal(root: Node, source: bytes) -> dict[str, Any]:
    for one in occurrences(root, source, Literal("CurrentMap")):
        spawned = climb(one, READ_THROUGH)
        block = _around(one, "statement_block")
        if block is None or read_on(CRYSTAL_NAME[0], canonical_of(spawned), CRYSTAL_NAME[1]) is None:
            continue
        tree = _ordered(canonical_of(block))
        head = next(((node, named) for node in tree if (named := _on(CRYSTAL, node)) is not None), None)
        if head is None:
            continue
        window = [node for node in tree if node.kind == "assign" and head[0].end <= node.start < head[0].end + REWRITE_WITHIN]
        named = head[1]
        assert named is not None
        found: dict[str, Any] = {"prefix": named["prefix"], "maps_per_world": named["per"]}
        for name, wanted in CRYSTAL_RULES.items():
            holes: dict[str, Any] = {"value": NUMBER, "bonus": Text()}
            read = _first((wanted, holes), window)
            if read is None:
                raise FactNotFound(f"crystal: no {name} rule in the rewrite")
            found[name] = read["value"]
            if name == "exp":
                found["exp_bonus"] = read["bonus"]
        return found
    raise FactNotFound("crystal: the spawn is not where it was")


def _player_scaled(root: Node, source: bytes) -> dict[str, Any]:
    monsters: list[str] = []
    formulas = set()
    seen: set[tuple[int, int]] = set()
    for one in occurrences(root, source, Name("MonsterHPTotal")):
        listed = _around(one, "sequence_expression")
        if listed is None or (listed.start_byte, listed.end_byte) in seen:
            continue
        seen.add((listed.start_byte, listed.end_byte))
        items = list(canonical_of(listed).children)
        for at in range(2, len(items) - 2):
            hp, exp = _on(SCALED_HP, items[at]), _on(SCALED_EXP, items[at + 2])
            if hp is None or exp is None or read_on(DEFINED, items[at - 1], {}) is None \
                    or read_on(DEFINED, items[at + 1], {}) is None:
                continue
            named = [str(node.children[1].value) for node in _ordered(items[at - 2]) if node.kind == "assign"
                     and len(node.children) == 2 and node.children[0].label == "DummyText"
                     and node.children[1].kind == "str"]
            if not named:
                continue
            monsters += [name for name in named if name not in monsters]
            formulas.add((hp["hp"], exp["times"], exp["power"]))
    if not monsters or len(formulas) != 1:
        raise FactNotFound(f"player-scaled monsters: {len(monsters)} monsters, {len(formulas)} formulas")
    hp_power, exp_times, exp_power = formulas.pop()
    return {"monsters": monsters, "hp_power": hp_power, "exp_times": exp_times, "exp_power": exp_power}


def _ninja_hats(root: Node, source: bytes) -> dict[str, Any]:
    seen: set[tuple[int, int]] = set()
    for one in occurrences(root, source, Name("AddLewtzL")):
        statement = one
        while statement.parent is not None and not (
                statement.type == "if_statement" and _on(HATS_BONUS, canonical_of(
                    statement.child_by_field_name("condition") or statement)) is not None):
            statement = statement.parent
        if statement.type != "if_statement" or (statement.start_byte, statement.end_byte) in seen:
            continue
        seen.add((statement.start_byte, statement.end_byte))
        tree = canonical_of(statement)
        nodes = _ordered(tree)
        bonus = _on(HATS_BONUS, tree.children[0])
        loop = next((node for node in nodes if node.kind == "for"), None)
        count = _first(HATS_LOOP, loop.children) if loop is not None else None
        owned, item, chance, listed = (_first(wanted, nodes) for wanted in (HATS_OWNED, HATS_ITEM, HATS_CHANCE, HATS_LIST))
        quantity = _quantity(nodes)
        if None in (bonus, count, owned, item, chance, listed, quantity):
            continue
        assert bonus and count and owned and item and chance and listed
        return {
            "emporium_bonus": bonus["bonus"], "count": count["count"], "owned_slot": owned["slot"],
            "owned_prefix": owned["owned"], "item_prefix": item["prefix"], "first": item["first"],
            "base": chance["base"], "ratio": chance["ratio"],
            "overrides": [{"index": chance["special"], "chance": chance["special_chance"]}],
            "quantity": quantity, "monster_list": listed["list"],
        }
    raise FactNotFound("ninja hats: the Mob Cosplay Craze splice is not the shape it was")


def _quantity(nodes: list[Canon]) -> float | None:
    """The number pushed just before the drop's ``"N/A"``."""
    for listed in (node for node in nodes if node.kind == "seq"):
        items = list(listed.children)
        for at in range(1, len(items)):
            last = read_on(HATS_PUSH, items[at], {"pushed": Text()})
            if last is not None and last["pushed"] == "N/A":
                before = read_on(HATS_PUSH, items[at - 1], {"pushed": NUMBER})
                return before["pushed"] if before is not None else None
    return None


def _code_drops(root: Node, source: bytes) -> list[dict[str, Any]]:
    unless_held = []
    for one in occurrences(root, source, Literal("InventoryOrder")):
        held = climb(one, frozenset({"member_expression", "call_expression", "arguments"}))
        either = climb(held, frozenset({"parenthesized_expression"})).parent
        group = climb(either, frozenset({"parenthesized_expression"})) if either is not None else None
        test = group.parent if group is not None else None
        if either is None or either.type != "binary_expression" or _operator(either) != "||" \
                or test is None or test.type != "binary_expression" or _operator(test) != "&&":
            continue
        found = _on(UNLESS_HELD, canonical_of(test))
        if found is not None:
            unless_held.append(found)
    drops: list[dict[str, Any]] = [
        {"monster": one["monster"], "item": one["item"], "quantity": one["quantity"], "chance": 1.0,
         "condition": "none_held"}
        for one in unless_held
    ]
    meeting = []
    seen: set[tuple[int, int]] = set()
    for one in occurrences(root, source, Literal("NPCdialogue")):
        statement = _around(one, "if_statement")
        condition = statement.child_by_field_name("condition") if statement is not None else None
        if statement is None or condition is None or (statement.start_byte, statement.end_byte) in seen \
                or not condition.start_byte <= one.start_byte < condition.end_byte:
            continue
        seen.add((statement.start_byte, statement.end_byte))
        npc = _unmet(canonical_of(condition))
        if npc is None:
            continue
        tree = canonical_of(statement)
        for node in _ordered(tree.children[1]):
            fought = _on(MEETING, node) if node.kind == "ternary" else None
            handed = _first(HANDED, _ordered(node.children[1])) if fought is not None else None
            if fought is not None and handed is not None:
                meeting.append({"monster": npc, "item": handed["item"], "quantity": handed["quantity"], "chance": 1.0,
                                "condition": "first_meeting", "node": fought["node"]})
                break
    drops += meeting
    if not unless_held or not meeting:
        raise FactNotFound(f"code drops: {len(unless_held)} held-once drops, {len(meeting)} meeting grants")
    return drops


def _operator(node: Node) -> str:
    found = node.child_by_field_name("operator")
    return found.type if found is not None else ""


def _unmet(test: Canon) -> str | None:
    """The NPC of ``NPCdialogue.h.NPC == 0``, or None for another test."""
    if test.kind != "binary" or test.label != "==" or len(test.children) != 2:
        return None
    read = next((one for one in test.children if one.kind == "member"), None)
    zero = next((one for one in test.children if number_of(one) == 0), None)
    holder = read.children[0] if read is not None and read.children else None
    if read is None or zero is None or holder is None or holder.label != "h" or not holder.children \
            or holder.children[0].label != "NPCdialogue":
        return None
    return read.label


def _damage(root: Node, source: bytes) -> dict[str, float]:
    nodes = _ordered(canonical_of(function_body(root, source, "MonsterDamage")))
    times, scale, floor = (_first(wanted, nodes) for wanted in (DAMAGE_TIMES, DAMAGE_SCALE, DAMAGE_FLOOR))
    if times is None or scale is None or floor is None:
        raise FactNotFound("damage: MonsterDamage is not the shape it was")
    return {"defence_times": times["times"], "defence_power": times["power"], "scale_power": scale["scale"],
            "scale_divide": scale["divide"], "zero_below": floor["zero"]}


def read_enemy_rules(root: Node, source: bytes) -> Record:
    """The five rules above.

    Raises:
        FactNotFound: If any rule is missing or not the shape above.
    """
    return {
        "damage": _damage(root, source),
        "crystal": _crystal(root, source),
        "player_scaled": _player_scaled(root, source),
        "ninja_hats": _ninja_hats(root, source),
        "code_drops": _code_drops(root, source),
    }


ENEMY_RULES = Fact(
    name="enemy_rules",
    at=WHOLE_FILE,
    about="the damage a monster deals, crystal and player-scaled monster stats, the ninja-hat drops, and drops handed over by code",
    read=read_enemy_rules,
    gives=EnemyRules,
    publish=OneRow("enemies", place=Place("Enemies")),
)
