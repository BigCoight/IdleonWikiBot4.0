"""The game's own logarithms, which its rules call by name::

    getLOG(e)  Math.log(Math.max(e, 1)) / 2.30259
    Log2(e)    Math.log(Math.max(e, 1)) / Math.log(2)

Read as whole functions, so a calculator formula written from a rule that calls
them (:func:`repos.rule_text.level_formula`'s ``helpers``) writes each out as the
game defines it, the 2.30259 included.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts._core.rules import Rules
from idleonwikibot.facts.shapes.join import InBlock, Join
from idleonwikibot.facts.shapes.rules import function_rule
from idleonwikibot.repos._core.places import Place

#: The functions, by their name without ``_customBlock_``.
NAMES = ("getLOG", "Log2")

GAME_MATH = Fact(
    name="game_math_rules",
    at=WHOLE_FILE,
    about="the game's base-10 and base-2 logarithms, as its rules call them",
    read=Join({name: InBlock(name, function_rule) for name in NAMES},
              record=lambda parts: {"block": "", "rules": parts}),
    gives=Rules,
    place=Place("Rules"),
)
