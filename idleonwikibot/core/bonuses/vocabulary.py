"""The words of the game's code the bonus flow reads by, and the bot's names for JavaScript's.

Each is the name of something in the game's code (a call, a table's two names, a
stat the text names) or of a node of the parse tree, which the reading of the
bonus flow depends on: one place for all of them, so a renamed call is one edit.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

from idleonwikibot.core.bonuses.row_reads import dispatches, same_key
from idleonwikibot.core.extract.rule_reads import LISTS

if TYPE_CHECKING:
    from idleonwikibot.core.bonuses.terms import Term

# The game's code.

#: The two names the game reads its totals table by. They are one object.
DNSM_NAMES = frozenset({"DNSM", "DummyNumbersStatManager"})
#: Calls a guard reads to name a place; they are not bonuses of the stat.
GUARD_CALLS = frozenset({"Dungon"})
#: An actor's behaviour and its fields, read through the actor that holds it:
#: the behaviour got by its name off the actor's behaviors, cast to its type, then a field of it.
BEHAVIOURS, GET_BEHAVIOUR, CAST = "behaviors", "getBehavior", "__cast"


@dataclass(frozen=True, slots=True)
class Working:
    """A kind of term that is not a bonus: arithmetic, a state, a progress count."""

    call: str = ""
    table: str = ""
    save: str = ""
    dispatch: str = ""
    reason: str = ""
    #: The second index, where only one slot of the list is the state (``Menagerie[0][2]``).
    key: str = ""
    #: The one rule whose reads this describes (``<block>.<branch>``); "" in every rule.
    rule: str = ""

    def reads(self, term: Term, rule: str = "") -> bool:
        """Whether ``term``, read in ``rule``, is this kind of term."""
        if self.rule and self.rule != rule:
            return False
        name = {"call": self.call, "table": self.table, "save": self.save}[term.kind]
        if not name or term.name != name:
            return False
        if self.dispatch and not dispatches(self.dispatch, term.args):
            return False
        return not self.key or (len(term.args) > 1 and same_key(term.args[1]) == same_key(self.key))


#: The terms of the stat formulas that are no bonus, each with what it is: told apart from a
#: source nobody has written down yet, which is reported.
WORKING: tuple[Working, ...] = (
    Working(call="getLOG",
            reason="the base-10 logarithm of a value the formula computes"),
    Working(call="Log2",
            reason="the base-2 logarithm of a value the formula computes"),
    Working(call="Dungon",
            reason="which dungeon the player is in, -1 outside one"),
    Working(call="ArbitraryCode5Inputs",
            reason="an arithmetic helper over its inputs (decay curves)"),
    Working(call="DistanceEqn",
            reason="the distance between two points"),
    Working(call="ReturnClasses",
            reason="the class chain of a character's class"),
    Working(call="Language",
            reason="a translated string"),
    Working(call="AddBuffType",
            reason="applies an active talent's buff; its bonus is read by GetBuffBonuses"),
    Working(call="Teleport",
            reason="moves the player"),
    Working(call="CreateMonster",
            reason="spawns a monster"),
    Working(call="AddStatusToMonster",
            reason="applies a status to a monster"),
    Working(call="CastAttack2",
            reason="performs an attack"),
    Working(call="Hitscanning",
            reason="finds what an attack hits"),
    Working(call="Player",
            reason="the player's actor"),
    Working(call="ProgressStarsign",
            reason="advances a star sign's unlock"),
    Working(call="UnlockHint",
            reason="shows a hint"),
    Working(call="ActionBlock",
            reason="performs an action"),
    Working(call="TaskProgress",
            reason="advances a task"),
    Working(call="Reg_ach_add_status",
            reason="advances an achievement"),
    Working(call="GenerateMonsterDrops",
            reason="rolls a monster's drops"),
    Working(call="StampDetails",
            reason="a stamp's cost and level details, not its bonus"),
    Working(call="AFKcode",
            reason="runs an away-time computation; its rate is a stat of its own"),
    Working(call="AFKfoodsTimeRedux",
            reason="the away-time food reduction, a stat of its own"),
    Working(save="Lv0",
            reason="the character's skill levels"),
    Working(save="SkillLevelsMAX",
            reason="the highest level of each skill on the account"),
    Working(save="CharacterClass",
            reason="the character's class"),
    Working(save="CurrentMap",
            reason="the map the character is on"),
    Working(save="GetPlayersUsernames",
            reason="the account's characters"),
    Working(save="PlayerDATABASE",
            reason="the other characters' saved data"),
    Working(save="EquipmentOrder",
            reason="the character's worn items, read through the worn stats"),
    Working(save="EquipmentMap",
            reason="the character's worn items' rolled stats, read through the worn stats"),
    Working(save="ItemDefinitionsGET",
            reason="the game's item definitions, looked up by an item's key"),
    Working(save=LISTS,
            reason="a game list the formula reads a constant from"),
    Working(table="TotStatSkMAP",
            reason="the game's cache of the skill stat being computed"),
    Working(table="TotStatMAP",
            reason="the game's cache of the total stat being computed"),
    Working(table="TotalStatsDN",
            reason="a running total TotalStats builds from equipment and the gallery"),
    Working(table="SkillStatsDN",
            reason="a running total SkillStats builds before applying it"),
    Working(table="AFKgainzzALL",
            reason="the all-skills away gain, computed by AFKgainrates"),
    Working(table="AFKgainzzALLmulti",
            reason="the all-skills away multiplier, computed by AFKgainrates"),
    Working(table="WaitTimeSPD",
            reason="a running total of action speed"),
    Working(table="DungDMGlist",
            reason="the dungeon damage list being built"),
    Working(table="ItemzzSellPricesz",
            reason="item sell prices"),
    Working(table="BminorDivQdl",
            reason="the gods' minor-bonus kinds, a lookup list"),
    Working(table="blokcritretDUNG",
            reason="a dungeon combat roll"),
    Working(save="GamingSprout", dispatch="28", key="2", rule="GamingStatType.SproutValueNonPlantMulti",
            reason="the shell rank: the Gaming screen adds 1 when the shells reach ShellRankREQ of the next rank; SproutValueNonPlantMulti multiplies it by ImportItemBonus 3, the source"),
    Working(save="Lv0", dispatch="15", rule="GamingStatType.SproutValueNonPlantMulti",
            reason="the character's Gaming level (skill 15), which SproutValueNonPlantMulti multiplies by talent 177's bonus (getbonus2(1, 177), the source); a progress count"),
    Working(save="GamingSprout", dispatch="29", key="1", rule="GamingStatType.SproutValueTOTAL",
            reason="the player's toggle of the import that speeds sprouts up: the Gaming screen flips it between 0 and 1 on a click, and SproutValueTOTAL divides a sprout's Bits by 1 + 2 * it while SproutGrowthTime grows it faster"),
    Working(save="GamingSprout", rule="GamingStatType.SproutValueTOTAL",
            reason="the sprout's own slot, GamingSprout[t]: its type picks the Bits roll (SproutzVal) and its evolution the power of SproutzEvo; the sprout's state, not a bonus"),
    Working(save="Gaming", dispatch="13", rule="Screen.SnailMailDaily",
            reason="the Snail Mail the player holds: SnailMailDaily returns it plus the day's delivery, a running count"),
    Working(save="GamingSprout", dispatch="32", key="0", rule="Screen.SnailMailDaily",
            reason="the snail's slot beside its level (GamingSprout[32][1]) and encouragement ([32][2]): SnailMailDaily adds it, "
                   "over 100, to the day's random roll; the snail's state, not a bonus"),
    Working(save="PixelHelperActor", dispatch="23", rule="GamingStatType.SproutValueTOTAL",
            reason="ActorEvents_577._GenINFO: its length guards the read and its slot 131 counts the achievements unlocked, the progress the Bits Per Achievement superbit (SuperBitType 1, a source) raises to 1.03 per achievement"),
    Working(save="Menagerie", dispatch="0", key="2",
            reason="the Lumi Rank: LumiGainRate is 0 below rank 1, ShellEXPreq and the Menagerie unlocks count it (the Tiny Cog unlock reads Lumi Rank 37)"),
    Working(table="CapeVineBonTOT",
            reason="a total the cape vine fills before TotalStats runs; its rows are worn sources (WornItemRepo)"),
    Working(table="GalleryTrophyBonTOT",
            reason="a total the gallery fills before TotalStats runs; its rows are worn sources (WornItemRepo)"),
    Working(table="GalleryNametagBonTOT",
            reason="a total the gallery fills before TotalStats runs; its rows are worn sources (WornItemRepo)"),
    Working(table="PremHatBonTOT",
            reason="a total the hat rack fills before TotalStats runs; its rows are worn sources (WornItemRepo)"),
    Working(call="Stuff2", dispatch="AFK_Hardmode",
            reason="a curve AFKgainrates applies to the Mining AFK rate on maps 3, 25, 33, 34, 35, 44 and 45 when it passes 1: 1 + (rate - 1)^0.2; arithmetic on the rate, not a bonus"),
    Working(save="Spelunk", dispatch="49", rule="GamingStatType.BlackStarsLEFT",
            reason="the black stars placed on each of the 37 palette slots: BlackStarsLEFT is BlackStarsOwned less their sum; stars spent, not a bonus"),
    Working(save="Menagerie", dispatch="0,10", rule="MenagerieStuff.SilverJellyCosts",
            reason="the Silver Jelly's second purchase count, which its price scales by: (25 + 10n + n^2) * 1.056^n; a cost's level, not a bonus"),
    Working(save="OptionsListAccount", dispatch="75", rule="Screen.GoldBallGain",
            reason="the Gold Balls held, the Arcade's currency: the pachinko and the Skeleton Key add to it and Arcade upgrades spend it; a balance, not a bonus"),
    Working(call="EtcBonuses", dispatch="111", rule="AFKgainrates.Mining",
            reason="% Mining AFK Gain (EtcBonusRepo 111): no item, card or other row carries it on this build, so the read reaches nothing yet; drop this entry when one does"),
    Working(save="AnvilPA",
            reason="the anvil's production slots: each item's stock, experience and progress"),
    Working(save="AnvilPAselect",
            reason="which item each anvil production slot makes"),
    Working(save="MenuType2",
            reason="which menu is open"),
    Working(save="ForgeItemOrder",
            reason="the items in each forge slot"),
    Working(save="ForgeItemQuantity",
            reason="how many of each item sit in the forge slots"),
    Working(save="DummyText3",
            reason="a scratch value the game's code reuses"),
    Working(save="DummyMap",
            reason="a scratch value the game's code reuses: here the item definition being read"),
    Working(save="DummyNumber3",
            reason="a scratch value the game's code reuses"),
    Working(save="DummyNumber4",
            reason="a scratch value the game's code reuses"),
    Working(save="FoodSlotsOwned",
            reason="the food slots the character has; the loop over them, not a bonus"),
    Working(save="EquipmentQuantity",
            reason="how many of each worn item or food the character holds"),
    Working(save="TimeAway",
            reason="the clock the away-time code measures time away by"),
    Working(save="PlayerMP",
            reason="the character's current mana"),
    Working(save="Exp0",
            reason="the character's experience toward each skill's next level"),
    Working(save="CustomMaps",
            reason="a game table looked up by name (monster drops, drop tables)"),
    Working(save="MonsterDefinitionsGET",
            reason="the game's definitions of monsters and skill targets"),
    Working(save="QuestComplete", rule="GenerateMonsterDrops.GenerateMonsterDrops",
            reason="whether a quest is done: a drop that names a quest falls only until it is"),
    Working(save="UserInfo", dispatch="0",
            reason="the character's name"),
    Working(save="PixelHelperActor", rule="AFKcode.AnvilPA",
            reason="the inventory screen's fields, flagged when anvil production fills"),
    Working(save="PixelHelperActor", rule="AFKcode.Forge",
            reason="the storage the forge's leftovers go to"),
    Working(save="PixelHelperActor", rule="AFKgains.Nothing",
            reason="the Worship screen's switch that stops the charge filling while away"),
    Working(save="PixelHelperActor", rule="RandomEvent.BossKilledNice",
            reason="the random event's state: which event, and the party's size"),
    Working(save="PixelHelperActor", rule="Summoning2.VotingBonusz",
            reason="the vote chosen, and the voting screen's state"),
    Working(save="Rift", dispatch="0", rule="RiftStuff.riftBonus",
            reason="the rift level reached, which this rule tests against the level each rift reward needs; the reward is read where the rule is called"),
    Working(save="Rift", dispatch="0", rule="RiftStuff.enabledStarSigns",
            reason="the rift level reached, which this rule tests against the level each rift reward needs; the reward is read where the rule is called"),
    Working(save="Lab", dispatch="16",
            reason="the player's switches that send what the forge (Lab[16][0]) and food (Lab[16][1]) use up from storage when on"),
    Working(save="Breeding", dispatch="0",
            reason="the eggs in the nest"),
    Working(save="PlayerStuff", dispatch="0", rule="AFKgains.Nothing",
            reason="the worship charge, filled during time away up to its maximum"),
    Working(save="PrinterXtra", rule="GenerateMonsterDrops.GenerateMonsterDrops",
            reason="the items the drop filter removes (PrinterXtra[120 + slot]); the player's choice, not a bonus"),
    Working(save="OptionsListAccount", dispatch="453", rule="Summoning2.MeritocBonusz",
            reason="the meritocracy bonus voted in: only that bonus is given"),
    Working(call="ArbitraryCode", dispatch="CookingProwess",
            reason="ArbitraryCode has no CookingProwess branch on this build (it has Catch, Chop, Fish and Mining Prowess); the call reaches no bonus"),
    Working(call="ArbitraryCode", dispatch="LaboratoryProwess",
            reason="ArbitraryCode has no LaboratoryProwess branch on this build (it has Catch, Chop, Fish and Mining Prowess); the call reaches no bonus"),
    Working(call="RiftStuff", rule="RiftStuff.RiftSkillETC",
            reason="the rift skill bonuses the rule sums over skills 0 to 17; each is credited where RiftSkillETC is called (its RiftSkillMasteryFacts sources)"),
    Working(save="OptionsListAccount", dispatch="184", rule="AFKgains.Nothing",
            reason="the Fractal Island progress (save index name): away time counts toward it on map 72 or once it has started; a progress count"),
    Working(save="OptionsListAccount", dispatch="193", rule="RandomEvent.BossKilledNice",
            reason="the bosses killed for Food Lust (save index name), a counter this rule adds one to"),
    Working(save="OptionsListAccount", dispatch="670",
            reason="the Celestial Skulls collected; a progress count (MaxOverkillTierz is 49 plus it)"),
    Working(save="ArcadeUpg", rule="ArcadeBonus.ArcadeBonus",
            reason="the bonus's own level, its curve's input; the bonus is read where ArcadeBonus is called"),
    Working(save="StampLevel", rule="StampOverLevel.StampOverLevel",
            reason="the stamp's own level, which the rule caps by the character's skill level"),
    Working(save="CauldronP2W", rule="cauldronp2wbonuses.CauldronBonus",
            reason="the upgrade's own level, its curve's input; the bonus is read where CauldronBonus is called"),
    Working(save="Research", dispatch="19", rule="OreMunch.TotalCostRedux",
            reason="an Ore Munch food's rank, which CostReduxPerRank multiplies; a progress count"),
    Working(save="Holes", dispatch="11", rule="Holes2.GambitPts",
            reason="each gambit's best result, which its points are computed from; a record, not a bonus"),
    Working(save="Holes", dispatch="1", rule="Holes2.LeastOpalsInVillager",
            reason="each villager's level; the rule skips a villager not yet met"),
    Working(save="Holes", dispatch="3", rule="Holes2.LeastOpalsInVillager",
            reason="the opals put into each villager; the rule finds the fewest"),
    Working(save="Holes", dispatch="7", rule="Stuff2.TotalOpalsEarned",
            reason="the opals found in each cavern; a progress count"),
    Working(call="removeitems",
            reason="takes items out of the inventory or storage"),
    Working(call="DropSomething",
            reason="drops an item on the map"),
    Working(call="giveEXP",
            reason="gives a skill experience"),
    Working(call="steamachieve",
            reason="unlocks a Steam achievement"),
    Working(call="NotateNumber",
            reason="writes a number as text"),
    Working(call="HourlyKillRate",
            reason="the kills per hour on the character's map, a rate of its own"),
    Working(table="AFKfoodTimesDum", rule="AFKfoodsTimeRedux.AFKfoodsTimeRedux",
            reason="the rule's own working list"),
    Working(table="AFKfoodTimesDum2", rule="AFKfoodsTimeRedux.AFKfoodsTimeRedux",
            reason="the rule's own working list"),
    Working(table="AFKfoodTimesFINAL", rule="AFKfoodsTimeRedux.AFKfoodsTimeRedux",
            reason="the rule's own working list: each food's time left, slot and trigger"),
    Working(table="AFKfoodConsumeWARNING", rule="AFKfoodsTimeRedux.AFKfoodsTimeRedux",
            reason="the foods the rule warns will run out"),
    Working(table="RandomEventqDL", rule="RandomEvent.BossKilledNice",
            reason="the rewards the rule rolled, before they drop"),
    Working(table="FishTKdl2",
            reason="the depth FishingToolkit D0 sets for the map and fishing spot the player is on; a place's value, not a bonus"),
)

# JavaScript, as the parse tree names it.

#: Comparisons a guard is made of, and each one's negation and mirror.
NEGATED = {"==": "!=", "!=": "==", "===": "!==", "!==": "===",
           "<": ">=", ">=": "<", ">": "<=", "<=": ">"}
MIRRORED = {"==": "==", "!=": "!=", "===": "===", "!==": "!==",
            "<": ">", ">": "<", "<=": ">=", ">=": "<="}
#: Calls that change a value's rounding, not how it stacks.
ROUNDING = ("floor", "round", "ceil", "asNumber")
#: Calls whose result moves with each argument: a roll between two bounds.
RANGES = ("randomInt",)
#: Where a walk stops: the statement that holds the expression.
STOPS = ("statement_block", "program", "function_expression", "function_declaration",
         "expression_statement", "return_statement")
#: What a rule's own code runs inside: past it, nothing is conditional.
FUNCTIONS = ("function_expression", "function_declaration", "program")
#: Statements whose body may run any number of times, or none.
LOOPS = ("for_statement", "for_in_statement", "while_statement", "do_statement")

# The game's words.

#: The stats "All Stats" names, as `stat_names.toml` names them: the four the game's
#: `ClassStatTypes` lists, which no repository reads yet.
FOUR = ("STR", "AGI", "WIS", "LUK")
#: How an artifact form's text says it multiplies the main bonus; form ``n`` (Ancient is 2) multiplies by ``n``.
MULTIPLIES = "The artifact's main bonus is"
#: The artifact forms, in order; not in `ArtifactInfo`, so typed until a shape reads the list the artifact screen draws.
FORMS = ("ancient", "eldritch", "sovereign", "omnipotent", "transcendent", "verisimilitude")
