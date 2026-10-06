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

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import matches, text_of, text_of_bytes
from idleonwikibot.core.extract.facts import Fact, FactNotFound, Record
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.rule_expressions import (
    branch_node,
    branch_rule,
    rules_fact,
)


def function_rule(body: Node, source: bytes) -> dict[str, object]:
    """``{"inputs", "statements", "expression"}`` for a function that returns one value.

    Raises:
        FactNotFound: If the function's last statement is not a ``return`` of a value.
    """
    function = body.parent
    parameters = function.child_by_field_name("parameters") if function else None
    parts = body.named_children
    last = parts[-1] if parts else None
    if parameters is None or last is None or last.type != "return_statement" or not last.named_children:
        raise FactNotFound("the function does not end in a return of a value")
    return {
        "inputs": [text_of(one, source) for one in parameters.named_children],
        "statements": [text_of(one, source) for one in parts[:-1]],
        "expression": text_of(last.named_children[0], source),
    }


def sub_expression(
    root: Node, source: bytes, what: str, pattern: str, kind: str = "call_expression"
) -> str:
    """The one ``kind`` of expression under ``root`` whose text matches ``pattern``.

    ``pattern`` is a tree-sitter ``#match?`` regular expression over the node's
    own text -- it names the term by what it reads. Nested matches keep the
    innermost: the term, not the formula around it.

    Raises:
        FactNotFound: If no expression matches, or two different ones do.
    """
    found = {
        text_of(one["call"], source)
        for one in matches(root, f'(({kind}) @call (#match? @call "{pattern}"))')
    }
    innermost = {one for one in found if not any(other != one and other in one for other in found)}
    if len(innermost) != 1:
        raise FactNotFound(f"{what}: {len(innermost)} expressions match, not one")
    return innermost.pop()


def function_body(root: Node, source: bytes, block: str) -> Node:
    """The body of ``_customBlock_<block> = function (...) {...}``; the longest if several.

    Raises:
        FactNotFound: If no such function is defined.
    """
    found = matches(
        root,
        "((assignment_expression left: (member_expression property: (property_identifier) @name)"
        " right: (function_expression body: (statement_block) @body))"
        f' (#eq? @name "_customBlock_{block}"))',
    )
    if not found:
        raise FactNotFound(f"_customBlock_{block} is not defined as a function")
    return max((one["body"] for one in found), key=lambda body: body.end_byte - body.start_byte)


def _functions(name: str, blocks: tuple[str, ...], about: str) -> Fact:
    """A fact holding whole functions, read out of the whole bundle."""

    def read(root: Node, source: bytes) -> Record:
        rules = {block: function_rule(function_body(root, source, block), source) for block in blocks}
        return {"block": "", "rules": rules}

    return Fact(name=name, block=None, about=about, read=read)


