"""Pieces read as rows and keyed rows, a screen found by what its code names,
and a scratch-list index read as the push it names."""

from __future__ import annotations

from typing import Any

import pytest
from pydantic import RootModel

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, read_facts
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.shapes.anchors import Literal, Name, Screen
from idleonwikibot.facts.shapes.holes import HoleRefused, Int, Text
from idleonwikibot.facts.shapes.pattern import pattern
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.facts.shapes.scratch import Pushed
from idleonwikibot.repos._core.places import Place

#: Two behaviours declared as the bundle declares them; the shop's builds its
#: list in one method and reads it in another.
BUNDLE = (
    'z["scripts.ActorEvents_1"]=ma,ma.__name__="scripts.ActorEvents_1",ma.prototype=E(ta.prototype,{'
    'init:function(){this._GenINFO=[],this._GenINFO.push("a,b,c"),'
    "this._GenINFO.push(Math.max(1,Math.min(10,Math.floor(3*u.x)))),this._GenINFO.push(7)},"
    'draw:function(){q=this._GenINFO[0].split(",")[0]+("_Lv."+1);'
    'GiveItem("Food"+this._GenINFO[1],5);GiveItem("Food"+this._GenINFO[1],5);GiveItem("Cap"+this._GenINFO[2],1);'
    "KillsLeft[0]&&(Level=2);KillsLeft[50]&&(Level=3)}});"
    'z["scripts.ActorEvents_2"]=na,na.__name__="scripts.ActorEvents_2",na.prototype=E(ta.prototype,{'
    'init:function(){this._GenINFO=[],GiveItem("Food"+this._GenINFO[0],5)}});'
)


class Anything(RootModel[dict[str, Any]]):
    """Any record."""


def read(shape: Pieces, source: str = BUNDLE) -> tuple[Any, dict[str, str]]:
    raw = source.encode()
    fact = Fact(name="probe", about="a probe", at=WHOLE_FILE, read=shape, gives=Anything, place=Place("Rules"))
    records, refused = read_facts(parse(raw), raw, (fact,))
    return dict(records).get("probe", {}), refused


SHOP = Screen((Name("KillsLeft"), Literal("Cap")))


def test_a_screen_is_the_behaviour_naming_its_anchors_read_whole() -> None:
    record, refused = read(Pieces(
        anchor=SHOP,
        pieces=(Each("KillsLeft[$map] && (Level = $level)", into="ladder"),),
        holes={"map": Int(), "level": Int()},
    ))
    assert refused == {}
    assert record == {"ladder": [{"map": 0, "level": 2}, {"map": 50, "level": 3}]}


def test_keyed_rows_map_each_key_once_and_read_a_push_as_its_code() -> None:
    record, refused = read(Pieces(
        anchor=SHOP,
        pieces=(Each("GiveItem($prefix + this._GenINFO[$at], $_)", into="picks", keyed="prefix"),),
        holes={"prefix": Text(), "at": Pushed(code=True)},
    ))
    assert refused == {}
    assert record == {"picks": {"Food": "Math.max(1,Math.min(10,Math.floor(3*u.x)))", "Cap": "7"}}


def test_a_push_not_of_its_shape_refuses() -> None:
    _record, refused = read(Pieces(
        anchor=SHOP,
        pieces=(Each("GiveItem($prefix + this._GenINFO[$at], $_)", into="picks", keyed="prefix"),),
        holes={"prefix": Text(), "at": Pushed(code=True, shaped="max(1, min($_, floor($$$)))")},
    ))
    assert "_GenINFO[2] is pushed `7`" in refused["probe"]


def test_a_key_read_two_ways_refuses() -> None:
    source = BUNDLE.replace('GiveItem("Food"+this._GenINFO[1],5);GiveItem("Food"+this._GenINFO[1],5)', 'GiveItem("Food"+this._GenINFO[1],5);GiveItem("Food"+this._GenINFO[2],5)')
    _record, refused = read(Pieces(
        anchor=SHOP,
        pieces=(Each("GiveItem($prefix + this._GenINFO[$at], $_)", into="picks", keyed="prefix"),),
        holes={"prefix": Text(), "at": Int()},
    ), source)
    assert "prefix 'Food' reads 1 in one match and 2 in another" in refused["probe"]


