"""A rule written as formula text: each term the page sets by its name, each server value at the build's.

A rule whose every term is the player's (a multiplier made of bonuses and a run's state) prices no
level: the page shows the rule itself. Each term its fact declares a page input is written by that
input's name, which is the game's (``FractalIslandBonus``, ``CardBonus65``); each server variable it
reads is written as the value the server held for the build. The formula is checked against the
rule run with every term bound, at :data:`CHECKED_INPUTS`, then written in the wiki's notation; the
gadget never reads it, so its names need not be the gadget's page inputs.
"""

from __future__ import annotations

import math
from collections.abc import Sequence
from typing import Self

from pydantic import BaseModel

from idleonwikibot.core.logic.rule_environment import SERVER, Environment, GameValue
from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.core.wiki.cost_formula import at, folded, notation
from idleonwikibot.core.wiki.fact_missing import FactMissing, needs
from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.rule_pricing import SAME
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts._core.rules import GameRule
from idleonwikibot.facts.plumbing.rules.rule_calls import every_rules_fact
from idleonwikibot.models._core.rule_price import RuleFormula
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.declared import RuleReader
from idleonwikibot.repos._core.rule_runs import environment
from idleonwikibot.repos._core.rule_text import level_formula

#: The value every page input starts from where a written formula is checked against its rule;
#: each input is offset by its place, so two inputs swapped do not agree by chance.
CHECKED_INPUTS = bot_parameter((0.0, 1.0, 7.0, 30.0), why="a few settings of a rule's page inputs to compare the formula and the rule at")


def named_formula(rule: GameRule, arguments: Sequence[GameValue], environment: Environment) -> str:
    """``rule`` as a calculator formula over its page inputs by name, each server value at the build's.

    Raises:
        RuleRefused: A term neither a page input nor a server value the build recorded, a part the
            gadget cannot write, or a formula that differs from the rule.
    """
    held = environment.build.server
    server: dict[str, str | float] = {}
    for term in rule.reads.engine:
        value = held.get(term.removeprefix(SERVER)) if term.startswith(SERVER) else None
        if not isinstance(value, int | float):
            raise RuleRefused(f"{rule.name} reads {term}, which the build's server did not record as a number")
        server[term] = float(value)
    names = {term: name for name, term in rule.page_inputs.items()}
    formula = folded(level_formula(rule.expression, {**names, **server}, rule.inputs, arguments))
    for start in CHECKED_INPUTS:
        page = {name: start + place for place, name in enumerate(sorted(rule.page_inputs))}
        drawn, game = at(formula, 0, page), rule.at(environment, *arguments, **page)
        if not math.isclose(drawn, game, rel_tol=SAME):
            raise RuleRefused(f"{rule.name}: the formula gives {drawn} where the rule gives {game} at {page}")
    return formula


def written_rule(formula: RuleFormula, source: Source) -> str:
    """A row's rule as the page writes it: :func:`named_formula` in the wiki's notation.

    Raises:
        FactMissing: The build lacks the fact or the branch, or the formula cannot be written or
            differs from the rule.
    """
    fact = needs(next((one for one in every_rules_fact() if one.name == formula.fact), None), f"the {formula.fact} code fact")
    reader = source.repo(RuleReader)
    rule = needs(reader.rule(fact, formula.rule), f"the {formula.fact} {formula.rule} rule")
    try:
        return notation(named_formula(rule, formula.arguments, environment(reader)))
    except RuleRefused as error:
        raise FactMissing(f"{formula.fact} {formula.rule}{tuple(formula.arguments)}: {error}") from error


class RuleNotation(Shown):
    """A `RuleFormula` row's rule as :func:`written_rule` writes it."""

    formula: str

    @classmethod
    def of(cls, one: BaseModel, source: Source) -> Self:
        if not isinstance(one, RuleFormula):
            raise TypeError(f"RuleNotation writes a RuleFormula row's rule, not {type(one).__name__}")
        return cls(formula=written_rule(one, source))