EQUINOX_BAR = rules_fact(
    "equinox_bar_rule", "Dreamstuff", ("BarFillReq",),
    "the Equinox bar's fill requirement by total upgrade levels",
)
GAMING_RULES = rules_fact(
    "gaming_rules", "GamingStatType",
    ("ShellRankREQ", "FertilizerUpgCosts", "SproutValueBase", "SproutGrowthTime", "SproutCapacity"),
    "the evolutions each Elegant Seashell rank needs, and each Fertilizer upgrade's "
    "cost and effect by level",
)
SAILING_RULES = rules_fact(
    "sailing_rules", "Sailing", ("NewCaptBoatSlot", "BoatFrame"),
    "a captain or ship slot's cost, and the frame a ship's level draws",
)
DIVINITY_RULES = rules_fact(
    "divinity_rules", "Divinity", ("OfferingCost", "OfferingOdds", "StyleLvReq"),
    "an offering's cost and odds by divines pleased, and the Divinity level each style opens at",
)
ARCANE_RULES = rules_fact(
    "arcane_rules", "ArcaneType", ("ArcaneMapMulti",),
    "the Arcane Cultist crystal's bonus by kills on the map",
)
LOG_RULES = _functions(
    "log_rules", ("getLOG", "Log2"),
    "the game's base-10 and base-2 logarithms, which its rules call",
)
CAULDRON_COSTS = rules_fact(
    "cauldron_cost_rule", "CauldronStats", ("CauldronCosts",),
    "a cauldron upgrade's or Liquid Shop purchase's cost",
)
GIANT_MOB = rules_fact(
    "giant_mob_rule", "ArbitraryCode", ("GiantMob",),
    "the chance a giant monster spawns by giants spawned",
)
COOKING_RULES = rules_fact(
    "cooking_rules", "CookingR",
    ("CookingMenuMealCosts", "CookingNewKitchenCoinCost", "CookingUpgSpiceCostType", "CookingMealMaxLVlol"),
    "a meal's level-up cost and highest level, a kitchen's price and its upgrades' spices",
)
REFINERY_RULES = rules_fact(
    "refinery_rules", "Refinery", ("PowerCAP", "CostsMulti", "PowerPerCycle"),
    "a salt rank's power cap, cost multiplier and power per cycle",
)
BUTTON_RULES = rules_fact(
    "button_rules", "Minehead", ("Button_Task", "Button_REQ", "Button_BonusPerTime"),
    "the Button's task and requirement by presses made, and each bonus's amount per press",
)
MINEHEAD_OPPONENT_RULES = rules_fact(
    "minehead_opponent_rules", "Minehead", ("MaxHP_Opp", "Mines_Opp"),
    "a Depth Charge opponent's hit points and depth charges by its place in the fight order",
)
POST_OFFICE_RULES = rules_fact(
    "post_office_rules", "PostOfficeINFO", ("BonusAmount",),
    "a post office box's bonus by the boxes a character has put in it",
)
DUNGEON_PARTY = rules_fact(
    "dungeon_party_rule", "DungeonStat", ("DropRate_Adjust",),
    "the dungeon drop rate by party size",
)
COIN_DROP = _functions(
    "coin_drop_rule", ("DropOdds",),
    "how many of a monster's drop one kill gives, by its chance and the drop rate",
)
ARCADE_COST = rules_fact(
    "arcade_cost_rule", "DungeonCalc", ("ArcadeCost",),
    "an arcade bonus's cost in balls by its level",
)
SUMMONING_COSTS = rules_fact(
    "summoning_cost_rules", "Summoning",
    ("VaultUpgCost", "GrimoireUpgCost", "UpgCost", "OwlCost", "RooCost", "RooCost_T"),
    "the cost of an upgrade's next level in the Upgrade Vault, the Grimoire, Summoning, Orion's and Poppy's",
)
BUBBA_COST = rules_fact(
    "bubba_cost_rule", "Bubbastuff", ("UpgCost",),
    "a Bubba upgrade's cost by its level and position",
)
ATOM_COST = rules_fact(
    "atom_cost_rule", "AtomCollider", ("AtomCost",),
    "an atom's cost by its level",
)
ARMORY_COST = rules_fact(
    "armory_cost_rule", "RoyalG", ("ArmoryUpgCost",),
    "a Royal Armory upgrade's cost by its level and shelf",
)
SPELUNKING_COST = rules_fact(
    "spelunking_cost_rule", "Spelunk", ("ShopUpgCost",),
    "a spelunking shop upgrade's cost by its level and place",
)
CLAMWORKS_COST = rules_fact(
    "clamworks_cost_rules", "Thingies", ("Clam_Cost", "Clam_PearlUpgReq"),
    "a Clamworks upgrade's cost by its level and the promotion",
)
DUNGEON_ITEM_COST = rules_fact(
    "dungeon_item_cost_rule", "DungeonCalc", ("RngUpgCost",),
    "a dungeon RNG item's upgrade cost by its level and rarity",
)
SNEAKING_COST = rules_fact(
    "sneaking_cost_rule", "Ninja", ("JadeUpgCost",),
    "a Ninja Knowledge upgrade's cost by its level and position",
)
BREEDING_COST = rules_fact(
    "breeding_cost_rule", "Breeding", ("PetUpgCostREAL",),
    "a Breeding upgrade's cost in DNA or its meal by its level",
)
MINIGAME_COSTS = rules_fact(
    "minigame_cost_rules", "Thingies", ("HoopsUpgCost", "DartsUpgCost"),
    "a Hoops or Darts upgrade's cost in points by its level",
)
def read_gem_cost(root: Node, source: bytes) -> Record:
    """``GemCost``: a gem shop purchase's price, as the shop draws and charges it.

    ``Math.round(GemItemsPurchased[info[4]] * info[7] + info[3])``, ``info``
    the purchase's ``MTXinfo`` row (``this._PurchaseInfoList``): its count
    slot, increment and base cost. The shop writes it three times, the same
    expression each time.

    Raises:
        FactNotFound: If no expression, or two different ones, match.
    """
    cost = sub_expression(
        root, source, "a gem purchase's price",
        "^Math[.]round[(].*GemItemsPurchased.*_PurchaseInfoList.4.*_PurchaseInfoList.7.*_PurchaseInfoList.3",
    )
    return {"block": "", "rules": {"GemCost": {"inputs": [], "statements": [], "expression": cost}}}


