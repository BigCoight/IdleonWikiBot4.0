"""The game's stat formulas, stored whole so a repository can read their terms.

A stat the player sees -- Mining Efficiency, Drop Rate, Sigil Speed -- is the
value of one branch of a ``_customBlock_`` dispatch function, or of a whole
function where the block has no dispatch (``_customBlock_CritChance``). Its
formula is a sum and product of *terms*: a stamp's bonus by its key
(``StampBonusOfTypeX("BaseMinEff")``), a talent by its number, a bubble by its
key in the ``DNSM`` table, another stat (``SkillStats("AllEfficiencies")``).
:mod:`core.bonuses.terms` reads those terms; this stores the code they are read
from, as every rules fact stores its branches
(:mod:`core.extract.rule_expressions`).

**The blocks are the ones where two or more bonus sources meet**, measured on
1.22: 72 blocks holding the 379 rules that combine terms which index game rows
(:data:`STAT_BLOCKS`), **and every block those call, to the last one called**:
a term's call (``ArcadeBonus(3)``, ``RiftStuff("RiftSkillBonus", 2)``) is read
in the code it runs. A block that hands every key it has no branch for to
another block with its own arguments (``Holes`` ends ``: Holes2(e, t, i)``) is
kept in ``hands_on``, so ``Holes("GambitBonuses")`` is read as ``Holes2``'s
branch (:func:`rule_of`).

**One branch that cannot be read does not refuse the others.** A stat block
holds dozens of branches and a few are guarded by more than their key; those
are kept under ``refused`` with the reason, so the repository reports them by
name instead of losing the whole block. A branch that sets values instead of
returning one is kept, with ``expression`` None. A block
whose function is not defined at all is refused the same way. The fact itself
refuses only when nothing at all could be read.
"""

from __future__ import annotations

from collections.abc import Container, Mapping

from tree_sitter import Node

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.code_literals import matches, text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import Definition
from idleonwikibot.core.extract.rule_expressions import function_body, rule_of_branch
from idleonwikibot.core.extract.shared_statements import shared_for, shared_statements
from idleonwikibot.core.logic.dispatch import Branch, scan
from idleonwikibot.facts.shapes.rules import function_rule
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The ``_customBlock_`` functions that compute stats, by their name without the
#: prefix. Measured on 1.22 as the blocks holding a rule with two or more terms
#: that index game rows, plus ``GoldFoodBonuses``, whose loop multiplies every
#: golden food, ``DamageMultipliers``, whose ``Boss`` branch the damage
#: code multiplies a hit on a boss by, and ``TowerStats``, whose ``damage``
#: branch is every worship tower's hit.
STAT_BLOCKS: tuple[str, ...] = (
    "AFKgainrates", "AFKgains", "ActionWaitTime", "AnvilProduceStats",
    "ArbitraryCode", "ArcaneType", "AtomCollider", "AutoRespawnTime", "Breeding",
    "Bubbastuff", "CastAttackofID1", "CauldronStats", "CookingR", "CreateDmgPixel",
    "CritChance", "CritDamage", "DamageDealed", "DamageMultipliers", "DealDmgToPlayer", "Divinity",
    "Dreamstuff", "DungeonCalc", "DungeonStat", "EXPconverter", "ExpMulti",
    "FarmingStuffs", "FoodBonuses", "ForgeEtcDetails", "ForgeSpeeed", "ForgeStats", "Gallery", "GamingStatType",
    "GetBuffBonuses", "GetSetBonus", "GoldFoodBonuses", "Holes", "Holes2",
    "HourlyKillRate", "JellyOperation", "Labb", "MainframeBonus", "MaxCapacity",
    "MenagerieStuff", "Minehead", "MonsterDamage", "Ninja", "PetStuff", "PlayerAccTot", "PlayerHPmax",
    "PlayerMPmax", "PlayerSpeedBonus", "Refinery", "ResearchStuff", "RoyalG",
    "RunCodeOfTypeXforThingY", "Sailing", "Shrine", "SkillStats", "Spelunk",
    "StampBonusOfTypeX", "StampCostss", "Summoning", "Summoning2", "SushiStuff",
    "TalentCalc", "TalentEnh", "Thingies", "TotalStats", "TotalTalentPoints", "TowerStats",
    "TrappingStuffs", "Windwalker", "WorkbenchStuff", "WorshipStuff",
    "afkAttackBonses", "performETCaction", "prayersReal", "skillstats2",
)


