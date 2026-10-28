"""Collect, PerBranch, Join and Run: each read on a snippet in the bundle's own form."""

from __future__ import annotations

from typing import Any

import pytest

from idleonwikibot.core.extract.code_literals import function_body
from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.rule_expressions import RulesRead
from idleonwikibot.facts.shapes.anchors import Literal, Name
from idleonwikibot.facts.shapes.branches import Keyed, PerBranch
from idleonwikibot.facts.shapes.collect import Behaviour, Collect, Method
from idleonwikibot.facts.shapes.holes import Code, Int, Text
from idleonwikibot.facts.shapes.join import InBlock, Join
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.run import BranchOf, Count, Run
from idleonwikibot.facts.shapes.values import table

SCENES = (
    'z["scripts.SceneEvents_1"]=a,a.__name__="scripts.SceneEvents_1",a.prototype=E(b.prototype,'
    '{init:function(){a.engine.gameAttributes.h.dummyMonsterTYPE="mushG";a.engine.gameAttributes.h.dummyMonsterTYPE="frogG";a.engine.gameAttributes.h.dummyMonsterTYPE="mushG"}});'
    'z["scripts.SceneEvents_2"]=a,a.__name__="scripts.SceneEvents_2",a.prototype=E(b.prototype,'
    '{init:function(){a.engine.gameAttributes.h.dummyMonsterTYPE="slimeG"}});'
    'q.spawn=function(e){a.engine.gameAttributes.h.dummyMonsterTYPE=e};'
)


def read(reader: Any, code: str) -> Any:
    raw = code.encode()
    return reader(parse(raw).root_node, raw)


def test_collect_groups_each_match_by_the_class_it_sits_in() -> None:
    reader = Collect(
        "dummyMonsterTYPE = $monster", holes={"monster": Text()},
        anchor=Name("dummyMonsterTYPE"), by=Behaviour("scripts.SceneEvents_"),
    )
    assert read(reader, SCENES) == {
        "1": [{"monster": "mushG"}, {"monster": "frogG"}, {"monster": "mushG"}],
        "2": [{"monster": "slimeG"}],
    }


def test_collect_groups_by_method_and_by_a_hole() -> None:
    by_method = Collect(
        "dummyMonsterTYPE = $monster", holes={"monster": Text()}, anchor=Name("dummyMonsterTYPE"), by=Method(),
    )
    assert list(read(by_method, SCENES)) == ["SceneEvents_1.init", "SceneEvents_2.init"]
    by_hole = Collect(
        "dummyMonsterTYPE = $monster", holes={"monster": Text()}, anchor=Name("dummyMonsterTYPE"), by="monster",
    )
    assert {key: len(found) for key, found in read(by_hole, SCENES).items()} == {"mushG": 2, "frogG": 1, "slimeG": 1}


def test_collect_refuses_fewer_matches_than_it_needs() -> None:
    reader = Collect(
        "dummyMonsterTYPE = $monster", holes={"monster": Text()}, anchor=Name("dummyMonsterTYPE"), least=5,
    )
    with pytest.raises(FactNotFound, match="4 matches, fewer than 5"):
        read(reader, SCENES)


def test_a_collect_declared_with_a_hole_it_does_not_type_is_refused() -> None:
    with pytest.raises(ValueError, match="holes without a type"):
        Collect("x = $a", holes={}, anchor=Name("x"))


def test_per_branch_reads_each_arm_of_a_chain_with_its_own_reader() -> None:
    code = 'q._customBlock_H=function(e,t){if("Amp"==e)return 0==t?5*L:1==t||2==t?L/10:L+1;return 0};'
    reader = PerBranch(anchor=Literal("Amp"), holds=None, arm=Code())
    with pytest.raises(FactNotFound):
        read(reader, code)  # the anchor's literal sits in no chain
    found = read(PerBranch(anchor=Name("_customBlock_H"), holds=5.0, arm=Code()), code)
    assert found == {"reads": "t", "keys": {"0": "L * 5", "1": "L / 10", "2": "L / 10"}, "otherwise": "L + 1"}