GEM_COST = Fact(
    name="gem_cost_rule",
    block=None,
    about="a gem shop purchase's price by how many were bought",
    read=read_gem_cost,
)
CORAL_COSTS = rules_fact(
    "coral_cost_rules", "Thingies", ("ReefCost", "CoralKidUpgCost"),
    "a coral's and a Coral Kid upgrade's cost by its level",
)
MEASUREMENT_COST = rules_fact(
    "measurement_cost_rule", "Holes", ("MeasurementCost",),
    "a Caverns measurement's cost by its level and position",
)
CAVERNS_SHOP_COSTS = rules_fact(
    "caverns_shop_cost_rules", "Holes2", ("Cost_FountainUPG", "Cglunko_upgCost"),
    "a Fountain or Cove upgrade's cost by its level",
)
MARKET_COST = rules_fact(
    "market_cost_rule", "FarmingStuffs", ("MarketCostQTY",),
    "a Day or Night Market upgrade's cost by its level",
)
COMPASS_COST = rules_fact(
    "compass_cost_rule", "Windwalker", ("CompassUpgCost",),
    "a Compass upgrade's cost by its level",
)
SUSHI_COST = rules_fact(
    "sushi_cost_rule", "SushiStuff", ("UpgCost",),
    "a Sushi Station upgrade's cost by its level and place",
)
JELLY_COST = rules_fact(
    "jelly_cost_rule", "JellyOperation", ("UpgCost",),
    "a Jelly Operator upgrade's cost by its level and place",
)
MINEHEAD_COST = rules_fact(
    "minehead_cost_rule", "Minehead", ("UpgCost",),
    "a Minehead upgrade's cost by its level and place",
)
TOME_POINTS = rules_fact(
    "tome_points_rules", "Summoning", ("TomePCT", "TomePTS"),
    "a Tome line's share and points by the player's quantity",
)
PALETTE_LEVEL_UP = rules_fact(
    "palette_level_up_rule", "GamingStatType", ("LVupChance",),
    "a Palette colour's chance to level up by its level",
)
ARCANE_COST = rules_fact(
    "arcane_cost_rule", "ArcaneType", ("ArcaneUpgCost",),
    "a Tesseract upgrade's cost by its level and position",
)
FLAG_RULES = rules_fact(
    "flag_rules", "WorkbenchStuff", ("FlagReq",),
    "a Construction board slot's flag requirement by its slot",
)
STACK_CAP = rules_fact(
    "stack_cap", "MaxCapacity", ("HardCappy",),
    "the most any stack holds, the cap every item capacity is taken under",
)
RIFT_RULES = rules_fact(
    "rift_rules", "RiftStuff", ("Mob", "mobHP", "Task", "riftBonus"),
    "a Rift level's monster, health and task, and the level each Rift bonus opens at",
)
WORSHIP_MOB_RULES = rules_fact(
    "worship_mob_rules", "2inputs", ("WorshipMobHpMulti",),
    "a Worship enemy's health multiplier by its size and rank",
)