def test_a_pushed_text_splits_and_keeps_its_index_first() -> None:
    record, refused = read(Pieces(
        anchor=Literal("_Lv."),
        pieces=('this._GenINFO[$names].split(",")[$_] + ("_Lv." + $$$)',),
        holes={"names": Pushed(split=",", index="index")},
    ))
    assert refused == {}
    assert record == {"index": 0, "names": ["a", "b", "c"]}
    assert list(record) == ["index", "names"]


def test_a_whole_number_takes_bounds_only_where_given() -> None:
    seven = pattern("7")
    assert Int().read(seven) == 7
    assert Int().describe() == "a whole number"
    with pytest.raises(HoleRefused, match="from 0 to 5"):
        Int(0, 5).read(seven)


def test_keyed_without_rows_is_refused_at_declaration() -> None:
    with pytest.raises(ValueError, match="keyed names prefix"):
        Pieces(pieces=(Each("GiveItem($prefix, $at)", keyed="prefix"),), holes={"prefix": Text(), "at": Int()})


def test_a_screen_no_behaviour_names_refuses_saying_so() -> None:
    _record, refused = read(Pieces(anchor=Screen((Name("Nowhere"),)), pieces=("GiveItem($a, $_)",), holes={"a": Text()}))
    assert refused["probe"].endswith("is in no behaviour of this build")


def test_a_check_hole_must_read_and_is_left_out_of_the_record() -> None:
    shape = Pieces(
        anchor=SHOP,
        pieces=(Each("KillsLeft[$map] && (Level = $level)", into="ladder"), 'GiveItem("Cap" + this._GenINFO[$at], $_)'),
        holes={"map": Int(), "level": Int(), "at": Int(2, 2)},
        checks=("at",),
    )
    record, refused = read(shape)
    assert refused == {}
    assert list(record) == ["ladder"]
    _record, refused = read(shape, BUNDLE.replace('"Cap"+this._GenINFO[2]', '"Cap"+this._GenINFO[1]'))
    assert "hole at holds" in refused["probe"]


def test_layout_gathers_holes_into_a_mapping_or_a_list() -> None:
    record, refused = read(Pieces(
        anchor=SHOP,
        pieces=('GiveItem("Food" + this._GenINFO[$first], $food)', 'GiveItem("Cap" + this._GenINFO[$second], $cap)'),
        holes={"first": Int(), "second": Int(), "food": Int(), "cap": Int()},
        layout={"at": ["first", "second"], "amounts": ("food", "cap")},
    ), BUNDLE.replace('GiveItem("Food"+this._GenINFO[1],5);GiveItem("Food"+this._GenINFO[1],5);', 'GiveItem("Food"+this._GenINFO[1],5);'))
    assert refused == {}
    assert record == {"at": [1, 2], "amounts": {"food": 5, "cap": 1}}


def test_agreeing_holes_keep_the_first_and_refuse_when_they_differ() -> None:
    shape = Pieces(
        anchor=SHOP,
        pieces=('GiveItem("Cap" + this._GenINFO[$at], $amount)', "KillsLeft[0] && (Level = $level)"),
        holes={"at": Int(), "amount": Int(), "level": Int()},
        agree=(("at", "level"),),
    )
    record, refused = read(shape)
    assert refused == {}
    assert record == {"at": 2, "amount": 1}
    _record, refused = read(shape, BUNDLE.replace("KillsLeft[0]&&(Level=2)", "KillsLeft[0]&&(Level=3)"))
    assert "holes at and level read 2 and 3, wanted one value" in refused["probe"]


