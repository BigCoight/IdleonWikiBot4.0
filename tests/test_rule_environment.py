"""A rule run against a build: what the facts pass says it reads, and the environment that answers it.

The bundle here is a few lines written for the test, in the minifier's spelling: a dispatch whose
branches read a section, the save, the scene, the scratch map and each other, and a second dispatch
the first hands the keys it does not hold.
"""

from __future__ import annotations

from typing import Any

import pytest
from conftest import MakesBuild

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, read_facts
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.core.logic.new_account import build_profile
from idleonwikibot.core.logic.recorded import Recorded, run_recorded
from idleonwikibot.core.logic.rule_environment import (
    Build,
    Environment,
    GameValue,
    run_branch,
)
from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.core.wiki import rule_pricing
from idleonwikibot.core.wiki.blocks import Values
from idleonwikibot.core.wiki.rule_pricing import priced
from idleonwikibot.core.wiki.sampled import Sampled
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.facts._core.rules import RuleCalls, Rules
from idleonwikibot.facts.plumbing.rules.one_time_updates import ONE_TIME_UPDATES
from idleonwikibot.facts.plumbing.rules.rule_calls import RULE_CALLS, CalledRules
from idleonwikibot.models._core.rule_price import RulePrice, RuleValue
from idleonwikibot.models.world_5.the_caverns.camp_row import CampEntry
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.bound_rules import ValuedRepo
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.declared import PricedRepo, SteppedRepo
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule

BUNDLE = b"""
var Q={};
Q._customBlock_Shop=function(e,t,i){return "Cost"==e?Math.pow(c.asNumber(a.engine.getGameAttribute("CustomLists").h.ShopCosts[0|t]),c.asNumber(a.engine.getGameAttribute("Shop")[2][0|t]))*(1/(1+m._customBlock_Shop("Discount",t,0)/100)):"Discount"==e?c.asNumber(a.engine.getGameAttribute("Shop")[3][0|t]):"Scene"==e?-1!=c.getCurrentSceneName().indexOf("Tutorial")?0:1:"Total"==e?(_=a.engine.getGameAttribute("DNSM"),_.h.x=0,m._customBlock_Shop("Sum",t,0)):"Odd"==e?zz+t:"Points"==e?Math.max(1,k._customBlock_Log2(m._customBlock_Shop("Held",777,0))):"Once"==e?a.engine.getGameAttribute("DoOnceREAL"):m._customBlock_Shop2(e,t,i)};
Q._customBlock_Shop2=function(e,t,i){if("Sum"==e){for(r=0,n=0;t>n;n++)r=r+a.engine.getGameAttribute("CustomLists").h.ShopCosts[n];return r}return 0};
Q._customBlock_Log2=function(e){return Math.log(Math.max(e,1))/.6931471805599453};
Q.load=function(){389>a.engine.getGameAttribute("DoOnceREAL")&&(a.engine.gameAttributes.h.DoOnceREAL=389.1);395>a.engine.getGameAttribute("DoOnceREAL")&&(a.engine.gameAttributes.h.DoOnceREAL=395.1);a.engine.gameAttributes.h.DoOnceREAL=0};
"""

SHOP = rules_fact(
    "test_shop_rules", "Shop", ("Cost", "Discount", "Scene", "Total", "Odd", "Points", "Once"), "the test's shop",
    page_inputs={"Cost": {"L": "Shop[2][t]"}, "Points": {"gambitPoints": 'Shop("Held",777,0)'}},
    place=Place("Rules"),
)

#: The test's call store: the branches the shop's rules call, as ``rule_calls`` holds them.
CALLS = Fact(name=RULE_CALLS.name, at=WHOLE_FILE, about="the test's calls", read=CalledRules(lambda: (SHOP,)), gives=RuleCalls, place=Place("Rules"))

SECTIONS: dict[str, GameValue] = {"ShopCosts": [2, 3, 4]}