def read_breeding_rules(root: Node, source: bytes) -> Record:
    """Breedability's multiplier and heart, an egg's rarity's multiplier, and the shiny level's day requirement.

    ``3rdMulti`` is the egg rarity's factor on the chance to breed the next pet,
    ``1 + (.25 * rarity ** 1.4 + (rarity / 3) ** 6)`` of ``Breeding[0][0]``, once
    the breeding screen's switch ``_GenINFO[53][1]`` is on.
    ``SpecialPassives`` answers ``"REQ"`` with the days a shiny level needs,
    given the level ``"Lv"`` counts; both are the one branch. ``heart`` is the
    heart a pet's breedability draws, ``"PetBrd" + Math.min(9, Math.floor(
    Math.pow(2ndMulti - 1, .8))) + ".png"``, taken at the breeding screen's
    drawing (it reads the pet from ``_GenINFO[44]`` and ``[46]``). The Tome
    counts hearts with a ``+1`` inside the cap, which is a different number.
    """
    body = function_body(root, source, "Breeding")
    rules = {key: branch_rule(body, source, key) for key in ("2ndMulti", "3rdMulti", "SpecialPassives")}
    heart = sub_expression(
        root, source, "the breedability heart",
        "^Math[.]min[(]9,Math[.]floor[(]Math[.]pow[(].*2ndMulti.*_GenINFO.44.*_GenINFO.46",
    )
    rules["heart"] = {"inputs": [], "statements": [], "expression": heart}
    return {"block": "Breeding", "rules": rules}


BREEDING_RULES = Fact(
    name="breeding_rules",
    block=None,
    about="breedability's multiplier, an egg rarity's multiplier and the days each shiny level needs",
    read=read_breeding_rules,
)