def test_distinct_reads_a_one_hole_piece_once_each_in_order() -> None:
    record, refused = read(Pieces(anchor=SHOP, pieces=(Each("GiveItem($_ + this._GenINFO[$at], $_)", distinct=True),), holes={"at": Int()}))
    assert refused == {}
    assert record == {"at": [1, 2]}


def test_text_options_space_trim_and_split_by_another_hole() -> None:
    assert Text(spaced=True).read(pattern('"a_b_c" + 1').children[0]) == "a b c"
    assert Text(suffix=".png").read(pattern('"Pic.png" + 1').children[0]) == "Pic"
    with pytest.raises(HoleRefused, match="does not end with"):
        Text(suffix=".png").read(pattern('"Pic" + 1').children[0])
    record, refused = read(Pieces(
        anchor=SHOP,
        pieces=("$names.split($by)[$_]",),
        holes={"names": Text(split_by="by"), "by": Text()},
    ), BUNDLE.replace('this._GenINFO[0].split(",")[0]', '"a|b".split("|")[0]'))
    assert refused == {}
    assert record == {"names": ["a", "b"]}


def test_a_flat_join_merges_its_parts_and_refuses_a_key_given_twice() -> None:
    from idleonwikibot.facts.shapes.join import Join

    first = Pieces(anchor=SHOP, pieces=('GiveItem("Cap" + this._GenINFO[$at], $_)',), holes={"at": Int()})
    second = Pieces(anchor=SHOP, pieces=("KillsLeft[50] && (Level = $level)",), holes={"level": Int()})
    record, refused = read(Join({"first": first, "second": second}, flat=True))  # type: ignore[arg-type]
    assert refused == {}
    assert record == {"at": 2, "level": 3}
    _record, refused = read(Join({"first": first, "again": first}, flat=True))  # type: ignore[arg-type]
    assert "again gives ['at'], which an earlier part gives" in refused["probe"]


def test_a_screen_by_its_own_name_and_the_slot_its_item_is_tested_against() -> None:
    from idleonwikibot.facts.shapes.anchors import one_screen
    from idleonwikibot.facts.shapes.rolls import used_slot

    raw = BUNDLE.replace('GiveItem("Cap"', 'if("Quest38"==""+a.engine.getGameAttribute("InventoryOrder")[s])GiveItem("Cap"').encode()
    root = parse(raw).root_node
    shop = one_screen(root, raw, Screen(named="scripts.ActorEvents_1"))
    assert used_slot(shop, raw, "Quest38") == '""+a.engine.getGameAttribute("InventoryOrder")[s]'
    with pytest.raises(FactNotFound, match="Quest39 is tested against 0 slots"):
        used_slot(shop, raw, "Quest39")
    with pytest.raises(FactNotFound, match="matched 2 behaviours, wanted 1"):
        one_screen(root, raw, Screen())


def test_a_pushed_list_past_its_first_place_as_whole_numbers() -> None:
    source = BUNDLE.replace('this._GenINFO.push("a,b,c")', "this._DL1=[],this._DL1.push(0),this._DL1.push(4e1),this._DL1.push(7),this._GenINFO.push(this._DL1)")
    record, refused = read(Pieces(
        anchor=Literal("_Lv."),
        pieces=('this._GenINFO[$costs].split(",")[$_] + ("_Lv." + $$$)',),
        holes={"costs": Pushed(skip=1, whole=True)},
    ), source)
    assert refused == {}
    assert record == {"costs": [40, 7]}


def test_a_rule_set_reads_each_rule_where_it_is_written_and_names_the_one_missing() -> None:
    from idleonwikibot.facts.shapes.rules import ExpressionRule, RuleSet

    rules = RuleSet({"pick": ExpressionRule("the pick", (("Math", ".", "max", "(", "1"),), within=Screen(named="scripts.ActorEvents_1"))})
    record, refused = read(rules)  # type: ignore[arg-type]
    assert refused == {}
    assert record == {"block": "", "rules": {"pick": {"inputs": [], "statements": [], "expression": "Math.max(1,Math.min(10,Math.floor(3*u.x)))"}}}
    _record, refused = read(RuleSet({"none": ExpressionRule("nothing", (("Nowhere",),))}))  # type: ignore[arg-type]
    assert refused["probe"].startswith("none: nothing: 0 expressions match")