def test_keyed_is_a_per_branch_of_values() -> None:
    found = read(Keyed(holds=10.0), "function f(){return 1==k?10:2==k||3==k?20:30}")
    assert found == {"reads": "k", "keys": {"1": 10, "2": 20, "3": 20}, "otherwise": 30}


def test_per_branch_over_a_dispatch_reads_each_keys_branch() -> None:
    code = 'q._customBlock_X=function(e,t){if("A"==e)return 2*t;if("B"==e)return 7;return 0};'
    raw = code.encode()
    body = function_body(parse(raw).root_node, raw, "X")
    reader = PerBranch(dispatch=True, arm=Code())
    assert table(reader(body, raw), "keys") == {"A": "t * 2", "B": "7"}


def test_join_puts_each_part_under_its_name_and_names_a_refusing_part() -> None:
    code = (
        'q._customBlock_X=function(e,t){if("A"==e)return 2*t;return 0};'
        'q.draw=function(){this._DT1=["one","two"][k]};'
    )
    joined = Join({
        "rules": InBlock("X", RulesRead("X", ("A",))),
        "labels": Pieces(("this._DT1 = $labels[$_]",), holes={"labels": Code()}, anchor=Name("_DT1")),
    })
    found = read(joined, code)
    assert found["rules"]["rules"]["A"]["expression"] == "2*t"
    assert found["labels"] == {"labels": '["one", "two"]'}
    missing = Join({"rules": InBlock("Y", RulesRead("Y", ("A",)))})
    with pytest.raises(FactNotFound, match="^rules: "):
        read(missing, code)


def test_run_runs_a_branch_for_every_input_a_count_gives() -> None:
    code = 'q._customBlock_N=function(e,t){if("Cost"==e)return 3*t+Math.pow(t,2);if("Places"==e)return 4;return 0};'
    raw = code.encode()
    body = function_body(parse(raw).root_node, raw, "N")
    reader = Run(BranchOf("Cost"), inputs=(Count(BranchOf("Places")),), calls={"pow": pow})
    assert reader(body, raw) == {"values": [0, 4, 10, 18]}
    with pytest.raises(FactNotFound, match="does not run"):
        Run(BranchOf("Cost"), inputs=((1,),), calls={})(body, raw)


def test_a_hole_type_is_kept_where_the_pieces_inside_an_arm_read() -> None:
    reader = PerBranch(
        holds=1.0, arm=Pieces(("$n * L",), holes={"n": Int(0, 99)}),
        record=lambda found: found.keys,
    )
    assert read(reader, "function f(L,t){return 0==t?1*L:1==t?7*L:3*L}") == {"0": {"n": 1}, "1": {"n": 7}}


def test_collect_keeps_a_match_only_where_its_tests_guard_it() -> None:
    code = (
        'function f(){if(2==this._GenINFO[2]&&3==this._TriggerNUM)a.engine.getGameAttribute("AnvilCraftStatus")[1][7]=0;'
        'a.engine.getGameAttribute("AnvilCraftStatus")[1][8]=0;'
        'for(e=0;9>e;)e++,4==this._TriggerNUM&&(a.engine.getGameAttribute("AnvilCraftStatus")[2][1]=0)}'
    )
    reader = Collect(
        "AnvilCraftStatus[$tab][$recipe] = 0", holes={"tab": Int(0, 9), "recipe": Int(0, 99)},
        anchor=Literal("AnvilCraftStatus"),
        tests=(("this._TriggerNUM == $row", {"row": Int(0, 99)}), ("$most > $_", {"most": Int(0, 99)})),
        least=0,
    )
    assert read(reader, code) == [{"tab": 2, "recipe": 1, "row": 4, "most": 9}]


