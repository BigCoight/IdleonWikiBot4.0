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

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.core.extract.rule_expressions import (
    rules_fact,
)
from idleonwikibot.facts.rules import Rules
from idleonwikibot.facts.shapes.one.table_rules import (
    AnvilRules,
    EggRules,
    HarvestRules,
    KillroyRules,
)
from idleonwikibot.facts.shapes.rules import (
    BranchRule,
    ExpressionRule,
    FunctionRule,
    RuleSet,
)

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
LOG_RULES = Fact(
    name="log_rules",
    about="the game's base-10 and base-2 logarithms, which its rules call",
    at=WHOLE_FILE,
    read=RuleSet({"getLOG": FunctionRule("getLOG"), "Log2": FunctionRule("Log2")}),
    gives=Rules,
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
GLIMBO_COST = rules_fact(
    "glimbo_cost_rule", "Minehead", ("Glimbo_Cost",),
    "the materials Glimbo's next trade of a kind takes, by the trades of it made",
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
COIN_DROP = Fact(
    name="coin_drop_rule",
    about="how many of a monster's drop one kill gives, by its chance and the drop rate",
    at=WHOLE_FILE,
    read=RuleSet({"DropOdds": FunctionRule("DropOdds")}),
    gives=Rules,
)
DIVINITY_BLESSING_RULE = rules_fact(
    "divinity_blessing_rule", "Divinity", ("BlesssBonus",),
    "a god's blessing by its level, and the factor one god's is scaled by from the character's own skill efficiency",
)
ARCADE_COST = rules_fact(
    "arcade_cost_rule", "DungeonCalc", ("ArcadeCost",),
    "an arcade bonus's cost in balls by its level",
)
ARCADE_BONUS = Fact(
    name="arcade_bonus_rule",
    about="an arcade bonus's value by its level, with the levels past the shop's last ball price",
    at=WHOLE_FILE,
    read=RuleSet({"ArcadeBonus": FunctionRule("ArcadeBonus")}),
    gives=Rules,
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
GEM_COST = Fact(
    name="gem_cost_rule",
    at=WHOLE_FILE,
    about="a gem shop purchase's price by how many were bought",
    read=RuleSet({
        "GemCost": ExpressionRule(
            "a gem purchase's price",
            (("Math", ".", "round", "("), ("GemItemsPurchased",), ("_PurchaseInfoList", "[", "4"),
             ("_PurchaseInfoList", "[", "7"), ("_PurchaseInfoList", "[", "3")),
        ),
    }),
    gives=Rules,
)
CORAL_COSTS = rules_fact(
    "coral_cost_rules", "Thingies", ("ReefCost", "CoralKidUpgCost"),
    "a coral's and a Coral Kid upgrade's cost by its level",
)
MEASUREMENT_COST = rules_fact(
    "measurement_cost_rule", "Holes", ("MeasurementCost",),
    "a Caverns measurement's cost by its level and position",
    page_inputs={"MeasurementCost": {"L": "Holes[22][t]"}},
)
CAVERNS_SHOP_COSTS = rules_fact(
    "caverns_shop_cost_rules", "Holes2", ("Cost_FountainUPG", "Cglunko_upgCost"),
    "a Fountain or Cove upgrade's cost by its level",
    page_inputs={"Cost_FountainUPG": {"L": "Holes[31][t][i]"},
                 "Cglunko_upgCost": {"L": "OptionsListAccount[Math.round(630+t)]"}},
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


BREEDING_RULES = Fact(
    name="breeding_rules",
    at=WHOLE_FILE,
    about="breedability's multiplier, an egg rarity's multiplier and the days each shiny level needs",
    read=RuleSet(
        {
            **{key: BranchRule("Breeding", key) for key in ("2ndMulti", "3rdMulti", "SpecialPassives")},
            "heart": ExpressionRule(
                "the breedability heart",
                (("Math", ".", "min", "(", "9", ",", "Math", ".", "floor", "(", "Math", ".", "pow", "("),
                 ("2ndMulti",), ("_GenINFO", "[", "44"), ("_GenINFO", "[", "46")),
            ),
        },
        block="Breeding",
    ),
    gives=Rules,
)


EGG_RULES = Fact(
    name="egg_rules",
    at=WHOLE_FILE,
    about="the terms an egg's rarity enters: its EXP, its rank-up chance, its mob's power",
    read=EggRules(),
    gives=Rules,
)


KILLROY_RULE = Fact(
    name="killroy_rule",
    at=WHOLE_FILE,
    about="Killroy Prime's damage percent by total kills, and its cap on damage",
    read=KillroyRules(),
    gives=Rules,
)

class AnvilRulesRulesRecord(Rules):
    """The ``anvil_rules`` record: its rules, and what it holds beside them."""

    cap: int


ANVIL_RULES = Fact(
    name="anvil_rules",
    at=WHOLE_FILE,
    about="an Anvil point's cost in monster drops by the points bought with them, and the most drops buy",
    read=AnvilRules(),
    gives=AnvilRulesRulesRecord,
)

HARVEST_RULES = Fact(
    name="harvest_rules",
    at=WHOLE_FILE,
    about="the chance to harvest a skilling node by efficiency over defence, and the items a hit gives",
    read=HarvestRules(),
    gives=Rules,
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