def test_a_run_of_pushes_is_read_from_its_first_and_another_run_is_not_a_match() -> None:
    from idleonwikibot.facts.shapes.scratch import Pushes

    source = BUNDLE.replace(
        "this._GenINFO.push(7)}",
        'this._GenINFO.push(7),this._DL.push("Null"),this._DL.push("Big"),this._DL.push("Huge"),'
        'this._DL2.push("Null"),this._DL2.push(4)}',
    )
    record, refused = read(Pieces(
        anchor=Literal("Null"),
        pieces=("this._DL.push($sizes)",),
        holes={"sizes": Pushes("Null", skip=1, words=True)},
    ), source)
    assert refused == {}
    assert record == {"sizes": ["Big", "Huge"]}


def test_a_keyed_chain_reads_as_rows_or_as_its_keys() -> None:
    from idleonwikibot.facts.shapes.branches import PerBranch

    source = BUNDLE.replace("this._GenINFO.push(7)}", 'this._GenINFO.push(7),q=0==Klass?"Zero":3==Klass?"Three":"Other"}')
    record, refused = read(PerBranch(holds="Three", reads="Klass", rows=("lines", "klass")), source)  # type: ignore[arg-type]
    assert refused == {}
    assert record == {"lines": [{"klass": 0, "value": "Zero"}, {"klass": 3, "value": "Three"}, {"klass": None, "value": "Other"}]}
    record, _refused = read(PerBranch(holds="Three", keys=True), source)  # type: ignore[arg-type]
    assert record == {"0": "Zero", "3": "Three"}


def test_exactly_one_gives_the_item_and_words_the_refusal_with_what_it_matched() -> None:
    from idleonwikibot.core.extract.facts import exactly_one

    assert exactly_one({7}, "the cap") == 7
    with pytest.raises(FactNotFound, match=r"^the cap matched 2 times, wanted 1: 3, 7$"):
        exactly_one([7, 3], "the cap")
    with pytest.raises(FactNotFound, match=r"^the cap matched 0 times, wanted 1$"):
        exactly_one([], "the cap")


def test_lists_told_apart_by_content_must_be_as_long_and_an_ordinal_counts_from_one() -> None:
    from idleonwikibot.facts.shapes.composite import Strings
    from idleonwikibot.facts.shapes.holes import Ordinal

    def lists(texts: str) -> tuple[Any, dict[str, str]]:
        return read(
            Pieces(
                pieces=("$titles[Pick[$at]]", "$texts[Pick[$at]]"),
                holes={"titles": Strings(lacking="{"), "texts": Strings(holding="{"), "at": Ordinal()},
                as_long=(("titles", "texts"),),
            ),
            f'f(){{q=["A","B"][Pick[0]];r=[{texts}][Pick[0]]}}',
        )

    assert lists('"a{","b{"')[0] == {"titles": ["A", "B"], "texts": ["a{", "b{"], "at": 1}
    record, refused = lists('"a{"')
    assert record == {}
    assert "wanted as many" in refused["probe"]


def test_columns_of_one_length_read_as_a_table_of_rows() -> None:
    from idleonwikibot.facts.shapes.composite import Strings
    from idleonwikibot.facts.shapes.record import Columns

    def table(second: str) -> tuple[Any, dict[str, str]]:
        return read(
            Pieces(
                pieces=("$names[Pick[0]]", "$words[Pick[1]]"),
                holes={"names": Strings(), "words": Strings()},
                layout={"rows": Columns({"name": "names", "word": "words"})},
            ),
            f'f(){{q=["A","B"][Pick[0]];r=[{second}][Pick[1]]}}',
        )

    assert table('"a","b"')[0] == {"rows": [{"name": "A", "word": "a"}, {"name": "B", "word": "b"}]}
    assert "differ in length" in table('"a"')[1]["probe"]


