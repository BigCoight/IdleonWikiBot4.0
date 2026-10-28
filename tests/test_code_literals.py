"""The readers that take a table from literals in the game's code.

Each is checked on a small snippet written the way the minified bundle writes
it, so the shape a reader accepts, and the shape it refuses, is pinned here
rather than by the 25 MB bundle.
"""

from __future__ import annotations

import pytest

from idleonwikibot.core.extract.code_literals import (
    behaviour_prototypes,
    place_of,
    pushed_lists,
    strings_equal_to,
    threshold_chain,
)
from idleonwikibot.core.extract.facts import (
    FactNotFound,
    read_facts,
    remembering,
)
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.npcs.dialogue import DIALOGUE_LINES
from idleonwikibot.facts.shapes.values import entries, rows, table
from idleonwikibot.facts.world_1.anvil.anvil_points import ANVIL_POINT_COSTS
from idleonwikibot.facts.world_3.construction.cog_areas import COG_BOOST_AREAS
from idleonwikibot.facts.world_6.sneaking.coral_unlocks import CORAL_UNLOCKS


def behaviour(name: str, variable: str, methods: str) -> str:
    """A behaviour class declared the way the bundle declares one."""
    return (
        f'z["scripts.{name}"]={variable},{variable}.__name__="scripts.{name}",'
        f"{variable}.prototype=E(ta.prototype,{{{methods}}});"
    )


def test_a_threshold_chain_is_the_value_below_each_threshold() -> None:
    source = b'x=5>c.asNumber(A[2])?"G1":15>c.asNumber(A[2])?"G2":"G3";'
    tree = parse(source)
    chain = tree.root_node.named_children[0].named_children[0].child_by_field_name("right")
    assert chain is not None
    assert threshold_chain(chain, source)["steps"] == [
        {"below": 5.0, "value": "G1"},
        {"below": 15.0, "value": "G2"},
        {"below": None, "value": "G3"},
    ]


def test_a_step_of_two_comparisons_is_below_the_larger() -> None:
    # `12>t||16>t` holds for every t below 16; reading it as below 12 would
    # give slots 12 to 15 the chain's last value.
    source = b"x=4>t?100:8>t?400:12>t||16>t?1e5:400;"
    tree = parse(source)
    chain = tree.root_node.named_children[0].named_children[0].child_by_field_name("right")
    assert chain is not None
    assert [step["below"] for step in threshold_chain(chain, source)["steps"]] == [4.0, 8.0, 16.0, None]


def test_a_chain_comparing_two_things_is_refused() -> None:
    # A step reading another value is another rule; reading it into the same
    # table would give points bought the thresholds of something else.
    source = b'x=5>A[2]?"G1":15>B[2]?"G2":"G3";'
    tree = parse(source)
    chain = tree.root_node.named_children[0].named_children[0].child_by_field_name("right")
    assert chain is not None
    with pytest.raises(FactNotFound, match="compares"):
        threshold_chain(chain, source)


def test_the_anvil_chain_is_read_from_its_dispatch_branch() -> None:
    source = (
        b'q._customBlock_RunCodeOfType=function(e,t){if("Other"==e)return 1;'
        b'if("Costs2TypeAnvilPA"==e)return 5>P?"Grasslands1":"Jungle1"};'
    )
    # The declaration points the reader at the branch: `at=Branch(...)`.
    records, refused = read_facts(parse(source), source, (ANVIL_POINT_COSTS,))
    assert refused == {}
    assert [step["value"] for step in rows(table(records, "anvil_point_costs"), "steps")] == [
        "Grasslands1",
        "Jungle1",
    ]


def test_a_name_is_paired_with_the_next_prototype_of_its_variable() -> None:
    # The minifier reuses `ma` for many classes. Pairing by variable alone gives
    # a class another class's methods.
    source = (
        behaviour("ActorEvents_1", "ma", "a:function(){}")
        + behaviour("ActorEvents_2", "ma", "b:function(){}")
    ).encode()
    tree = parse(source)
    prototypes = behaviour_prototypes(tree.root_node, source)
    assert b"a:function" in source[
        prototypes["scripts.ActorEvents_1"].start_byte : prototypes["scripts.ActorEvents_1"].end_byte
    ]
    assert b"b:function" in source[
        prototypes["scripts.ActorEvents_2"].start_byte : prototypes["scripts.ActorEvents_2"].end_byte
    ]


def test_a_scratch_list_is_read_only_in_its_own_behaviour() -> None:
    # `_GenINFO[95]` is a monster type in one actor and a template in another.
    source = (
        behaviour("ActorEvents_1", "ma", 'i:function(){this._GenINFO[95].push("flake")}')
        + behaviour(
            "ActorEvents_2",
            "na",
            'i:function(){this._GenINFO[95].push("a"),this._GenINFO[95].push("b")}',
        )
    ).encode()
    tree = parse(source)
    prototype = behaviour_prototypes(tree.root_node, source)["scripts.ActorEvents_2"]
    assert pushed_lists(prototype, source, (95,)) == {95: ["a", "b"]}


def test_a_computed_push_is_refused() -> None:
    # A list read short of its computed entries reads as the game's list.
    source = behaviour(
        "ActorEvents_2", "na", 'i:function(){this._GenINFO[95].push("a"),this._GenINFO[95].push(x)}'
    ).encode()
    tree = parse(source)
    prototype = behaviour_prototypes(tree.root_node, source)["scripts.ActorEvents_2"]
    with pytest.raises(FactNotFound, match="not a literal"):
        pushed_lists(prototype, source, (95,))