def _read(*facts: Fact[Any], refused: str = "") -> dict[str, Any]:
    """The facts read from the test's bundle; with ``refused``, a refusal naming it is expected."""
    got, failed = read_facts(parse(BUNDLE), BUNDLE, facts)
    assert (refused in " ".join(failed.values())) if refused else not failed, failed
    return got


@pytest.fixture(scope="module")
def shop() -> Rules:
    return Rules.model_validate(_read(SHOP)[SHOP.name])


@pytest.fixture(scope="module")
def calls() -> RuleCalls:
    return RuleCalls.model_validate(_read(CALLS)[CALLS.name])


@pytest.fixture
def environment(calls: RuleCalls) -> Environment:
    built = Build(SECTIONS.__getitem__, frozenset({"DNSM"}), build_profile(395.1, ["TutorialA", "Town"]))
    return Environment(built, calls=calls.calls)


class TestReads:
    def test_each_term_is_classified_by_kind(self, shop: Rules) -> None:
        reads = shop.rules["Cost"].reads
        assert (reads.arguments, reads.data, reads.attributes, reads.calls) == (["t"], ["ShopCosts"], ["Shop"], ["Shop.Discount"])
        assert shop.rules["Scene"].reads.engine == ["engine.getCurrentSceneName()"]
        assert shop.rules["Odd"].reads.unknown == ["zz"]

    def test_the_branches_called_are_stored_once_through_the_hand_over(self, calls: RuleCalls) -> None:
        assert set(calls.calls) == {"Shop.Discount", "Shop.Sum", "Log2"}
        assert calls.calls["Shop.Sum"].reads.data == ["ShopCosts"]

    def test_a_call_a_page_sets_is_not_followed(self, shop: Rules, calls: RuleCalls) -> None:
        assert "Shop.Held" not in calls.calls
        assert shop.rules["Points"].page_inputs == {"gambitPoints": 'Shop("Held",777,0)'}

    def test_a_page_input_the_rule_does_not_read_refuses_the_fact(self) -> None:
        wrong = rules_fact("test_wrong", "Shop", ("Scene",), "x", page_inputs={"Scene": {"L": "Shop[9]"}}, place=Place("Rules"))
        with pytest.raises(AssertionError, match=r"no longer reads its page input Shop\[9\]"):
            _read(wrong)

    def test_the_value_after_a_load_is_the_last_update(self) -> None:
        assert _read(ONE_TIME_UPDATES)[ONE_TIME_UPDATES.name] == {"after_load": 395.1}


class TestRuns:
    def test_sections_and_a_fresh_save_answer_with_only_the_page_input(self, shop: Rules, environment: Environment) -> None:
        cost = shop.rule("Cost")
        assert cost.at(environment, 1) == 1  # 3 ** 0: a new account's level
        assert cost.at(environment, 1, L=2) == 9

    def test_a_fresh_call_answers_a_new_accounts_value_not_its_stored_branch(self, environment: Environment) -> None:
        stored = {"RunCodeOfTypeXforThingY.CardLv": Recorded("unbound_actor_list.length")}
        test = '2>x._customBlock_RunCodeOfTypeXforThingY("CardLv","wolfC")'
        with pytest.raises(RuleRefused):
            run_recorded(test, environment.with_calls(stored))
        # No card is held: its level is 0, below 2.
        assert run_recorded(test, environment.with_calls(stored).with_fresh(frozenset(stored))) is True

    def test_a_recorded_test_reads_the_pages_input(self, environment: Environment) -> None:
        assert [run_recorded("3!=s", environment, {"s": at}) for at in (2, 3)] == [True, False]

    def test_a_named_slot_is_read_by_the_rule_it_calls(self, shop: Rules, environment: Environment) -> None:
        discounted = environment.with_slots({("Shop", (3,)): 50})
        assert shop.rule("Cost").at(discounted, 1, L=2) == pytest.approx(6)

    def test_a_save_list_is_as_long_as_its_last_named_slot(self, environment: Environment) -> None:
        # A rule that returns early on an empty save goes on where the page names a slot in it.
        guarded = Recorded("i", ("t", "i"), (
            'if(0==a.engine.getGameAttribute("Shop").length||0==a.engine.getGameAttribute("Shop")[3][0|t])return 0;',))
        assert run_branch(guarded, (1, 10), environment) == 0
        assert run_branch(guarded, (1, 10), environment.with_slots({("Shop", (3, 1)): 1})) == 10
        lengths = Recorded('a.engine.getGameAttribute("Shop")[3].length')
        assert run_branch(lengths, (), environment.with_slots({("Shop", (3, 1)): 1, ("Shop", (5, 9)): 1})) == 2

    def test_the_scene_is_past_the_tutorial(self, shop: Rules, environment: Environment) -> None:
        assert shop.rule("Scene").at(environment) == 1

    def test_a_called_rule_runs_its_loop_with_the_scratch_map(self, shop: Rules, environment: Environment) -> None:
        assert shop.rule("Total").at(environment, 3) == 9

    def test_the_profile_holds_the_value_after_a_load(self, shop: Rules, environment: Environment) -> None:
        assert shop.rule("Once").at(environment) == 395.1

    def test_an_unknown_term_is_refused_by_name(self, shop: Rules, environment: Environment) -> None:
        with pytest.raises(RuleRefused, match="zz"):
            shop.rule("Odd").at(environment, 1)

    def test_an_undeclared_page_input_is_refused(self, shop: Rules, environment: Environment) -> None:
        with pytest.raises(RuleRefused, match="declares no page input level"):
            shop.rule("Cost").at(environment, 1, level=2)


