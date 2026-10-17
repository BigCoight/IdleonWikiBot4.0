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
1.22: 72 blocks holding the 379 rules that combine terms which index game rows.
A block added to the game later is not read until it is added to
:data:`STAT_BLOCKS`; the patch report's new-block list is where it shows.

**One branch that cannot be read does not refuse the others.** A stat block
holds dozens of branches and a few are guarded by more than their key; those
are kept under ``refused`` with the reason, so the repository reports them by
name instead of losing the whole block. A branch that sets values instead of
returning one is kept, with ``expression`` None. A block
whose function is not defined at all is refused the same way. The fact itself
refuses only when nothing at all could be read.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import matches, text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.locate import Definition
from idleonwikibot.core.extract.rule_expressions import rule_of_branch
from idleonwikibot.core.extract.shared_statements import shared_for, shared_statements
from idleonwikibot.core.logic.dispatch import Branch, scan
from idleonwikibot.facts.world7.table_rules import function_rule
from idleonwikibot.models.base import Model

#: The ``_customBlock_`` functions that compute stats, by their name without the
#: prefix. Measured on 1.22 as the blocks holding a rule with two or more terms
#: that index game rows, plus ``GoldFoodBonuses``, whose loop multiplies every
#: golden food, and ``DamageMultipliers``, whose ``Boss`` branch the damage
#: code multiplies a hit on a boss by.
STAT_BLOCKS: tuple[str, ...] = (
    "AFKgainrates", "AFKgains", "ActionWaitTime", "AnvilProduceStats",
    "ArbitraryCode", "ArcaneType", "AtomCollider", "AutoRespawnTime", "Breeding",
    "Bubbastuff", "CastAttackofID1", "CauldronStats", "CookingR", "CreateDmgPixel",
    "CritChance", "CritDamage", "DamageDealed", "DamageMultipliers", "DealDmgToPlayer", "Divinity",
    "Dreamstuff", "DungeonCalc", "DungeonStat", "EXPconverter", "ExpMulti",
    "FarmingStuffs", "FoodBonuses", "ForgeStats", "Gallery", "GamingStatType",
    "GetBuffBonuses", "GetSetBonus", "GoldFoodBonuses", "Holes", "Holes2",
    "HourlyKillRate", "JellyOperation", "Labb", "MainframeBonus", "MaxCapacity",
    "MenagerieStuff", "Minehead", "MonsterDamage", "Ninja", "PetStuff", "PlayerAccTot", "PlayerHPmax",
    "PlayerMPmax", "PlayerSpeedBonus", "Refinery", "ResearchStuff", "RoyalG",
    "RunCodeOfTypeXforThingY", "Sailing", "Shrine", "SkillStats", "Spelunk",
    "StampBonusOfTypeX", "StampCostss", "Summoning", "Summoning2", "SushiStuff",
    "TalentCalc", "TalentEnh", "Thingies", "TotalStats", "TotalTalentPoints",
    "TrappingStuffs", "Windwalker", "WorkbenchStuff", "WorshipStuff",
    "afkAttackBonses", "performETCaction", "prayersReal", "skillstats2",
)


#: Every ``_customBlock_<name> = function (...) {...}`` in the bundle, in one query.
_FUNCTIONS = (
    "((assignment_expression left: (member_expression property: (property_identifier) @name)"
    " right: (function_expression body: (statement_block) @body)))"
)
#: What a block's name starts with.
BLOCK = "_customBlock_"


def function_bodies(root: Node, source: bytes) -> dict[str, Node]:
    """Each block's body by its name without the prefix; the longest if several,
    as :func:`facts.world7.table_rules.function_body` chooses. One query over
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


def block_rules(body: Node, source: bytes, block: str) -> tuple[dict[str, object], dict[str, str]]:
    """Every readable branch of one block, and the reason each other one is not.

    A block with no dispatch is one rule, filed under the block's own name, as
    the logic pages file it (``CritChance.CritChance``). A branch that reads a
    total the block computes before its branches (``AFKgainzzALL``) carries the
    statements that compute it, ahead of its own (:mod:`shared_statements`).
    """
    rules: dict[str, object] = {}
    refused: dict[str, str] = {}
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
    for branch in dispatch.taken:
        try:
            rule = rule_of_branch(branch, source)
        except FactNotFound:
            rule = _setting_rule(branch, source)
        said = [*branch.prelude, branch.body] if isinstance(rule, dict) else []
        before = shared_for(shared, branch.key, branch.body.start_byte, said, param, source)
        if before and isinstance(rule, dict):
            rule = {**rule, "statements": [*before, *rule.get("statements", [])]}
        rules[branch.key] = rule
    return rules, refused


def _setting_rule(branch: Branch, source: bytes) -> dict[str, object]:
    """A branch that sets its values rather than returning one.

    ``AFKgains("MINING")`` writes the gain into the ``DNSM`` table and returns
    nothing, and its terms are the stat as surely as a returned formula's. The
    whole body is kept as statements and ``expression`` is None, so nothing
    reads a value that was never returned.
    """
    statements = [text_of(one, source) for one in branch.prelude]
    statements.append(text_of(branch.body, source))
    return {"inputs": list(branch.params), "statements": statements, "expression": None}


def _read(root: Node, source: bytes) -> Record:
    blocks: dict[str, dict[str, object]] = {}
    refused: dict[str, str] = {}
    bodies = function_bodies(root, source)
    for block in STAT_BLOCKS:
        body = bodies.get(block)
        if body is None:
            refused[block] = f"_customBlock_{block} is not defined as a function"
            continue
        blocks[block], skipped = block_rules(body, source, block)
        refused.update(skipped)
    if not blocks:
        raise FactNotFound("none of the stat blocks is defined")
    return {"blocks": blocks, "refused": refused}


class StatRule(Model):
    """One value of ``StatFormulasRecord.blocks``, by its key."""

    inputs: list[str]
    statements: list[str]
    expression: str | None


class StatFormulasRecord(Model):
    """The ``stat_formulas`` record."""

    blocks: dict[str, dict[str, StatRule]]
    refused: dict[str, str]


STAT_FORMULAS = Fact(
    name="stat_formulas",
    at=WHOLE_FILE,
    about="every branch of the blocks that compute a stat, for the terms that feed it",
    read=_read,
    gives=StatFormulasRecord,
)
