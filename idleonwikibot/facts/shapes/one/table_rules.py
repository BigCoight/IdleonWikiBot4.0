"""The rules behind the tables the game derives by formula, one fact per system.

Each fact stores the game's own expressions (:mod:`core.extract.rule_expressions`)
for a repository to run (:mod:`repos.code_rules`). A rule is one of three
shapes:

- **a dispatch branch**, ``if ("NewCaptBoatSlot" == e) return ...``, read by
  :func:`~core.extract.rule_expressions.rules_fact`;
- **a whole function**, ``_customBlock_getLOG = function (e) { return ... }``,
  read by :func:`function_rule`;
- **one sub-expression of a larger one**, where the table is a single term of
  what the game computes -- the egg's ``Math.pow(1.85, Breeding[0][0])`` inside
  the Breeding EXP it gives -- read by :func:`sub_expression`, which names the
  term by what it reads and refuses unless exactly one expression matches.
"""

from __future__ import annotations

from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    Run,
    function_body,
    matches,
)
from idleonwikibot.core.extract.facts import (
    Record,
    exactly_one,
)
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.nodes import own_text
from idleonwikibot.core.extract.rule_expressions import (
    branch_node,
    branch_rule,
)
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.composite import Within
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.rules import (
    sub_expression,
)
from idleonwikibot.facts.shapes.values import dug, entries, table


@dataclass(frozen=True, eq=False)
class EggRules:
    """The three terms an egg's rarity enters.

    - ``exp``: ``Math.pow(1.85, Breeding[0][0])`` in ``ActionBlock("GiveBreedEXP")``,
      the rarity of the egg in the first slot;
    - ``rank_up``: ``Math.pow(.3 + .005*Breeding[2][5], 1 + Breeding[0][o])``,
      the chance an egg in slot ``o`` rises a rarity when a new one is laid,
      with the slot's variable as its input;
    - ``power``: ``.2*i + .3*Math.floor((i+1)/4) + 1`` of
      ``Breeding("PetQTYonBreed")``, where ``i``, the branch's second input, is
      the rarity. The branch around it rolls a random factor, so the term is
      stored alone.

    Raises:
        FactNotFound: If a term is not found exactly once.

    Compared and hashed as itself.
    """

    def __call__(self, node: Node, source: bytes) -> Record:
        return _read_egg_rules(node, source)


@dataclass(frozen=True, eq=False)
class KillroyRules:
    """Killroy Prime's percent, and the share of it damage takes.

    ``damage`` is ``Math.min(2, RiftStuff("KillroyDMG", 0) / 100)``, which
    ``DamageDealed`` adds to 1: the percent counts in damage up to 200.

    Compared and hashed as itself.
    """

    def __call__(self, node: Node, source: bytes) -> Record:
        return _read_killroy_rules(node, source)


@dataclass(frozen=True, eq=False)
class AnvilRules:
    """An Anvil point's cost in monster drops, and the most points drops buy.

    ``AnvilProduceStats("Costs2")`` is the next point's cost with ``AnvilPAstats[2]``
    points bought; the production screen buys one only while
    ``cap > AnvilPAstats[2]``, read as ``cap``.

    Raises:
        FactNotFound: If the branch is missing or the cap is not written once.

    Compared and hashed as itself.
    """

    def __call__(self, node: Node, source: bytes) -> Record:
        return _read_anvil_rules(node, source)


@dataclass(frozen=True, eq=False)
class HarvestRules:
    """The chance to harvest a node, and the items one hit gives.

    ``ChanceToHarvest`` divides the skill's efficiency by the node's defence into
    ``DummyNumbersStatManager.Chnc2HarvDN`` and returns
    ``.25 <= DN ? Math.min(1.512*(DN - .0763)/(DN + 5), 1) : 0``; that last
    term is stored alone (the division before it assigns with ``/=``). Each
    ``<Skill>OreValue`` returns ``Math.floor(Math.max(Math.pow(i/(10*Defence),
    .25 + Prowess), 1) ...)``, stored with the efficiency local ``i`` as its input.
    ``Spelunk("SpelunkingOreValue")`` is the same term, its efficiency local the
    input in the same way.

    Raises:
        FactNotFound: If a term is not found exactly once.

    Compared and hashed as itself.
    """

    def __call__(self, node: Node, source: bytes) -> Record:
        return _read_harvest_rules(node, source)


def _read_egg_rules(root: Node, source: bytes) -> Record:
    action = function_body(root, source, "ActionBlock")
    breeding = function_body(root, source, "Breeding")
    exp = sub_expression(
        action, source, "GiveBreedEXP's rarity term",
        ("Math", ".", "pow", "(", "1.85", ","), ("Breeding", '"', ")", "[", "0", "]", "[", "0"),
    )
    rank_up = sub_expression(
        root, source, "the rarity rank-up chance",
        ("Math", ".", "pow", "(", ".3", "+", ".005", "*"), ("Breeding", '"', ")", "[", "2", "]", "[", "5"),
    )
    power = table(branch_rule(breeding, source, "PetQTYonBreed"))
    inputs = entries(power, "inputs")
    rarity = dug(inputs[1], str) if len(inputs) > 1 else "i"
    factor = sub_expression(
        breeding, source, "PetQTYonBreed's rarity factor",
        ("(", ".2", "*", rarity, "+", ".3", "*", "Math", ".", "floor"), kind="parenthesized_expression",
    )
    rules: dict[str, Json] = {
        "exp": {"inputs": [], "statements": [], "expression": exp},
        "rank_up": {
            "inputs": [*_indexes_of(rank_up, '"Breeding")[0]')],
            "statements": [],
            "expression": rank_up,
        },
        "power": {"inputs": power["inputs"], "statements": [], "expression": factor},
    }
    return {"block": "Breeding", "rules": rules}


