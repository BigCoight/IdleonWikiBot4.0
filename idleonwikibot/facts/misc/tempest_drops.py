"""What a monster drops in Tempest Form, which the game keeps in code.

``_customBlock_Windwalker``, each rule reading ``t``, the quantity of the
monster's first drop (``MonsterDrops[mob][0][2]``, its coins)::

    "CompassDustType":    145e3==⌊t⌋||72e3==⌊t⌋||... ? 0 : 310==⌊t⌋||... ? 1 : ... :
                          5e3<=t ? Math.min(⌊t/35⌋%4,3) : 1e3<=t ? Math.min(⌊t/35⌋%3,2) : 350<=t ? ... : 0
    "CompassDustQTYbase": 3<=TYPE ? Math.pow(Math.max(1,t-4999)/3,.9) : ... : Math.pow(Math.max(1,t)/2,.9)
    "TempestWepDrop":     5>⌊t/3⌋%16 ? (unlocked ? ⌊t/3⌋%16 : -1) : 670==t||... ? 4 : 1850==t||... ? 3 : -1
    "TempestRingDrop":    9>⌊t/2⌋%42 ? (unlocked ? ⌊t/2⌋%42 : -1) : 460==t||... ? 3 : -1
    "MobWeakness":        Math.round(t/17)%4
    "TempestWepDropChance" 625e-6 * ...,  "TempestRingDropChance" 5e-4 * ...,
    "TempestStoneDropChance" .0025 * ..., "TempestNovadustChance" 1e-4 * ...,
    "TempestMedallionDropChance" ... * 1/(5e3*Math.pow(1+⌊MAP/50⌋,3))
    AFK info:             "FIGHTING"==AFKtype ? (Defence/2, 1.5*Defence)      (accuracy for 5% and 100% to hit)

(``⌊⌋`` Math.floor.) A dust type is the one whose listed quantities hold ``t``,
else the first range ``t`` reaches: ``⌊t / per⌋ % modulo``, at most ``most``;
its base quantity ``((max(1, t - after)) / divide) ** power`` for the first of
``quantities`` its type reaches. A weapon (``EquipmentBowsTempest<n>``) or ring
(``EquipmentRingsTempest<n>``) is ``⌊t / per⌋ % modulo`` below ``below``, else
the one whose listed quantities hold ``t``, else none. Chances are before the
player's own bonuses; a medallion's is ``1 / (medallion_base * (1 + ⌊map /
medallion_per⌋) ** medallion_power)``. The accuracy a fighting monster needs
is its defence over ``accuracy_low_divide`` to hit 5% of the time, times
``accuracy_high_times`` to hit always.

The chains are read link by link on the canonical tree; a chance is the number
its rule's product starts with, as the bundle writes it.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import function_body, literal
from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    OneRow,
    Record,
)
from idleonwikibot.core.extract.rule_expressions import find_branch
from idleonwikibot.core.logic.canonical import Canon, text
from idleonwikibot.facts.shapes.anchors import Literal, canonical_of
from idleonwikibot.facts.shapes.holes import HoleRefused, Int, Number, Within
from idleonwikibot.facts.shapes.links import keyed_links, kind_rule, merged, read_on
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.models.enemies.tempest_drops import TempestDrops
from idleonwikibot.repos._core.places import Place

#: The dispatch function every rule here is a branch of.
BLOCK = "Windwalker"
NUMBER = Number(-1e12, 1e12)
COUNT = Int(0, 9999)


def _branch(root: Node, source: bytes, key: str) -> Node:
    """The expression the branch ``key`` returns, on the syntax tree.

    Raises:
        FactNotFound: If the branch is missing or returns nothing.
    """
    node = find_branch(function_body(root, source, BLOCK), source, key).body
    while node.type == "statement_block" and len(node.named_children) == 1:
        node = node.named_children[0]
    if node.type == "return_statement" and node.named_children:
        node = node.named_children[0]
    return node


def _dust_types(chain: Canon) -> dict[str, Any]:
    rule = kind_rule(chain)
    if rule is None or not rule["listed"] or not rule["ranges"]:
        raise FactNotFound(f"CompassDustType: another shape: {text(chain)[:120]}")
    return rule


def _dust_quantities(chain: Canon) -> list[dict[str, float]]:
    steps = []
    node = chain
    holes = {"type": NUMBER, "after": NUMBER, "divide": NUMBER, "power": NUMBER}
    while node.kind == "ternary" and len(node.children) == 3:
        test, arm, rest = node.children
        kind = read_on('Windwalker("CompassDustType", $_, 0) >= $type', test, holes)
        step = read_on("pow(max(1, $_ - $after) / $divide, $power)", arm, holes)
        if kind is None or step is None:
            break
        steps.append({"type_from": kind["type"], "after": step["after"], "divide": step["divide"], "power": step["power"]})
        node = rest
    last = read_on("pow(max(1, $_) / $divide, $power)", node, holes)
    if not steps or last is None:
        raise FactNotFound(f"CompassDustQTYbase: another shape: {text(chain)[:120]}")
    steps.append({"type_from": 0.0, "after": 0.0, "divide": last["divide"], "power": last["power"]})
    return steps


def _gear(chain: Canon, key: str) -> dict[str, Any]:
    head = read_on("$below > floor($_ / $per) % $modulo ? $_ : $_", chain, {"below": COUNT, "per": COUNT, "modulo": COUNT})
    if head is None or chain.kind != "ternary":
        raise FactNotFound(f"{key}: another shape: {text(chain)[:120]}")
    links, _rest = keyed_links(chain.children[2])
    return {"below": head["below"], "per": head["per"], "modulo": head["modulo"],
            "listed": merged(links, by_kind=False)}


def _chance(node: Node, source: bytes, key: str) -> float:
    """The number a rule's product starts with, as the bundle writes it."""
    while node.type == "binary_expression":
        operator, left = node.child_by_field_name("operator"), node.child_by_field_name("left")
        if operator is None or operator.type != "*" or left is None:
            break
        node = left
    if node.type != "number":
        raise FactNotFound(f"{key}: another shape")
    return float(literal(node, source))


