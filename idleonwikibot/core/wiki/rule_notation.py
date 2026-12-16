"""A rule written as formula text: each term the page sets by its name, each server value at the build's.

A rule whose every term is the player's (a multiplier made of bonuses and a run's state) prices no
level: the page shows the rule itself. Each term its fact declares a page input is named by that
input (``FractalIslandBonus``, ``CardBonus65``) while the formula is checked against the rule run with
every term bound (:func:`core.wiki.rule_pricing.named_formula`); each server variable it reads is written as the value the
server held for the build. The page then writes it in the wiki's notation with each input as the
wiki's words for it: the sources the bonus index lists for its term, linked. **An input the bonus
index gives no source refuses the whole formula**: a code name is never published.
"""

from __future__ import annotations

import re
from collections.abc import Mapping, Sequence
from typing import NamedTuple, Self

from pydantic import BaseModel

from idleonwikibot.core.wiki.cost_formula import notation, number
from idleonwikibot.core.wiki.fact_missing import FactMissing, needs
from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.rule_pricing import written_formula
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.words import listed
from idleonwikibot.facts._core.rules import GameRule
from idleonwikibot.facts.plumbing.rules.rule_calls import every_rules_fact
from idleonwikibot.models._core.rule_price import RuleFormula
from idleonwikibot.repos._core.declared import RuleReader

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


def _rule_of(formula: RuleFormula, source: Source) -> GameRule:
    fact = needs(next((one for one in every_rules_fact() if one.name == formula.fact), None), f"the {formula.fact} code fact")
    return needs(source.repo(RuleReader).rule(fact, formula.rule), f"the {formula.fact} {formula.rule} rule")


def written_rule(formula: RuleFormula, source: Source) -> str:
    """A row's rule as the page writes it: :func:`written_formula` in the wiki's notation, each page
    input as its sources' words (:func:`worded_inputs`).

    Raises:
        FactMissing: The build lacks the fact or the branch, the formula cannot be written or
            differs from the rule, or an input has no words.
    """
    rule = _rule_of(formula, source)
    written = notation(written_formula(formula, source))
    return worded(written, worded_inputs(rule.page_inputs, TERM_SOURCES))


def rule_in_words(
    formula: RuleFormula, source: Source, words: Mapping[str, str], counter: str, bound: Mapping[str, float] | None = None,
    times: float = 1,
) -> str:
    """A row's rule as a reader reads it, in plain text: :func:`written_formula` (``bound`` page inputs
    at their numbers) in the wiki's notation, ``L`` as ``counter`` and each other page input as its
    ``words`` (the game's names the page's row carries); times ``times`` where it is not 1 (a share of
    what the rule gives, as the code takes it).

    Raises:
        FactMissing: As :func:`written_formula`, or a page input left in the formula with no words.
    """
    rule = _rule_of(formula, source)
    held = written_formula(formula, source, bound)
    written = notation(held if times == 1 else f"({held}) * {number(times)}", counter=counter)
    if unworded := sorted(({found.group() for found in NAME.finditer(written)} & set(rule.page_inputs)) - {"L", *words}):
        raise FactMissing(f"{formula.fact} {formula.rule}: no words for {', '.join(unworded)}")
    return worded(written, words)


class RuleNotation(Shown):
    """A `RuleFormula` row's rule as :func:`written_rule` writes it."""

    formula: str

    @classmethod
    def of(cls, one: BaseModel, source: Source, **given: object) -> Self:
        if not isinstance(one, RuleFormula):
            raise TypeError(f"RuleNotation writes a RuleFormula row's rule, not {type(one).__name__}")
        return super().of(one, source, formula=written_rule(one, source))
