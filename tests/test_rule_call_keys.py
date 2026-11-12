"""A rule calling a dispatch with a key worked out at run time, or a block that answers a fresh account.

The bundle is a few lines written for the test, in the minifier's spelling: a curve dispatch the rule
reaches through a section's text, and a stamp total the code keeps in a cache rather than a dispatch.
"""

from __future__ import annotations

from typing import cast

import pytest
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
from idleonwikibot.facts.plumbing.rules.rule_calls import RULE_CALLS, CalledRules
from idleonwikibot.repos._core.places import Place

BUNDLE = b"""
var Q={};
Q._customBlock_Shop=function(e,t,i){return "Grow"==e?m._customBlock_Curves(a.engine.getGameAttribute("CustomLists").h.CurveOf[0|t],2,3):"Price"==e?10*Math.max(.6,1-k._customBlock_StampBonusOfTypeX("GoldBallz")/100):0};
Q._customBlock_Curves=function(e,t,i){return "add"==e?t*i:"decay"==e?t*i/(i+t):0};
Q._customBlock_StampBonusOfTypeX=function(e){var t=a.engine.getGameAttribute("DNSM");return t.h.StampBonuses_Map_Of_Val.h[e]};
"""

SHOP = rules_fact("test_curve_shop", "Shop", ("Grow", "Price"), "the test's shop", place=Place("Rules"))
CALLS = Fact(name=RULE_CALLS.name, at=WHOLE_FILE, about="the test's calls", read=CalledRules(lambda: (SHOP,)), gives=RuleCalls, place=Place("Rules"))
SECTIONS: dict[str, GameValue] = {"CurveOf": ["add", "decay"]}


@pytest.fixture(scope="module")
def read() -> tuple[Rules, RuleCalls]:
    got, failed = read_facts(parse(BUNDLE), BUNDLE, cast(tuple[Fact[BaseModel], ...], (SHOP, CALLS)))
    assert not failed, failed
    return Rules.model_validate(got[SHOP.name]), RuleCalls.model_validate(got[CALLS.name])


def test_a_run_time_key_stores_every_branch_of_its_dispatch(read: tuple[Rules, RuleCalls]) -> None:
    _shop, calls = read
    assert {"Curves.add", "Curves.decay"} <= set(calls.calls)
    assert "Curves" not in calls.unanswered


def test_the_rule_runs_the_branch_its_key_picks_and_a_fresh_account_holds_no_stamp(read: tuple[Rules, RuleCalls]) -> None:
    shop, calls = read
    built = Build(SECTIONS.__getitem__, frozenset({"DNSM"}), build_profile(None, ["Town"]))
    environment = Environment(built, calls=calls.calls)
    assert shop.rule("Grow").at(environment, 0) == 6
    assert shop.rule("Grow").at(environment, 1) == pytest.approx(1.2)
    assert shop.rule("Price").at(environment, 0) == 10