def _indexes_of(expression: str, owner: str) -> list[str]:
    """The locals ``expression`` indexes ``owner`` with, as ``owner[o]`` reads ``o``.

    A term the facts pass cuts out of a loop reads the loop's variable, whose
    name the minifier chose; the rule names it as an input so the repository
    binds it by position.
    """
    tree = parse(f"({expression});".encode())
    found: list[str] = []
    for one in matches(tree.root_node, "(subscript_expression object: (_) @owner index: (identifier) @index)"):
        name = own_text(one["index"])
        if own_text(one["owner"]).endswith(owner) and name not in found:
            found.append(name)
    return found


def read_killroy_rule(body: Node, source: bytes) -> Record:
    """``Math.floor(Math.pow(KilRoDmg, .4))``: Killroy Prime's damage percent from total kills.

    The branch sums the kills into ``DNSM.KilRoDmg`` and replaces the sum with
    this; the branch's return reads the result back, so the rule is this
    expression and not the return.
    """
    rule = branch_rule(body, source, "KillroyDMG")
    expression = sub_expression(
        body, source, "KillroyDMG's rule", ("Math", ".", "floor", "(", "Math", ".", "pow", "("), ("KilRoDmg",)
    )
    return {
        "block": "RiftStuff",
        "rules": {"KillroyDMG": {**table(rule), "expression": expression}},
    }


def _read_killroy_rules(root: Node, source: bytes) -> Record:
    found = table(read_killroy_rule(function_body(root, source, "RiftStuff"), source))
    damage = sub_expression(
        root, source, "Killroy's damage term", ("Math", ".", "min", "(", "2", ","), ("KillroyDMG",)
    )
    table(found["rules"])["damage"] = {"inputs": [], "statements": [], "expression": damage}
    return found


#: The anvil's purchase with monster drops: it buys only below this many points.
ANVIL_CAP = Collect(
    "$cap > AnvilPAstats[2] && $buys",
    holes={"cap": Int(), "buys": Within('RunCodeOfType("Costs2TypeAnvilPA")', {})},
    anchor=Literal("Costs2TypeAnvilPA"),
    least=0,
)


def _read_anvil_rules(root: Node, source: bytes) -> Record:
    caps = {one.found.values["cap"] for one in ANVIL_CAP.entries(root, source)}
    exactly_one(caps, "the anvil's drop purchase cap")
    body = function_body(root, source, "AnvilProduceStats")
    return {"block": "AnvilProduceStats", "rules": {"Costs2": branch_rule(body, source, "Costs2")},
            "cap": caps.pop()}


#: The skills whose node gives more than one item a hit, by ``SkillStats``' branch.
ORE_VALUES = ("MiningOreValue", "ChoppinOreValue", "CatchingOreValue")
#: Spelunking's, a branch of `Spelunk` rather than of `SkillStats`.
SPELUNKING_ORE_VALUE = "SpelunkingOreValue"
#: An ore value's items a hit: ``Math.floor(Math.max(Math.pow(...``.
ITEMS_A_HIT: Run = ("Math", ".", "floor", "(", "Math", ".", "max", "(", "Math", ".", "pow", "(")


def _read_harvest_rules(root: Node, source: bytes) -> Record:
    harvest = branch_node(function_body(root, source, "RunCodeOfTypeXforThingY"), source, "ChanceToHarvest")
    chance = sub_expression(
        harvest, source, "the chance to harvest", ("1.512",), kind="ternary_expression", anchored=False
    )
    rules: dict[str, Json] = {"ChanceToHarvest": {"inputs": [], "statements": [], "expression": chance}}
    stats = function_body(root, source, "SkillStats")
    for key in ORE_VALUES:
        value = sub_expression(
            branch_node(stats, source, key), source, f"{key}'s items a hit", ITEMS_A_HIT,
        )
        local = value[len("Math.floor(Math.max(Math.pow("):].split("/", 1)[0]
        rules[key] = {"inputs": [local], "statements": [], "expression": value}
    spelunk = sub_expression(
        branch_node(function_body(root, source, "Spelunk"), source, SPELUNKING_ORE_VALUE), source,
        "SpelunkingOreValue's items a hit", ITEMS_A_HIT,
    )
    local = spelunk[len("Math.floor(Math.max(Math.pow("):].split("/", 1)[0]
    rules[SPELUNKING_ORE_VALUE] = {"inputs": [local], "statements": [], "expression": spelunk}
    return {"block": "SkillStats", "rules": rules}