def read_egg_rules(root: Node, source: bytes) -> Record:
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
    """
    action = function_body(root, source, "ActionBlock")
    breeding = function_body(root, source, "Breeding")
    exp = sub_expression(
        action, source, "GiveBreedEXP's rarity term",
        "^Math[.]pow[(]1[.]85,.*Breeding.{3}0.{2}0",
    )
    rank_up = sub_expression(
        root, source, "the rarity rank-up chance",
        "^Math[.]pow[(][.]3[+][.]005[*].*Breeding.{3}2.{2}5",
    )
    power = branch_rule(breeding, source, "PetQTYonBreed")
    rarity = power["inputs"][1] if len(power["inputs"]) > 1 else "i"
    factor = sub_expression(
        breeding, source, "PetQTYonBreed's rarity factor",
        f"^[(][.]2[*]{rarity}[+][.]3[*]Math[.]floor", kind="parenthesized_expression",
    )
    return {
        "block": "Breeding",
        "rules": {
            "exp": {"inputs": [], "statements": [], "expression": exp},
            "rank_up": {
                "inputs": _indexes_of(rank_up, '"Breeding")[0]'),
                "statements": [],
                "expression": rank_up,
            },
            "power": {"inputs": power["inputs"], "statements": [], "expression": factor},
        },
    }


def _indexes_of(expression: str, owner: str) -> list[str]:
    """The locals ``expression`` indexes ``owner`` with, as ``owner[o]`` reads ``o``.

    A term the facts pass cuts out of a loop reads the loop's variable, whose
    name the minifier chose; the rule names it as an input so the repository
    binds it by position.
    """
    tree = parse(f"({expression});".encode())
    found: list[str] = []
    for one in matches(tree.root_node, "(subscript_expression object: (_) @owner index: (identifier) @index)"):
        name = text_of_bytes(one["index"])
        if text_of_bytes(one["owner"]).endswith(owner) and name not in found:
            found.append(name)
    return found


EGG_RULES = Fact(
    name="egg_rules",
    block=None,
    about="the terms an egg's rarity enters: its EXP, its rank-up chance, its mob's power",
    read=read_egg_rules,
)


def read_killroy_rule(body: Node, source: bytes) -> Record:
    """``Math.floor(Math.pow(KilRoDmg, .4))``: Killroy Prime's damage percent from total kills.

    The branch sums the kills into ``DNSM.KilRoDmg`` and replaces the sum with
    this; the branch's return reads the result back, so the rule is this
    expression and not the return.
    """
    rule = branch_rule(body, source, "KillroyDMG")
    expression = sub_expression(
        body, source, "KillroyDMG's rule", r"^Math[.]floor[(]Math[.]pow[(].*KilRoDmg"
    )
    return {
        "block": "RiftStuff",
        "rules": {"KillroyDMG": {**rule, "expression": expression}},
    }


def read_killroy_rules(root: Node, source: bytes) -> Record:
    """Killroy Prime's percent, and the share of it damage takes.

    ``damage`` is ``Math.min(2, RiftStuff("KillroyDMG", 0) / 100)``, which
    ``DamageDealed`` adds to 1: the percent counts in damage up to 200.
    """
    found = read_killroy_rule(function_body(root, source, "RiftStuff"), source)
    damage = sub_expression(root, source, "Killroy's damage term", "^Math[.]min[(]2,.*KillroyDMG")
    found["rules"]["damage"] = {"inputs": [], "statements": [], "expression": damage}
    return found


KILLROY_RULE = Fact(
    name="killroy_rule",
    block=None,
    about="Killroy Prime's damage percent by total kills, and its cap on damage",
    read=read_killroy_rules,
)

#: The anvil's purchase with monster drops: it buys only below this many points.
ANVIL_CAP = re.compile(
    rb'(\d+)>\w+\.asNumber\(\w+\.engine\.getGameAttribute\("AnvilPAstats"\)\[2\]\)&&\([^;]{0,300}?'
    rb'_customBlock_RunCodeOfType\("Costs2TypeAnvilPA"\)'
)


def read_anvil_rules(root: Node, source: bytes) -> Record:
    """An Anvil point's cost in monster drops, and the most points drops buy.

    ``AnvilProduceStats("Costs2")`` is the next point's cost with ``AnvilPAstats[2]``
    points bought; the production screen buys one only while
    ``cap > AnvilPAstats[2]``, read as ``cap``.

    Raises:
        FactNotFound: If the branch is missing or the cap is not written once.
    """
    caps = set(ANVIL_CAP.findall(source))
    if len(caps) != 1:
        raise FactNotFound(f"the anvil's drop purchase cap is written {len(caps)} ways, not one")
    body = function_body(root, source, "AnvilProduceStats")
    return {"block": "AnvilProduceStats", "rules": {"Costs2": branch_rule(body, source, "Costs2")},
            "cap": int(caps.pop())}


ANVIL_RULES = Fact(
    name="anvil_rules",
    block=None,
    about="an Anvil point's cost in monster drops by the points bought with them, and the most drops buy",
    read=read_anvil_rules,
)

#: The skills whose node gives more than one item a hit, by ``SkillStats``' branch.
ORE_VALUES = ("MiningOreValue", "ChoppinOreValue", "CatchingOreValue")
#: Spelunking's, a branch of `Spelunk` rather than of `SkillStats`.
SPELUNKING_ORE_VALUE = "SpelunkingOreValue"


def read_harvest_rules(root: Node, source: bytes) -> Record:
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
    """
    harvest = branch_node(function_body(root, source, "RunCodeOfTypeXforThingY"), source, "ChanceToHarvest")
    chance = sub_expression(harvest, source, "the chance to harvest", "1[.]512", kind="ternary_expression")
    rules = {"ChanceToHarvest": {"inputs": [], "statements": [], "expression": chance}}
    stats = function_body(root, source, "SkillStats")
    for key in ORE_VALUES:
        value = sub_expression(
            branch_node(stats, source, key), source, f"{key}'s items a hit",
            "^Math[.]floor[(]Math[.]max[(]Math[.]pow[(]",
        )
        local = value[len("Math.floor(Math.max(Math.pow("):].split("/", 1)[0]
        rules[key] = {"inputs": [local], "statements": [], "expression": value}
    spelunk = sub_expression(
        branch_node(function_body(root, source, "Spelunk"), source, SPELUNKING_ORE_VALUE), source,
        "SpelunkingOreValue's items a hit", "^Math[.]floor[(]Math[.]max[(]Math[.]pow[(]",
    )
    local = spelunk[len("Math.floor(Math.max(Math.pow("):].split("/", 1)[0]
    rules[SPELUNKING_ORE_VALUE] = {"inputs": [local], "statements": [], "expression": spelunk}
    return {"block": "SkillStats", "rules": rules}


