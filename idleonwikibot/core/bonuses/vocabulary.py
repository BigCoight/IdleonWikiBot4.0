"""The words of the game's code the bonus flow reads by, and the bot's names for JavaScript's.

Each is the name of something in the game's code (a call, a table's two names, a
stat the text names) or of a node of the parse tree, which the reading of the
bonus flow depends on: one place for all of them, so a renamed call is one edit.
"""

from __future__ import annotations

# The game's code.

#: The two names the game reads its totals table by. They are one object.
DNSM_NAMES = frozenset({"DNSM", "DummyNumbersStatManager"})
#: Calls a guard reads to name a place; they are not bonuses of the stat.
GUARD_CALLS = frozenset({"Dungon"})
#: An actor's behaviour and its fields, read through the actor that holds it:
#: the behaviour got by its name off the actor's behaviors, cast to its type, then a field of it.
BEHAVIOURS, GET_BEHAVIOUR, CAST = "behaviors", "getBehavior", "__cast"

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
