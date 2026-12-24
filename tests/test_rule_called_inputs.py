"""A page input a rule reaches through the rules it calls: declared on the caller, checked against the called
branches' reads, carried into every call at run time, and written out where the formula calls the rule reading it.
A second page input the page sets at a number (``page`` on a `RulePrice`) is read through the calls alike."""

from __future__ import annotations

import math
from typing import TypeGuard

import pytest
from pydantic import BaseModel

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, read_facts
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.core.logic.new_account import build_profile
from idleonwikibot.core.logic.rule_environment import Build, Environment, GameValue
from idleonwikibot.core.wiki.cost_formula import at
from idleonwikibot.core.wiki.rule_pricing import priced
from idleonwikibot.facts._core.rules import RuleCalls, Rules
from idleonwikibot.facts.plumbing.rules.rule_calls import RULE_CALLS, CalledRules
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule

BUNDLE = b"""
var Q={};
Q._customBlock_Book=function(e,t,i){return "Share"==e?(i=a.engine.getGameAttribute("DNSM"),Object.prototype.hasOwnProperty.call(i.h,"Qty")?0==m._customBlock_Book("Open",t,0)?0:Math.min(1,c.asNumber(a.engine.getGameAttribute("DNSM").h.Qty[0|t])/c.asNumber(a.engine.getGameAttribute("CustomLists").h.Keys[0|t])):0):"Points"==e?Math.ceil(100*m._customBlock_Book("Share",t,0)):"Open"==e?c.asNumber(a.engine.getGameAttribute("Level"))>=m._customBlock_Book("Req",t,0)?1:0:"Req"==e?10*t:0};
"""

#: The quantity, read only by ``Share``; the level, read only by ``Open``.
BOOK = rules_fact(
    "test_book_rules", "Book", ("Share", "Points", "Open", "Req"), "the test's book",
    page_inputs={"Points": {"L": "DNSM.h.Qty[t]", "level": "Level"}}, place=Place("Rules"),
)

CALLS = Fact(name=RULE_CALLS.name, at=WHOLE_FILE, about="the test's calls", read=CalledRules(lambda: (BOOK,)),
             gives=RuleCalls, place=Place("Rules"))

SECTIONS: dict[str, GameValue] = {"Keys": [4, 8]}


def _facts(*declared: object) -> tuple[Fact[BaseModel], ...]:
    """The declared facts as the reader takes them, whatever record each gives."""
    return tuple(one for one in declared if _a_fact(one))


def _a_fact(one: object) -> TypeGuard[Fact[BaseModel]]:
    """Whether ``one`` is a fact: each fact's record is a model."""
    return isinstance(one, Fact)


@pytest.fixture(scope="module")
def book() -> Rules:
    records, failed = read_facts(parse(BUNDLE), BUNDLE, _facts(BOOK))
    assert not failed, failed
    return Rules.model_validate(records[BOOK.name])


@pytest.fixture(scope="module")
def environment() -> Environment:
    records, failed = read_facts(parse(BUNDLE), BUNDLE, _facts(CALLS))
    assert not failed, failed
    calls = RuleCalls.model_validate(records[CALLS.name])
    built = Build(SECTIONS.__getitem__, frozenset({"DNSM"}), build_profile(None, ["Town"]))
    return Environment(built, calls=calls.calls)


def test_an_input_a_called_branch_reads_is_declared_on_the_caller(book: Rules) -> None:
    assert book.rules["Points"].page_inputs == {"L": "DNSM.h.Qty[t]", "level": "Level"}


def test_an_input_no_branch_it_reaches_reads_refuses_the_fact() -> None:
    wrong = rules_fact("test_wrong_book", "Book", ("Req",), "x", page_inputs={"Req": {"L": "DNSM.h.Qty[t]"}},
                       place=Place("Rules"))
    _records, failed = read_facts(parse(BUNDLE), BUNDLE, _facts(wrong))
    assert "no longer reads its page input DNSM.h.Qty[t]" in str(failed)


def test_the_inputs_reach_every_rule_the_run_calls(book: Rules, environment: Environment) -> None:
    points = book.rule("Points")
    # Line 1 opens at level 10 (`Req`) and counts its quantity against 8 keys.
    assert points.at(environment, 1, L=4, level=9) == 0
    assert points.at(environment, 1, L=4, level=10) == 50


def test_the_formula_writes_out_the_called_rule_reading_the_input(book: Rules, environment: Environment) -> None:
    points = book.rule("Points")
    formula = priced(points, [1], environment, page={"level": 10}).formula
    for quantity in (0, 3, 8, 20):
        assert math.isclose(at(formula, quantity), points.at(environment, 1, L=quantity, level=10))


def test_only_a_priced_or_at_rule_sets_an_input_from_its_row() -> None:
    with pytest.raises(TypeError, match="page_from"):
        Rule(BOOK, "Points", over=object, field="opens_at", mode=Mode.SUMMED, page_from={"level": "opens_at"})
