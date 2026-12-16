"""The declared kinds that run a rule over levels: summed up to a row's bound, at each level the code tests on
its own, and every pair of arguments a rule answers on the row whose slot it reads. The bundle is a few lines
written for the test, in the minifier's spelling."""

from __future__ import annotations

from typing import Protocol, cast

from pydantic import BaseModel

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, read_facts
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.core.wiki.rule_pricing import priced
from idleonwikibot.facts._core.rules import RuleCalls
from idleonwikibot.facts.plumbing.rules.new_save_lists import NEW_SAVE_LISTS
from idleonwikibot.facts.plumbing.rules.one_time_updates import ONE_TIME_UPDATES
from idleonwikibot.facts.plumbing.rules.rule_calls import RULE_CALLS, CalledRules
from idleonwikibot.facts.plumbing.rules.seeded_random import SEEDED_RANDOM
from idleonwikibot.models._core.rule_price import RuleTested
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared import Answered, AnsweredRepo
from idleonwikibot.repos._core.levelled import AtRepo, SummedRepo, TestedRepo
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule
from idleonwikibot.repos._core.rule_runs import environment
from idleonwikibot.repos._core.version import Version

BUNDLE = b"""
var Q={};
Q._customBlock_Shop=function(e,t,i){return "Cost"==e?100==a.engine.getGameAttribute("Up")[0|t]?7:Math.round(Math.max(.6,1-k._customBlock_StampBonusOfTypeX("Ballz")/100)*(t+1)*(c.asNumber(a.engine.getGameAttribute("Up")[0|t])+1)):0};
Q._customBlock_Lamp=function(e,t,i){return "Bonus"==e?99==t?25*c.asNumber(a.engine.getGameAttribute("Up")[1][7]):(a.engine.getGameAttribute("DNSM").h.T="25,10;15,40",c.asNumber((""+(""+h.string(a.engine.getGameAttribute("DNSM").h.T)).split(";")[0|t]).split(",")[0|i])*c.asNumber(a.engine.getGameAttribute("Up")[1][0|Math.min(11,Math.round(4+2*t))])):0};
Q.load=function(){395>a.engine.getGameAttribute("DoOnceREAL")&&(a.engine.gameAttributes.h.DoOnceREAL=395.1)};
var Rand=function(e){this.init(e)};
Rand.prototype={hash:function(e,t){return null==t&&(t=5381),e=a.engine._mul(e,-862048943),t^=e=a.engine._mul(e<<15|e>>>17,461845907),t=a.engine._mul(t<<13|t>>>19,5)+-430675100,t=a.engine._mul(t^t>>16,-2048144789),(t=a.engine._mul(t^t>>13,-1028477387))^t>>16},init:function(e){this.seed=e;this.seed2=this.hash(e);0==this.seed&&(this.seed=1);0==this.seed2&&(this.seed2=1)},rand:function(){return this.seed=(65535&this.seed)*36969+(this.seed>>16),this.seed2=(65535&this.seed2)*18000+(this.seed2>>16),(1073741823&(this.seed<<16)+this.seed2)%10007/10007}};
"""

SHOP = rules_fact("test_level_shop", "Shop", ("Cost",), "the test's shop",
                  page_inputs={"Cost": {"L": "Up[t]", "stamp": 'StampBonusOfTypeX("Ballz")'}}, place=Place("Rules"))
LAMP = rules_fact("test_lamp", "Lamp", ("Bonus",), "the test's wishes",
                  page_inputs={"Bonus": {"L": "Up[1][Math.min(11,Math.round(4+2*t))]", "infinite": "Up[1][7]"}}, place=Place("Rules"))
CALLS = Fact(name=RULE_CALLS.name, at=WHOLE_FILE, about="the test's calls", read=CalledRules(lambda: (SHOP, LAMP)), gives=RuleCalls, place=Place("Rules"))


class MakesBuild(Protocol):
    """``tmp_build``: a throwaway build of the sections named."""

    def __call__(self, **sections: Json) -> Version: ...


def _facts() -> dict[str, Json]:
    got, failed = read_facts(parse(BUNDLE), BUNDLE, cast(tuple[Fact[BaseModel], ...], (SHOP, LAMP, ONE_TIME_UPDATES, SEEDED_RANDOM, NEW_SAVE_LISTS, CALLS)))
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
    declared = Rule(SHOP, "Cost", over=ShopRows, field="value", args=("level",), mode=Mode.SUMMED)


class ShopStampedTotalRepo(SummedRepo):
    place = Place("Arcade")
    declared = Rule(SHOP, "Cost", over=ShopRows, field="value", args=("level",), page={"stamp": 50}, mode=Mode.SUMMED)


class ShopAtRepo(AtRepo):
    place = Place("Arcade")
    declared = Rule(SHOP, "Cost", over=ShopRows, field="value", args=("level",), page={"stamp": 50}, mode=Mode.AT)


class Wishes(Repository[RuleTested]):
    """Eight wishes, each made count at ``Up[1][<its level>]``."""

    place = Place("Arcade")

    def build(self) -> None:
        for index in range(8):
            self.add(str(index), RuleTested(level=index, value=0))


class WishBonusRepo(AnsweredRepo):
    place = Place("Arcade")
    answered = Answered(LAMP, "Bonus", over=Wishes, slot_by="level")


class ShopStepRepo(TestedRepo):
    place = Place("Arcade")
    declared = Rule(SHOP, "Cost", arguments=(0,), offset=1, mode=Mode.TESTED)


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


def test_a_rule_answers_each_pair_until_it_refuses_on_the_row_whose_slot_it_reads(tmp_build: MakesBuild) -> None:
    version = tmp_build(_customblocks=_facts())
    repo = Loader(version).get(WishBonusRepo)
    found = {key: [(one.arguments, one.input, one.named) for one in row.answers] for key, row in repo.items()}
    # Group t is wish 4 + 2t, each bonus in its count; the branch the code tests (99) reads wish 7 by its own slot.
    assert found == {"4": [([0, 0], "L", None), ([0, 1], "L", None)], "6": [([1, 0], "L", None), ([1, 1], "L", None)],
                     "7": [([99, 0], "infinite", "L")]}
    rule, built = repo.rule(LAMP, "Bonus"), environment(repo)
    assert rule is not None
    # The table's text the rule parks on a scratch map is held as text; the second input is written as the row's L.
    assert [priced(rule, [1, 1], built).formula, priced(rule, [99, 0], built, "infinite", "L").formula] == ["40 * L", "25 * L"]
    assert not version.problems_by_repository()