#: The blocks whose branches are chosen by a number (``0 == e``, ``5 == e``), not a
#: string: each branch is its own rule, keyed by that number. Other functions
#: compare numbers for other reasons, so a block is listed here, never found.
NUMERIC_BLOCKS: tuple[str, ...] = ("ExpMulti", "ForgeStats")

#: The total a dispatch function computes ahead of its branches and every branch
#: reads, kept as a rule of its own: block -> (the rule's key, the branch whose
#: shared statements compute it, what it is). ``AFKgainrates`` adds the away
#: gain every skill shares into ``AFKgainzzALL``, and scales it by
#: ``AFKgainzzALLmulti``; the Mining branch reads exactly those two, so its
#: shared statements are the total's.
SHARED_TOTALS: dict[str, tuple[str, str, str]] = {
    "AFKgainrates": (
        "AllSkills", "Mining",
        'a.engine.getGameAttribute("DNSM").h.AFKgainzzALL*a.engine.getGameAttribute("DNSM").h.AFKgainzzALLmulti'),
}

#: The totals a block keeps in a ``DNSM`` attribute, worked out in a local ahead of its
#: branches, each kept as a rule of its own: block -> (the rule's key, the attribute).
#: ``GoldFoodBonuses`` multiplies every golden food by ``GfoodBonusMULTI``, which no branch
#: returns.
KEPT_TOTALS: dict[str, tuple[str, str]] = {"GoldFoodBonuses": ("GfoodBonusMULTI", "GfoodBonusMULTI")}

#: ``x.h.<attribute> = <local>``, and a local's declaration with its value.
_KEPT = ("((assignment_expression left: (member_expression property: (property_identifier) @attribute)"
         " right: (identifier) @local))")
_DECLARED = "((variable_declarator name: (identifier) @name value: (_) @value))"

#: Every ``_customBlock_<name> = function (...) {...}`` in the bundle, in one query.
_FUNCTIONS = (
    "((assignment_expression left: (member_expression property: (property_identifier) @name)"
    " right: (function_expression body: (statement_block) @body)))"
)
#: What a block's name starts with.
BLOCK = "_customBlock_"
#: A call of a block by its name, ``m._customBlock_Holes2(e, t, i)``.
_CALLS = ("((call_expression function: (member_expression property: (property_identifier) @name)"
          " arguments: (arguments) @arguments))")


def called_blocks(body: Node, source: bytes) -> dict[str, list[tuple[str, ...]]]:
    """Each block the body calls, without the prefix, with the arguments of each call as written."""
    found: dict[str, list[tuple[str, ...]]] = {}
    for one in matches(body, _CALLS):
        named = text_of(one["name"], source)
        if named.startswith(BLOCK):
            said = tuple(text_of(argument, source) for argument in one["arguments"].named_children)
            found.setdefault(named.removeprefix(BLOCK), []).append(said)
    return found


def hands_on(body: Node, source: bytes, block: str, called: dict[str, list[tuple[str, ...]]]) -> str | None:
    """The one other block this block calls with exactly its own parameters, in order: the block every key
    without a branch here goes on to. None where there is no such block, or several."""
    parameters = _definition(body, source).parameters
    found = {name for name, calls in called.items() if name != block and parameters and parameters in calls}
    return found.pop() if len(found) == 1 else None


def function_bodies(root: Node, source: bytes) -> dict[str, Node]:
    """Each block's body by its name without the prefix; the longest if several,
    as :func:`core.extract.code_literals.function_body` chooses. One query over
    the bundle, not one per block: a query over the whole tree is most of the
    cost of reading a block.
    """
    found: dict[str, Node] = {}
    for one in matches(root, _FUNCTIONS):
        named = text_of(one["name"], source)
        if not named.startswith(BLOCK):
            continue
        name = named.removeprefix(BLOCK)
        body = one["body"]
        held = found.get(name)
        if held is None or body.end_byte - body.start_byte > held.end_byte - held.start_byte:
            found[name] = body
    return found


def _definition(body: Node, source: bytes) -> Definition:
    function = body.parent
    parameters = function.child_by_field_name("parameters") if function else None
    if parameters is None:
        raise FactNotFound("the block's body is not a function's")
    return Definition(
        name="",
        owner="",
        body=body,
        parameters=tuple(text_of(one, source) for one in parameters.named_children),
        offset=body.start_byte,
    )


def _number_key(condition: Node | None, param: str, source: bytes) -> str | None:
    """``N`` of ``N == param`` (either way round, parentheses opened), as text."""
    node = condition
    while node is not None and node.type == "parenthesized_expression" and node.named_children:
        node = node.named_children[0]
    if node is None or node.type != "binary_expression":
        return None
    operator = node.child_by_field_name("operator")
    left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
    if operator is None or left is None or right is None or text_of(operator, source) not in ("==", "==="):
        return None
    for number, other in ((left, right), (right, left)):
        if number.type == "number" and text_of(other, source) == param:
            return text_of(number, source)
    return None