HARVEST_RULES = Fact(
    name="harvest_rules",
    block=None,
    about="the chance to harvest a skilling node by efficiency over defence, and the items a hit gives",
    read=read_harvest_rules,
)

#: Every table rule, in the order the facts pass writes them.
SUSHI_RULES = rules_fact(
    "sushi_rules", "SushiStuff",
    ("KnowledgeBonusSpecific", "UpgradeQTY", "MaxCookTier", "SlotEffect", "SaffronHRS",
     "KnowledgeXP_base", "FireplaceEffect"),
    "a sushi's knowledge bonus by its knowledge level, and what an upgrade's level gives",
)


CORAL_SHARE_RULES = rules_fact(
    "coral_share_rules", "Thingies", ("GrindTimeDaily",),
    "the Grind Time levels a day gives, which Brain Coral's level adds to",
)


COMPASS_BONUS_RULE = rules_fact(
    "compass_bonus_rule", "Windwalker", ("CompassBonus",),
    "a compass upgrade's bonus by its level",
)


RESEARCH_LENS_RULES = rules_fact(
    "research_lens_rules", "ResearchStuff", ("Kalei_MultiBase",),
    "how much stronger the Kaleidoscope makes the lenses beside it",
)


JELLY_OPERATION_RULES = rules_fact(
    "jelly_operation_rules", "JellyOperation", ("UpgradeQTY", "VirusesAllowed", "RoidMulti"),
    "what a Jelly Operator upgrade's level gives",
)


MINEHEAD_SCREEN_RULES = rules_fact(
    "minehead_screen_rules", "Minehead", ("UpgradeQTY", "BluecrownMulti", "JackpotOdds", "JackpotTiles"),
    "what a Minehead upgrade's level gives, as its screen reads it",
)


FOUNTAIN_RULES = rules_fact(
    "fountain_rules", "Holes2",
    ("Fount_CurrencyKEEP", "FountainBar_ActiveSpdMulti", "Fount_RoyalMulti", "Fount_LuckyCoinValuePER",
     "SpacesOwned", "MaxStackSize", "Fount_MarblePerFill"),
    "what a Fountain upgrade's bonus gives, as its screen reads it",
)


TABLE_RULES: tuple[Fact, ...] = (
    EQUINOX_BAR,
    GAMING_RULES,
    SAILING_RULES,
    DIVINITY_RULES,
    ARCANE_RULES,
    LOG_RULES,
    CAULDRON_COSTS,
    GIANT_MOB,
    COOKING_RULES,
    REFINERY_RULES,
    BUTTON_RULES,
    MINEHEAD_OPPONENT_RULES,
    POST_OFFICE_RULES,
    DUNGEON_PARTY,
    ARCADE_COST,
    SUMMONING_COSTS,
    BUBBA_COST,
    ATOM_COST,
    ARMORY_COST,
    SPELUNKING_COST,
    CLAMWORKS_COST,
    DUNGEON_ITEM_COST,
    SNEAKING_COST,
    BREEDING_COST,
    MINIGAME_COSTS,
    PALETTE_LEVEL_UP,
    GEM_COST,
    TOME_POINTS,
    CORAL_COSTS,
    MEASUREMENT_COST,
    CAVERNS_SHOP_COSTS,
    MARKET_COST,
    COMPASS_COST,
    SUSHI_COST,
    JELLY_COST,
    MINEHEAD_COST,
    ARCANE_COST,
    FLAG_RULES,
    WORSHIP_MOB_RULES,
    RIFT_RULES,
    STACK_CAP,
    COIN_DROP,
    BREEDING_RULES,
    EGG_RULES,
    KILLROY_RULE,
    ANVIL_RULES,
    HARVEST_RULES,
    SUSHI_RULES,
    CORAL_SHARE_RULES,
    COMPASS_BONUS_RULE,
    RESEARCH_LENS_RULES,
    JELLY_OPERATION_RULES,
    MINEHEAD_SCREEN_RULES,
    FOUNTAIN_RULES,
)

