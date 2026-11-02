"""The words of the game's code the bonus flow reads by, and the bot's names for JavaScript's.

Each is the name of something in the game's code (a call, a table's two names, a
stat the text names) or of a node of the parse tree, which the reading of the
bonus flow depends on: one place for all of them, so a renamed call is one edit.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

from idleonwikibot.core.extract.rule_reads import LISTS

if TYPE_CHECKING:
    from idleonwikibot.core.bonuses.terms import Term

# The game's code.

#: The two names the game reads its totals table by. They are one object.
DNSM_NAMES = frozenset({"DNSM", "DummyNumbersStatManager"})
#: Calls a guard reads to name a place; they are not bonuses of the stat.
GUARD_CALLS = frozenset({"Dungon"})


@dataclass(frozen=True, slots=True)
class Working:
    """A kind of term that is not a bonus: arithmetic, a state, a progress count."""

    call: str = ""
    table: str = ""
    save: str = ""
    dispatch: str = ""
    reason: str = ""

    def reads(self, term: Term) -> bool:
        name = {"call": self.call, "table": self.table, "save": self.save}[term.kind]
        if not name or term.name != name:
            return False
        return not self.dispatch or (bool(term.args) and term.args[0] == self.dispatch)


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