class TestFormulas:
    def test_the_page_input_is_written_by_its_name(self, shop: Rules, environment: Environment) -> None:
        assert priced(shop.rule("Cost"), (1,), environment).formula == "pow(3, L)"

    def test_a_called_rule_on_the_input_is_written_out(self, shop: Rules, environment: Environment) -> None:
        formula = priced(shop.rule("Points"), (), environment, "gambitPoints").formula
        assert formula == "max(1, log(max(gambitPoints, 1)) / 0.6931471805599453)"


class ShopRowRepo(Repository[CampEntry]):
    """Three rows of the section the rules pick by their first argument."""

    sections = ("ShopCosts",)
    place = Place("The Caverns")

    def build(self) -> None:
        for index in range(3):
            self.add(str(index), CampEntry(index=index, text=f"row_{index}"))


class ShopPriceRepo(PricedRepo):
    """Priced (Mode.PRICED) by the rows its rule's argument picks: no fields named."""

    place = Place("The Caverns")
    declared = Rule(SHOP, "Cost", over=ShopRowRepo, mode=Mode.PRICED)


def test_a_priced_rows_arguments_are_its_key_where_the_rule_picks_the_row(tmp_build: MakesBuild) -> None:
    version = tmp_build(ShopCosts=SECTIONS["ShopCosts"], _customblocks=_read(SHOP, ONE_TIME_UPDATES, CALLS))
    built = Loader(version).get(ShopPriceRepo)
    assert [(one.rule, one.arguments, one.input) for one in built.as_list] == [("Cost", [0], "L"), ("Cost", [1], "L"), ("Cost", [2], "L")]
    assert not version.problems_by_repository()


class ShopStepRepo(SteppedRepo):
    """Stepped (Mode.STEPPED) by the one save slot its rule reads: no slot named."""

    place = Place("The Caverns")
    declared = Rule(SHOP, "Discount", over=ShopRowRepo, args=("index",), mode=Mode.STEPPED)


class ShopCostStepRepo(SteppedRepo):
    """A rule reading two save slots by number, with neither named."""

    place = Place("The Caverns")
    declared = Rule(SHOP, "Cost", over=ShopRowRepo, args=("index",), mode=Mode.STEPPED)


def test_the_page_chooses_how_far_a_stepped_rule_runs(tmp_build: MakesBuild) -> None:
    version = tmp_build(ShopCosts=SECTIONS["ShopCosts"], _customblocks=_read(SHOP, ONE_TIME_UPDATES, CALLS))
    series = Sampled((ShopStepRepo,), range(1, 4), offset=1).series(Source.for_version(version))
    assert [(one.key, [step.values[0] for step in one.steps]) for one in series] == [
        ("0", [0, 1, 2]), ("1", [0, 1, 2]), ("2", [0, 1, 2])]


