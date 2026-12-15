"""The engine's list test and text replace run inside a rule, on a fresh account."""

from __future__ import annotations

from typing import cast

from pydantic import BaseModel

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, read_facts
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.core.logic.new_account import build_profile
from idleonwikibot.core.logic.rule_environment import (
    Build,
    Environment,
    GameValue,
)
from idleonwikibot.facts._core.rules import RuleCalls, Rules
from idleonwikibot.facts.plumbing.rules.rule_calls import CalledRules
from idleonwikibot.repos._core.places import Place

BUNDLE = b"""
var Q={};
Q._customBlock_Gift=function(e,t,i){return "Has"==e?D.contains(a.engine.getGameAttribute("CustomLists").h.Kept,t)?1:0:"Tag"==e?c.asNumber(a.engine.getGameAttribute("CustomLists").h.Kept[0|c.asNumber(y.replace("Tag"+t,"Tag",""))]):0};
"""

GIFT = rules_fact("test_gift_rules", "Gift", ("Has", "Tag"), "the test's gift", place=Place("Rules"))
CALLS = Fact(name="rule_calls", at=WHOLE_FILE, about="the test's calls", read=CalledRules(lambda: (GIFT,)),
             gives=RuleCalls, place=Place("Rules"))


def _environment() -> tuple[Rules, Environment]:
    got, failed = read_facts(parse(BUNDLE), BUNDLE, (cast("Fact[BaseModel]", GIFT), cast("Fact[BaseModel]", CALLS)))
    assert not failed, failed
    sections: dict[str, GameValue] = {"Kept": [7, 8, 9]}
    built = Build(sections.__getitem__, frozenset({"DNSM"}), build_profile(None, ["Town"]))
    return Rules.model_validate(got[GIFT.name]), Environment(built, calls=RuleCalls.model_validate(got[CALLS.name]).calls)


def test_a_list_test_runs_on_its_arguments() -> None:
    rules, environment = _environment()
    assert (rules.rule("Has").at(environment, 8), rules.rule("Has").at(environment, 5)) == (1, 0)


def test_a_text_replace_runs_on_its_arguments() -> None:
    rules, environment = _environment()
    assert rules.rule("Tag").at(environment, 2) == 9