def numeric_branches(body: Node, source: bytes) -> dict[str, dict[str, Json]]:
    """Each branch of a block that is chosen by a number, by that number.

    Two shapes are read: a top-level ``if (N == e) { ...; return value }``, whose
    statements are the branch's own, and the chain the function returns,
    ``return N == e ? value : M == e ? value : …``, where a comma sequence ahead
    of a link (``(DNSM.x = 0, 1 == e ? …)``) holds statements that run for every
    link after it. The last link's fallback is no branch. A branch that is read
    twice keeps its first reading.
    """
    definition = _definition(body, source)
    if not definition.parameters:
        return {}
    param = definition.parameters[0]
    found: dict[str, dict[str, Json]] = {}

    def keep(key: str, statements: list[str], expression: Node) -> None:
        found.setdefault(key, {"inputs": [param], "statements": list(statements),
                               "expression": text_of(expression, source)})

    for statement in body.named_children:
        if statement.type == "if_statement":
            key = _number_key(statement.child_by_field_name("condition"), param, source)
            block = statement.child_by_field_name("consequence")
            if key is None or block is None or block.type != "statement_block":
                continue
            items = list(block.named_children)
            if items and items[-1].type == "return_statement" and items[-1].named_children:
                keep(key, [text_of(one, source) for one in items[:-1]], items[-1].named_children[0])
        elif statement.type == "return_statement" and statement.named_children:
            link = nodes.unwrapped(statement.named_children[0])
            ahead: list[str] = []
            while True:
                if link.type == "sequence_expression" and link.named_children:
                    ahead += [text_of(one, source) for one in link.named_children[:-1]]
                    link = nodes.unwrapped(link.named_children[-1])
                    continue
                if link.type != "ternary_expression":
                    break
                key = _number_key(link.child_by_field_name("condition"), param, source)
                value, rest = link.child_by_field_name("consequence"), link.child_by_field_name("alternative")
                if key is None or value is None or rest is None:
                    break
                keep(key, list(ahead), value)
                link = nodes.unwrapped(rest)
    return found


def kept_total(body: Node, source: bytes, attribute: str) -> str | None:
    """The value of the local a block stores in ``attribute``, as the bundle writes it: the
    declaration of that local nearest before the store. None where the block stores none."""
    stores = [one for one in matches(body, _KEPT) if text_of(one["attribute"], source) == attribute]
    if len(stores) != 1:
        return None
    local, at = text_of(stores[0]["local"], source), stores[0]["local"].start_byte
    declared = [one["value"] for one in matches(body, _DECLARED)
                if text_of(one["name"], source) == local and one["value"].end_byte <= at]
    return text_of(max(declared, key=lambda one: one.start_byte), source) if declared else None


def block_rules(body: Node, source: bytes, block: str) -> tuple[dict[str, Json], dict[str, str]]:
    """Every readable branch of one block, and the reason each other one is not.

    A block with no dispatch is one rule, filed under the block's own name, as
    the logic pages file it (``CritChance.CritChance``). A branch that reads a
    total the block computes before its branches (``AFKgainzzALL``) carries the
    statements that compute it, ahead of its own (:mod:`shared_statements`).
    """
    rules: dict[str, Json] = {}
    refused: dict[str, str] = {}
    if block in NUMERIC_BLOCKS:
        numbered = numeric_branches(body, source)
        if not numbered:
            refused[f"{block}.{block}"] = "no branch chosen by a number was read"
        return dict(numbered), refused
    dispatch = scan(_definition(body, source), source)
    for skipped in dispatch.refused:
        refused[f"{block}.{skipped.key}"] = skipped.reason
    if not dispatch.taken:
        try:
            rules[block] = function_rule(body, source)
        except FactNotFound as error:
            refused[f"{block}.{block}"] = str(error)
        return rules, refused
    definition = _definition(body, source)
    param = next((one for one in definition.parameters if one not in dispatch.taken[0].params), "")
    shared = shared_statements(body, param, source) if param else []
    totals: dict[str, list[str]] = {}
    for branch in dispatch.taken:
        try:
            rule = rule_of_branch(branch, source)
        except FactNotFound:
            rule = _setting_rule(branch, source)
        said = [*branch.prelude, branch.body] if isinstance(rule, dict) else []
        before = shared_for(shared, branch.key, branch.body.start_byte, said, param, source)
        totals[branch.key] = before
        if before and isinstance(rule, dict):
            rule = {**rule, "statements": [*before, *rule.get("statements", [])]}
        rules[branch.key] = rule
    if block in KEPT_TOTALS:
        key, attribute = KEPT_TOTALS[block]
        kept = kept_total(body, source, attribute)
        if kept is None or key in rules:
            refused[f"{block}.{key}"] = f"no one local stored in {attribute}, or {key} is a branch"
        else:
            rules[key] = {"inputs": [param], "statements": [], "expression": kept}
    if block in SHARED_TOTALS:
        key, donor, total = SHARED_TOTALS[block]
        if totals.get(donor) and key not in rules:
            rules[key] = {"inputs": [param], "statements": list(totals[donor]), "expression": total}
        else:
            refused[f"{block}.{key}"] = f"the {donor} branch shares no statements, or {key} is a branch"
    return rules, refused