def test_a_rule_reading_several_slots_names_the_one_a_step_sets(tmp_build: MakesBuild) -> None:
    version = tmp_build(ShopCosts=SECTIONS["ShopCosts"], _customblocks=_read(SHOP, ONE_TIME_UPDATES, CALLS))
    assert not Loader(version).get(ShopCostStepRepo).as_list
    assert any("declare field=" in one for one in version.problems_by_repository()[""])


class ShopRowRow(CampEntry):
    """A shop row with its price."""

    cost: RulePrice | None = None


class ShopRow(Combined[ShopRowRow]):
    """Each row with its price, the priced rule held whole as one column."""

    primary = ShopRowRepo
    joins = (Join(ShopPriceRepo, into="cost"),)


class ShopPage(Subject):
    """A page of the shop: its rows with their price formulas, and a grid of discounts."""

    place = Place("The Caverns")
    costs = Table(ShopRow, key="index", order="index")
    discounts = Values(Sampled((ShopStepRepo,), range(1, 3), offset=1), key="key", under="grids.discounts")


def test_a_combined_row_holds_a_priced_rule_as_one_column(tmp_build: MakesBuild) -> None:
    version = tmp_build(ShopCosts=SECTIONS["ShopCosts"], _customblocks=_read(SHOP, ONE_TIME_UPDATES, CALLS))
    row = Loader(version).get(ShopRow).get("1")
    assert row is not None
    assert row.model_dump()["cost"] == {"fact": SHOP.name, "rule": "Cost", "arguments": [1], "input": "L",
                                         "named": None, "page": {}}


def _at(value: Json, *path: str) -> Json:
    """The value at ``path`` down a page's nested objects."""
    for key in path:
        assert isinstance(value, dict), key
        value = value[key]
    return value


def test_a_page_writes_a_priced_column_as_its_formula_and_a_range_as_values(
        tmp_build: MakesBuild, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(rule_pricing, "every_rules_fact", lambda: [SHOP])
    version = tmp_build(ShopCosts=SECTIONS["ShopCosts"], _customblocks=_read(SHOP, ONE_TIME_UPDATES, CALLS))
    tables: Json = ShopPage(Source.for_version(version), "1.00").payload()["_tables"]
    rows = _at(tables, "costs", "rows")
    assert isinstance(rows, list)
    assert [(_at(one, "index"), _at(one, "cost")) for one in rows] == [(0, "pow(2, L)"), (1, "pow(3, L)"), (2, "pow(4, L)")]
    assert _at(tables, "values", "values", "grids", "discounts", "0") == {"steps": [{"at": 1, "values": [0]}, {"at": 2, "values": [1]}]}


class ShopTotalRepo(ValuedRepo):
    """The sum of the costs before each row: a number per row, its argument bound to a field."""

    place = Place("The Caverns")
    declared = Rule(SHOP, "Total", over=ShopRowRepo, terms=(("t", "index"),), mode=Mode.VALUED)


class ShopOnceRepo(ValuedRepo):
    """A rule of no row: one value, keyed by the rule."""

    place = Place("The Caverns")
    declared = Rule(SHOP, "Once", mode=Mode.VALUED)


def test_a_valued_rule_runs_on_each_row_and_once_with_no_source(tmp_build: MakesBuild) -> None:
    version = tmp_build(ShopCosts=SECTIONS["ShopCosts"], _customblocks=_read(SHOP, ONE_TIME_UPDATES, CALLS))
    loader = Loader(version)
    assert [(one.row, one.value) for one in loader.get(ShopTotalRepo).as_list] == [("0", 0), ("1", 2), ("2", 5)]
    assert loader.get(ShopOnceRepo).as_list == [RuleValue(fact=SHOP.name, rule="Once", row="Once", value=395.1)]
    assert not [one for one in version.problems_by_repository()[""] if "refused" in one]