def test_one_of_within_and_member_of_read_a_piece_of_code() -> None:
    from idleonwikibot.core.logic.canonical import canonical
    from idleonwikibot.facts.shapes.composite import MemberOf, OneOf, Within

    def code(said: str) -> Any:
        return canonical(parse(said.encode()).root_node).children[0]

    kinds = OneOf((("bubble", "$b", {"b": MemberOf("DNSM.h.AlchBubbles.h")}), ("times", "$n * L", {"n": Int(0, 99)})))
    assert kinds.read(code("x = DNSM.h.AlchBubbles.h.W8").children[1]) == {"b": "W8", "kind": "bubble"}
    assert kinds.read(code("x = 7 * L").children[1]) == {"n": 7, "kind": "times"}
    inside = Within('TomeBonus($n, 0)', {"n": Int(0, 99)})
    assert inside.read(code("f(a, g(TomeBonus(6, 0)), TomeBonus(7, 0))")) == {"n": 6}


def test_after_reads_the_code_its_function_goes_on_to_run() -> None:
    from idleonwikibot.facts.shapes.composite import Entry, Within
    from idleonwikibot.facts.shapes.inside import After

    created = After(Entry(Within("CreateMonster($monster, $$$)", {"monster": Text()}), "monster"))
    reader = Collect("min($cap, $_)", holes={"cap": Int()}, anchor=Name("min"), whole=("monster", created))
    code = ('q.f=function(){k._customBlock_CreateMonster("early",1);this._N=Math.min(6,u.x);'
            'c.runLater(9,function(){k._customBlock_CreateMonster("later",1)});k._customBlock_CreateMonster("last",1)};')
    # The first created after the count, inside a callback the function hands on; none before it.
    assert read(reader, code) == [{"cap": 6, "monster": "later"}]


def test_holding_reads_the_numbers_a_test_holds_at() -> None:
    from idleonwikibot.facts.shapes.gathered import Holding

    reader = Collect("q ? $test : $_", holes={"test": Holding(50)})
    assert read(reader, "x=q?4>d||18<=d&&20>d||39==d:0") == [{"test": [0, 1, 2, 3, 18, 19, 39]}]
    with pytest.raises(FactNotFound, match="cannot be evaluated"):
        read(reader, "x=q?f(d)>1:0")


def test_after_in_a_block_reads_only_the_rest_of_that_block() -> None:
    from idleonwikibot.facts.shapes.inside import After, Every

    later = After(Every("o.x = $n", {"n": Int()}, least=0, flat=True), block=True)
    reader = Collect("o.y = $_", holes={}, anchor=Name("y"), whole=("set", later))
    code = "q.f=function(){if(a){o.x=1;o.y=0;o.x=2}o.x=3};"
    assert read(reader, code) == [{"set": [2]}]


def test_a_chain_is_read_arm_by_arm_from_code_in_one_of_its_arms() -> None:
    from idleonwikibot.facts.shapes.atoms import Enclosing
    from idleonwikibot.facts.shapes.holes import Raw
    from idleonwikibot.facts.shapes.inside import Every, Readings
    from idleonwikibot.facts.shapes.tiers import ChainOf, Tiers
    from idleonwikibot.facts.shapes.written import WrittenNumber

    pays = Readings({"paid": Every("o.p = $n", {"n": WrittenNumber()}, least=0, flat=True)})
    chain = Readings({"chain": ChainOf(Tiers(Raw(), pays)), "around": Enclosing((("$k == q", {"k": Int()}),))})
    reader = Collect("o.p = 2", holes={}, anchor=Name("p"), whole=("found", chain))
    code = "f.g=function(){3==q&&c.runLater(9,function(){a>1?o.p=1e3:a>0?o.p=2:o.p=7})};"
    [found] = read(reader, code)
    assert found["found"]["chain"]["tiers"] == [
        {"test": "a>1", "paid": [1000.0]}, {"test": "a>0", "paid": [2]}, {"test": None, "paid": [7]}]
    # The test around the call that hands the callback on guards the chain.
    assert found["found"]["around"] == {"k": [3]}