#: The AFK info's accuracy: a fighting monster's defence over ``low``, times ``high``.
ACCURACY = Pieces(
    (Same("$_.push($_.h.Defence / $low), $_.push($_.h.Defence * $high)"),),
    holes={"low": NUMBER, "high": NUMBER}, anchor=Literal("FIGHTING"),
)
#: A medallion's chance's divisor.
MEDALLION = Within("1 / (pow(floor(CurrentMap / $per) + 1, $power) * $base)", {"per": COUNT, "power": NUMBER, "base": NUMBER})
#: Each chance, by its field and its branch.
CHANCES = (
    ("weapon_chance", "TempestWepDropChance"), ("ring_chance", "TempestRingDropChance"),
    ("stone_chance", "TempestStoneDropChance"), ("novadust_chance", "TempestNovadustChance"),
)


def read_tempest_drops(root: Node, source: bytes) -> Record:
    """The rules above.

    Raises:
        FactNotFound: If a rule is missing or not the shape above.
    """
    weakness = read_on("round($_ / $per) % $modulo", canonical_of(_branch(root, source, "MobWeakness")),
                     {"per": COUNT, "modulo": COUNT})
    try:
        medallion = MEDALLION.read(canonical_of(_branch(root, source, "TempestMedallionDropChance")))
    except HoleRefused:
        medallion = None
    if weakness is None or medallion is None:
        raise FactNotFound("MobWeakness or TempestMedallionDropChance: another shape")
    accuracy = ACCURACY(root, source)
    return {
        "dust_types": _dust_types(canonical_of(_branch(root, source, "CompassDustType"))),
        "dust_quantities": _dust_quantities(canonical_of(_branch(root, source, "CompassDustQTYbase"))),
        "weapons": _gear(canonical_of(_branch(root, source, "TempestWepDrop")), "TempestWepDrop"),
        "rings": _gear(canonical_of(_branch(root, source, "TempestRingDrop")), "TempestRingDrop"),
        "weakness_per": weakness["per"],
        "weakness_modulo": weakness["modulo"],
        **{name: _chance(_branch(root, source, key), source, key) for name, key in CHANCES},
        "medallion_base": medallion["base"],
        "medallion_per": medallion["per"],
        "medallion_power": medallion["power"],
        "accuracy_low_divide": accuracy["low"],
        "accuracy_high_times": accuracy["high"],
    }


TEMPEST_DROPS = Fact(
    name="tempest_drops",
    at=WHOLE_FILE,
    about="what a monster drops in Tempest Form: dust, weapon and ring by its coins, and each drop's chance",
    read=read_tempest_drops,
    gives=TempestDrops,
    publish=OneRow("tempest", place=Place("Enemies")),
)