def test_a_named_run_holds_a_whole_branch_and_repeated_keys_keep_their_first() -> None:
    from idleonwikibot.facts.shapes.gathered import Keys

    record, refused = read(
        Pieces(
            pieces=(Each("if (Has(List, $sign)) { $$$keys }", into="signs", keyed="sign", repeated="again"),),
            holes={"sign": Text(), "keys": Keys("Sums.h")},
        ),
        'f(){if(Has(List,"1")){Sums.h.A=1+Sums.h.A;Sums.h["2b"]=3}if(Has(List,"2")){Sums.h.C=1}'
        'if(Has(List,"1")){Sums.h.D=1}if(Has(List,"3")){Other=1}}',
    )
    assert refused == {}
    assert record == {"signs": {"1": ["A", "2b"], "2": ["C"]}, "again": ["1"]}


def test_a_chain_of_limits_a_rule_with_its_locals_and_a_closed_list() -> None:
    from idleonwikibot.facts.shapes.gathered import Thresholds
    from idleonwikibot.facts.shapes.holes import Raw, Words

    record, refused = read(
        Pieces(
            pieces=("Pick = $bands", "Sums[$slot] = $$$", "Names = $names"),
            holes={"bands": Thresholds("Roll.h.A"), "slot": Raw(inputs=True), "names": Words(",", closed=True)},
        ),
        'f(){Pick=.1>Roll.h.A?1:.5>Roll.h.A?2:3;Sums[Math.floor(s/5)]=1;Names="a,b,"}',
    )
    assert refused == {}
    assert record == {
        "bands": [0.1, 0.5],
        "slot": {"inputs": ["s"], "expression": "Math.floor(s/5)"},
        "names": ["a", "b"],
    }
    _record, refused = read(
        Pieces(pieces=("Pick = $bands",), holes={"bands": Thresholds("Roll.h.A")}),
        "f(){Pick=.5>Roll.h.A?1:.1>Roll.h.A?2:3}",
    )
    assert "rising" in refused["probe"]


def test_a_loop_that_breaks_is_written_from_its_counter_and_an_absent_value_reads_none() -> None:
    from idleonwikibot.facts.shapes.composite import Within
    from idleonwikibot.facts.shapes.written import Loop

    record, refused = read(
        Pieces(
            pieces=("for ($$$; $_; ) { $$$loop }", Each("if ($word == Pick) { $$$set } else { $$$ }", into="rows", spread=("set",))),
            holes={"loop": Loop(), "word": Text(), "set": Within("Entry = $entry", {"entry": Int()}, absent=True)},
        ),
        'f(){for(q=1,e=0;5>e;){var s=e++;if(3<s)break}if("a"==Pick){Entry=2}else if("b"==Pick){Other=1}else{}}',
    )
    assert refused == {}
    assert record == {
        "loop": "for(e=0;5>e;){var s=e++;if(3<s)break}",
        "rows": [{"word": "a", "entry": 2}, {"word": "b", "entry": None}],
    }


def test_arms_read_each_tested_row_with_what_it_sets() -> None:
    from idleonwikibot.facts.shapes.composite import Arms

    record, refused = read(
        Pieces(
            pieces=('Text = "none", $$$hints, Text != "none"',),
            holes={"hints": Arms("Tapped", "Text", skip="filler")},
        ),
        'f(){Text="none",1==Tapped&&(Text="a"),(2==Tapped||3==Tapped)?Text="b":4==Tapped?(x?Text="c":Text="d"):'
        '9==Tapped&&(Text="filler"),Text!="none"}',
    )
    assert refused == {}
    assert record == {"hints": {"1": ["a"], "2": ["b"], "3": ["b"], "4": ["c", "d"]}}
