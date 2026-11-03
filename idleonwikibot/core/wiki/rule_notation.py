"""A rule written as formula text: each term the page sets by its name, each server value at the build's.

A rule whose every term is the player's (a multiplier made of bonuses and a run's state) prices no
level: the page shows the rule itself. Each term its fact declares a page input is named by that
input (``FractalIslandBonus``, ``CardBonus65``) while the formula is checked against the rule run with
every term bound, at :data:`CHECKED_INPUTS`; each server variable it reads is written as the value the
server held for the build. The page then writes it in the wiki's notation with each input as the
wiki's words for it: the sources the bonus index lists for its term, linked. **An input the bonus
index gives no source refuses the whole formula**: a code name is never published.
"""

from __future__ import annotations

import math
import re
from collections.abc import Mapping, Sequence
from typing import NamedTuple, Self

from pydantic import BaseModel

from idleonwikibot.core.logic.rule_environment import SERVER, Environment, GameValue
from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.core.wiki.cost_formula import at, folded, notation
from idleonwikibot.core.wiki.fact_missing import FactMissing, needs
from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.rule_pricing import SAME
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.words import listed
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


#: A name in a written formula.
NAME = re.compile(r"\b[A-Za-z_]\w*\b")

#: The sources read for each term (by :func:`same_term`), as the wiki names them. None are read
#: yet, so every written rule refuses: a code name is never published.
TERM_SOURCES: Mapping[str, Sequence[TermSource]] = {}


def same_term(term: str) -> str:
    """A term as both a rules fact and the bonus index write it: no spaces, one kind of quote."""
    return re.sub(r"\s+", "", term).replace("'", '"')


class TermSource(NamedTuple):
    """One source the bonus index lists for a term, as the wiki names it."""

    name: str
    system: str
    page: str = ""


def worded_inputs(inputs: Mapping[str, str], sources: Mapping[str, Sequence[TermSource]]) -> dict[str, str]:
    """Each page input (name to term) as the wiki's words, from the sources listed for each term
    (by :func:`same_term`).

    One source is its name, linked to its page; several are their system, linked, with their names.

    Raises:
        FactMissing: Naming every input whose term has no source.
    """
    words: dict[str, str] = {}
    unworded: list[str] = []
    for name, term in sorted(inputs.items()):
        found = sources.get(same_term(term))
        if not found:
            unworded.append(name)
        elif len(found) == 1:
            words[name] = _link(found[0].page, found[0].name)
        else:
            words[name] = f"{_link(found[0].page, found[0].system)} ({listed(one.name for one in found)})"
    if unworded:
        raise FactMissing(f"no words for {', '.join(unworded)}: the bonus index lists no source for their terms")
    return words


def _link(page: str, words: str) -> str:
    return words if not page else f"[[{page}]]" if page == words else f"[[{page}|{words}]]"


def worded(formula: str, words: Mapping[str, str]) -> str:
    """``formula`` (the wiki's notation) with each input's name as its words."""
    out: list[str] = []
    at = 0
    for found in NAME.finditer(formula):
        start, end = found.span()
        out += [formula[at:start], words.get(formula[start:end], formula[start:end])]
        at = end
    return "".join([*out, formula[at:]])


def written_rule(formula: RuleFormula, source: Source) -> str:
    """A row's rule as the page writes it: :func:`named_formula` in the wiki's notation, each page
    input as its sources' words (:func:`worded_inputs`).

    Raises:
        FactMissing: The build lacks the fact or the branch, the formula cannot be written or
            differs from the rule, or an input has no words.
    """
    fact = needs(next((one for one in every_rules_fact() if one.name == formula.fact), None), f"the {formula.fact} code fact")
    reader = source.repo(RuleReader)
    rule = needs(reader.rule(fact, formula.rule), f"the {formula.fact} {formula.rule} rule")
    try:
        written = notation(named_formula(rule, formula.arguments, environment(reader)))
    except RuleRefused as error:
        raise FactMissing(f"{formula.fact} {formula.rule}{tuple(formula.arguments)}: {error}") from error
    return worded(written, worded_inputs(rule.page_inputs, TERM_SOURCES))


class RuleNotation(Shown):
    """A `RuleFormula` row's rule as :func:`written_rule` writes it."""

    formula: str

    @classmethod
    def of(cls, one: BaseModel, source: Source, **given: object) -> Self:
        if not isinstance(one, RuleFormula):
            raise TypeError(f"RuleNotation writes a RuleFormula row's rule, not {type(one).__name__}")
        return super().of(one, source, formula=written_rule(one, source))