def _setting_rule(branch: Branch, source: bytes) -> dict[str, Json]:
    """A branch that sets its values rather than returning one.

    ``AFKgains("MINING")`` writes the gain into the ``DNSM`` table and returns
    nothing, and its terms are the stat as surely as a returned formula's. The
    whole body is kept as statements and ``expression`` is None, so nothing
    reads a value that was never returned.
    """
    statements: list[Json] = [text_of(one, source) for one in branch.prelude]
    statements.append(text_of(branch.body, source))
    return {"inputs": list(branch.params), "statements": statements, "expression": None}


def rule_of(rules: Container[str], handed: Mapping[str, str], block: str, key: str) -> str | None:
    """The rule (``<block>.<key>``, one of ``rules``) a call of ``block`` with ``key`` runs, following ``handed``
    (`hands_on`) where the block has no such branch: ``Holes.GambitBonuses`` is ``Holes2.GambitBonuses``."""
    seen: set[str] = set()
    while block not in seen:
        seen.add(block)
        if f"{block}.{key}" in rules:
            return f"{block}.{key}"
        if block not in handed:
            return None
        block = handed[block]
    return None


def _read(root: Node, source: bytes) -> Record:
    blocks: dict[str, dict[str, Json]] = {}
    refused: dict[str, str] = {}
    handed: dict[str, str] = {}
    bodies = function_bodies(root, source)
    for block in STAT_BLOCKS:
        if block not in bodies:
            refused[block] = f"_customBlock_{block} is not defined as a function"
    waiting = [block for block in STAT_BLOCKS if block in bodies]
    while waiting:
        block = waiting.pop(0)
        if block in blocks:
            continue
        body = bodies[block]
        blocks[block], skipped = block_rules(body, source, block)
        refused.update(skipped)
        called = called_blocks(body, source)
        target = hands_on(body, source, block, called)
        if target is not None and target in bodies:
            handed[block] = target
        waiting += sorted(name for name in called if name in bodies and name not in blocks)
    if not blocks:
        raise FactNotFound("none of the stat blocks is defined")
    return {"blocks": dict(blocks), "refused": dict(refused), "hands_on": dict(handed)}


class StatRule(Model):
    """One value of ``StatFormulasRecord.blocks``, by its key."""

    inputs: list[str]
    statements: list[str]
    expression: str | None

    @property
    def code(self) -> str:
        """The rule's statements and expression, joined as the bundle runs them."""
        return function_body(self.statements, self.expression)


class StatFormulasRecord(Model):
    """The ``stat_formulas`` record."""

    blocks: dict[str, dict[str, StatRule]]
    refused: dict[str, str]
    #: Each block that hands a key it has no branch for on to another block, by its name.
    hands_on: dict[str, str] = {}

    def rule(self, block: str, key: str) -> StatRule | None:
        """The branch a call of ``block`` with ``key`` runs (:func:`rule_of`), or None."""
        found = rule_of({f"{name}.{one}" for name, held in self.blocks.items() for one in held},
                        self.hands_on, block, key)
        if found is None:
            return None
        name, _, one = found.partition(".")
        return self.blocks[name][one]


    def inputs(self) -> dict[str, list[str]]:
        """Each rule's inputs, by ``<block>.<key>``."""
        return {f"{block}.{key}": rule.inputs for block, rules in self.blocks.items() for key, rule in rules.items()}


STAT_FORMULAS = Fact(
    name="stat_formulas",
    at=WHOLE_FILE,
    about="every branch of the blocks that compute a stat, for the terms that feed it",
    read=_read,
    gives=StatFormulasRecord,
    place=Place("Bonus Index"),
)
