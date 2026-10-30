"""The declared kinds that run a rule over levels: summed up to a row's bound, and at each level the
code tests on its own. The bundle is a few lines written for the test, in the minifier's spelling."""

from __future__ import annotations

from typing import Protocol, cast

from pydantic import BaseModel

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, read_facts
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.facts._core.rules import RuleCalls
from idleonwikibot.facts.plumbing.rules.one_time_updates import ONE_TIME_UPDATES
from idleonwikibot.facts.plumbing.rules.rule_calls import RULE_CALLS, CalledRules
from idleonwikibot.models._core.rule_price import RuleTested
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.levelled import (
    At,
    AtRepo,
    Summed,
    SummedRepo,
    Tested,
    TestedRepo,
)
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.version import Version

BUNDLE = b"""
var Q={};
Q._customBlock_Shop=function(e,t,i){return "Cost"==e?100==a.engine.getGameAttribute("Up")[0|t]?7:Math.round(Math.max(.6,1-k._customBlock_StampBonusOfTypeX("Ballz")/100)*(t+1)*(c.asNumber(a.engine.getGameAttribute("Up")[0|t])+1)):0};
Q.load=function(){395>a.engine.getGameAttribute("DoOnceREAL")&&(a.engine.gameAttributes.h.DoOnceREAL=395.1)};
"""

SHOP = rules_fact("test_level_shop", "Shop", ("Cost",), "the test's shop",
                  page_inputs={"Cost": {"L": "Up[t]", "stamp": 'StampBonusOfTypeX("Ballz")'}}, place=Place("Rules"))
CALLS = Fact(name=RULE_CALLS.name, at=WHOLE_FILE, about="the test's calls", read=CalledRules(lambda: (SHOP,)), gives=RuleCalls, place=Place("Rules"))


class MakesBuild(Protocol):
    """``tmp_build``: a throwaway build of the sections named."""

    def __call__(self, **sections: Json) -> Version: ...


def _facts() -> dict[str, Json]:
    got, failed = read_facts(parse(BUNDLE), BUNDLE, cast(tuple[Fact[BaseModel], ...], (SHOP, ONE_TIME_UPDATES, CALLS)))
    assert not failed, failed
    return got


class ShopRows(Repository[RuleTested]):
    """Two rows, each with the level its price is summed up to."""

    place = Place("Arcade")

    def build(self) -> None:
        for index in range(2):
            self.add(str(index), RuleTested(level=index, value=3))


class ShopTotalRepo(SummedRepo):
    place = Place("Arcade")
    summed = Summed(SHOP, "Cost", over=ShopRows, upto="value", args=("level",))


class ShopStampedTotalRepo(SummedRepo):
    place = Place("Arcade")
    summed = Summed(SHOP, "Cost", over=ShopRows, upto="value", args=("level",), page={"stamp": 50})


class ShopAtRepo(AtRepo):
    place = Place("Arcade")
    at_level = At(SHOP, "Cost", over=ShopRows, at="value", args=("level",), page={"stamp": 50})


class ShopStepRepo(TestedRepo):
    place = Place("Arcade")
    tested = Tested(SHOP, "Cost", arguments=(0,), offset=1)


def test_a_rule_is_summed_up_to_each_rows_bound_a_fresh_account_holding_no_stamp(tmp_build: MakesBuild) -> None:
    version = tmp_build(_customblocks=_facts())
    assert [one.total for one in Loader(version).get(ShopTotalRepo).as_list] == [6, 12]
    # The stamp past the floor the rule holds its discount at: 0.6 of each price, rounded.
    assert [one.total for one in Loader(version).get(ShopStampedTotalRepo).as_list] == [4, 7]
    assert not version.problems_by_repository()


def test_a_rule_runs_at_each_level_its_code_tests_keyed_past_it(tmp_build: MakesBuild) -> None:
    version = tmp_build(_customblocks=_facts())
    assert [(key, one.value) for key, one in Loader(version).get(ShopStepRepo).items()] == [("101", 7)]


def test_a_rule_runs_on_each_row_at_the_level_the_row_holds(tmp_build: MakesBuild) -> None:
    version = tmp_build(_customblocks=_facts())
    # Level 3 with the stamp past its floor: 0.6 of (t + 1) * 4, rounded.
    assert [(one.level, one.value) for one in Loader(version).get(ShopAtRepo).as_list] == [(3, 2), (3, 5)]