def test_a_cog_area_word_is_read_through_a_folded_condition() -> None:
    # The minifier folds the statements before an `if` into its condition, so
    # the first word's test is the last element of a comma sequence.
    source = behaviour(
        "ActorEvents_481",
        "ma",
        'd:function(){if(e.setFont(1),this._dummynumber3=-1,"adjacent"==this._GenINFO[15])'
        'this._dummynumber3=0;else if("diagonal"==this._GenINFO[15])this._dummynumber3=1;'
        'else if("row"==this._GenINFO[15])f()}',
    ).encode()
    tree = parse(source)
    assert table(COG_BOOST_AREAS.read(tree.root_node, source))["areas"] == [
        {"word": "adjacent", "entry": 0},
        {"word": "diagonal", "entry": 1},
        {"word": "row", "entry": None},
    ]


def test_the_coral_gate_is_read_from_the_screens_test() -> None:
    source = behaviour(
        "ActorEvents_623",
        "ma",
        'd:function(){16<r?c.asNumber(a.engine.getGameAttribute("Spelunk")[13][3])'
        ">Math.round(r-17)&&f():g()}",
    ).encode()
    tree = parse(source)
    assert CORAL_UNLOCKS.read(tree.root_node, source) == {"coral": 3, "first_row": 17}


def test_last_words_are_spoken_by_the_call_that_reads_them() -> None:
    # Attributing a list by the nearest dialogue call names the wrong speaker
    # wherever two bosses share a scene script.
    source = behaviour(
        "SceneEvents_136",
        "ma",
        'init:function(){this._DeadDialogue.push("You_win..."),this._DeadDialogue.push("Next_time")},'
        'hit:function(){k._customBlock_DialogueETC("Emperor","Gotcha!",1,2),'
        'k._customBlock_DialogueETC("Emperor","Ha_"+n,1,2)},'
        'ded:function(){k._customBlock_DialogueETC("Emperor",""+h.string('
        "this._DeadDialogue[c.randomInt(0,1)]),1,2)}",
    ).encode()
    tree = parse(source)
    found = table(DIALOGUE_LINES.read(tree.root_node, source))
    assert {"speaker": "Emperor", "group": "SceneEvents_136.hit", "text": "Gotcha!"} in entries(found, "lines")
    assert {
        "speaker": "Emperor",
        "group": "SceneEvents_136._DeadDialogue",
        "text": "Next_time",
    } in entries(found, "lines")
    # The line with a number in it has no text to publish, and is counted.
    assert found["computed"] == [{"speaker": "Emperor", "group": "SceneEvents_136.hit"}]


def test_last_words_nobody_speaks_are_refused() -> None:
    source = behaviour(
        "SceneEvents_1",
        "ma",
        'init:function(){this._DeadDialogue.push("x")},'
        'hit:function(){k._customBlock_DialogueETC("Emperor","Gotcha!",1,2)}',
    ).encode()
    tree = parse(source)
    with pytest.raises(FactNotFound, match="speaks"):
        DIALOGUE_LINES.read(tree.root_node, source)


def test_a_list_a_captured_this_reads_is_spoken_by_that_call() -> None:
    # King Doot's lines are said through `s`, a captured `this`; a list read
    # only through `this` would leave all nineteen unpublished.
    source = behaviour(
        "SceneEvents_51",
        "ma",
        'init:function(){this._KingDootSays=[],this._KingDootSays.push("Huh??"),'
        'this._KingDootSays.push("Ugh...")},'
        'wake:function(){var s=this;k._customBlock_DialogueETC("King_Doot",""+h.string('
        "s._KingDootSays[c.randomInt(0,0)]),4,2)}",
    ).encode()
    tree = parse(source)
    found = table(DIALOGUE_LINES.read(tree.root_node, source))
    assert [one["text"] for one in rows(found, "lines")] == ["Huh??", "Ugh..."]
    assert {one["group"] for one in rows(found, "lines")} == {"SceneEvents_51._KingDootSays"}


def test_a_line_joined_round_a_term_is_kept_as_its_parts() -> None:
    source = behaviour(
        "ActorEvents_358",
        "ma",
        'press:function(){k._customBlock_DialogueETC("Mobile_Phone","Yo_"+h.string('
        'a.engine.getGameAttribute("UserInfo")[0])+",_hi!",1,2)}',
    ).encode()
    tree = parse(source)
    found = table(DIALOGUE_LINES.read(tree.root_node, source))
    assert found["spliced"] == [{
        "speaker": "Mobile_Phone", "group": "ActorEvents_358.press",
        "parts": ["Yo_", {"term": "UserInfo[0]"}, ",_hi!"],
    }]
    # Still counted as computed: its text is not a literal.
    assert found["computed"] == [{"speaker": "Mobile_Phone", "group": "ActorEvents_358.press"}]


def test_two_behaviours_in_one_sequence_are_each_named_from_the_cache() -> None:
    # `w` is named twice in one statement chain, as the minifier reuses its short
    # names: a block belongs to the name set before it, and a cache that kept the
    # last name would put the first block under the second behaviour.
    source = (
        b'w.__name__="scripts.ActorEvents_1",w._customBlock_First=function(){return"one"},'
        b'w.__name__="scripts.ActorEvents_2",w._customBlock_Second=function(){return"two"},'
        b'v.__name__="scripts.ActorEvents_3",v._customBlock_Third=function(){return"three"};'
    )
    tree = parse(source)

    def places() -> list[str]:
        return [
            place_of({}, strings_equal_to(tree.root_node, word)[0], source)
            for word in ("one", "two", "three")
        ]

    expected = [
        "ActorEvents_1._customBlock_First",
        "ActorEvents_2._customBlock_Second",
        "ActorEvents_3._customBlock_Third",
    ]
    assert places() == expected
    with remembering():
        assert places() == expected
        assert places() == expected
