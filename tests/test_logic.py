"""Tests for turning the game's compiled logic into readable formulas.

The rewriter must be faithful: it strips engine plumbing, never invents a value,
and prints anything it does not recognise unchanged rather than dropping it.
"""

from __future__ import annotations

import json
import re
from collections.abc import Iterator
from pathlib import Path
from typing import Any

import pytest

from idleonwikibot.core.extract.locate import find_definitions, parse
from idleonwikibot.core.logic.annotate import Annotator
from idleonwikibot.core.logic.dispatch import (
    Branch,
    Dispatch,
    branches_of,
    dispatch_by_function,
    find_branch,
    logic_functions,
    returns_a_value,
    scan,
)
from idleonwikibot.core.logic.report import Decipherer, _wrap
from idleonwikibot.core.logic.rewrite import Rewriter
from idleonwikibot.core.logic.rewrite_base import plain_number
from idleonwikibot.repos._core import overrides
from idleonwikibot.repos._core.version import Version

BUNDLE = b"""
r._customBlock_Demo = function (e) {
    if ("Simple" == e) return 1 + k._customBlock_StampBonusOfTypeX("QuestExp") / 100;
    if ("Plumbing" == e)
        return c.asNumber(a.engine.getGameAttribute("DNSM").h.BoxRewards.h.Spawn);
    if ("Cast" == e) return (0 | a.engine.getGameAttribute("Lv0")[1]) + 1;
    if ("Choice" == e) return -1 == p._customBlock_Dungon() ? 5 : 9;
    if ("Ids" == e) return k._customBlock_GetTalentNumber(1, 2) + p._customBlock_Shrine(1);
    if ("Maths" == e) return Math.max(1, Math.floor(3.5));
    if ("Odd" == e) { for (var i = 0; i < 3; ) i++; return i; }
};
"""


def demo(key: str) -> str:
    tree = parse(BUNDLE)
    branch = find_branch(tree, BUNDLE, "Demo", key)
    assert branch is not None, key
    return Rewriter(BUNDLE).rewrite(branch.body).text


def rewrite_expr(js: bytes) -> str:
    """Rewrite one returned expression, e.g. ``9 > i`` -> ``return i < 9``."""
    source = b'r._customBlock_D = function (e) { if ("T" == e) return ' + js + b"; };"
    branch = find_branch(parse(source), source, "D", "T")
    assert branch is not None
    return Rewriter(source).rewrite(branch.body).text.strip()


def rewrite_body(js: bytes) -> str:
    """Rewrite one branch body (statements), stripped of surrounding blank lines."""
    source = b'r._customBlock_D = function (e) { if ("T" == e) {' + js + b"} };"
    branch = find_branch(parse(source), source, "D", "T")
    assert branch is not None
    return Rewriter(source).rewrite(branch.body).text.strip()


class TestNotation:
    """Comparisons read the way a person says them: `and`/`or`, `in`."""

    def test_a_literal_on_the_left_of_a_comparison_moves_right(self) -> None:
        assert rewrite_expr(b"9 > i") == "return i < 9"

    def test_the_inclusive_operators_flip_to_their_mirror(self) -> None:
        # `a <= b` and `b >= a` are the same claim, and the one easy to get wrong
        # under a hurried edit -- so both directions are pinned.
        assert rewrite_expr(b"9 >= i") == "return i <= 9"
        assert rewrite_expr(b"9 <= i") == "return i >= 9"

    def test_equality_is_de_yoda_d(self) -> None:
        assert rewrite_expr(b"0 == t") == "return t == 0"

    def test_a_comparison_already_natural_is_left_alone(self) -> None:
        assert rewrite_expr(b"i < 9") == "return i < 9"

    def test_two_literals_are_not_flipped(self) -> None:
        assert rewrite_expr(b"5 < 9") == "return 5 < 9"

    def test_a_literal_inside_arithmetic_is_not_treated_as_the_operand(self) -> None:
        # The whole left operand is `Foo % 2`, not the `2`; it must not flip.
        assert rewrite_expr(b"Foo % 2 == 1") == "return Foo % 2 == 1"

    def test_logical_operators_become_words(self) -> None:
        assert rewrite_expr(b"Foo > 1 && Bar < 2") == "return Foo > 1 and Bar < 2"
        assert rewrite_expr(b"Foo || Bar") == "return Foo or Bar"

    def test_an_index_search_becomes_membership(self) -> None:
        assert rewrite_expr(b'-1 != Str.indexOf("T")') == 'return "T" in Str'
        assert rewrite_expr(b'-1 == Str.indexOf("T")') == 'return "T" not in Str'


class TestStatementStructure:
    """A compiler expression used for control flow is turned back into it."""

    def test_a_short_circuit_statement_becomes_an_if(self) -> None:
        assert rewrite_body(b"50 < save.X && (save.Y = 1);") == (
            "if save.X > 50:\n    save.Y = 1"
        )

    def test_a_ternary_statement_becomes_if_else(self) -> None:
        assert rewrite_body(b"0 == save.T ? (save.X = 1) : (save.X = 2);") == (
            "if save.T == 0:\n    save.X = 1\nelse:\n    save.X = 2"
        )

    def test_a_ternary_chain_flattens_to_elif(self) -> None:
        out = rewrite_body(b"0 == save.T ? (save.X = 1) : 5 == save.T ? (save.X = 2) : (save.X = 3);")
        assert "elif save.T == 5:" in out

    def test_a_ternary_in_value_position_stays_an_expression(self) -> None:
        # Only statement position becomes control flow; a returned `?:` is a value.
        assert rewrite_expr(b"0 == save.T ? 1 : 2") == "return if save.T == 0 then 1 else 2"

    def test_a_sequence_condition_is_hoisted_before_the_if(self) -> None:
        assert rewrite_body(b"if ((save.E = save.X, save.Y > 5)) { save.Z = 1; }") == (
            "save.E = save.X\nif save.Y > 5:\n    save.Z = 1"
        )

    def test_a_return_sequence_is_hoisted_before_the_return(self) -> None:
        assert rewrite_body(b"return save.X = 1, save.X + 2;") == (
            "save.X = 1\nreturn save.X + 2"
        )


class TestDispatch:
    def test_finds_every_named_branch(self) -> None:
        tree = parse(BUNDLE)
        definition = next(
            d for d in find_definitions(tree) if d.name == "_customBlock_Demo"
        )
        keys = [b.key for b in branches_of(definition, BUNDLE)]
        assert keys == [
            "Simple",
            "Plumbing",
            "Cast",
            "Choice",
            "Ids",
            "Maths",
            "Odd",
        ]

    def test_functions_are_indexed_without_the_prefix(self) -> None:
        assert "Demo" in logic_functions(parse(BUNDLE), BUNDLE)

    def test_an_unknown_branch_is_none(self) -> None:
        assert find_branch(parse(BUNDLE), BUNDLE, "Demo", "Nope") is None

    def test_a_branch_carries_its_inputs_without_the_selector(self) -> None:
        # The first parameter is the dispatch key, spent selecting the branch, so
        # it is not an input to the formula; the rest are.
        source = b'r._customBlock_F = function (e, t, i) { if ("A" == e) return t + i; };'
        branch = find_branch(parse(source), source, "F", "A")
        assert branch is not None
        assert branch.params == ("t", "i")


class TestAFunctionWithNoChainIsOneRule:
    """A function that dispatches on nothing is a rule, and it is all of it.

    Most of the game's blocks have no chain in them: they take their arguments
    and compute an answer. Before this they reached the corpus as nothing at
    all, and a reader following `CritChance` out of a rendered rule landed on a
    name with no page behind it.
    """

    def taken(self, js: bytes) -> list[str]:
        tree = parse(js)
        return sorted(
            name for name, found in dispatch_by_function(tree, js).items() if found.taken
        )

    def one(self, js: bytes) -> Branch:
        found = dispatch_by_function(parse(js), js)
        assert len(found) == 1, sorted(found)
        rules = next(iter(found.values())).taken
        assert len(rules) == 1
        return rules[0]

    def test_the_rule_is_named_after_the_function(self) -> None:
        rule = self.one(b"r._customBlock_Thing = function (e) { return e + 1; };")
        assert (rule.function, rule.key) == ("Thing", "Thing")
        assert rule.whole

    def test_every_parameter_is_an_input(self) -> None:
        # A branch drops the dispatch key, which was spent selecting it. Here
        # nothing was spent, so dropping the first would leave the formula
        # naming a value the header never declares.
        rule = self.one(b"r._customBlock_T = function (e, t) { return e + t; };")
        assert rule.params == ("e", "t")

    def test_a_function_that_only_acts_is_not_a_rule(self) -> None:
        assert self.taken(b"r._customBlock_Act = function (e) { spawn(e); };") == []

    def test_a_bare_return_is_not_a_value(self) -> None:
        # An early exit out of a run of side effects. Counting it makes every
        # guarded procedure in the bundle look like a rule.
        assert self.taken(
            b"r._customBlock_Act = function (e) { if (e) return; spawn(e); };"
        ) == []

    def test_a_return_inside_a_callback_is_not_the_function_returning(self) -> None:
        # This is the whole of what separates a rule from an event handler. The
        # game's 631 event definitions return no value of their own, and every
        # value-returning `return` in them is inside a `runLater` callback like
        # this one. Reading those as the function's own makes 55 handlers that
        # only draw and spawn look like rules.
        assert self.taken(
            b"r._customBlock_Later = function (e) {"
            b" c.runLater(1, function (t) { return t * 2; }); };"
        ) == []

    def test_a_function_with_no_arguments_at_all_is_still_a_rule(self) -> None:
        # A zero-argument function is a data section everywhere else in the
        # pipeline, and `CritChance`, `PlayerHPmax` and fourteen others are
        # marked blocks that read everything they need from the save.
        rule = self.one(b"r._customBlock_CritChance = function () { return 5; };")
        assert (rule.key, rule.params) == ("CritChance", ())

    def test_a_function_the_game_does_not_mark_is_left_alone(self) -> None:
        # The one place in this pipeline gated on the author's marker rather
        # than on shape, because "the whole function" has no shape: every
        # function in the bundle returns something, engine and minifier
        # plumbing included.
        assert self.taken(b"la.JadeHelper = function (e) { return e + 1; };") == []

    def test_a_function_with_a_chain_is_not_also_taken_whole(self) -> None:
        # Rendering both would put one body in the corpus twice, once under its
        # keys and once under the function's name.
        source = b'r._customBlock_D = function (e) { if ("A" == e) return 1; };'
        rules = dispatch_by_function(parse(source), source)["D"].taken
        assert [(r.key, r.whole) for r in rules] == [("A", False)]

    def test_an_event_handler_is_walked_for_a_chain(self) -> None:
        # The locator can see event handlers now, and they go through the same
        # walk as everything else. On 1.21 not one of the 1,391 yields a branch
        # -- they compare an event code, not a string -- so this pins the reach
        # rather than a count: the build that gives one a string chain has it
        # rendered without anyone noticing the gap first.
        source = b'Qa.prototype = { _event_KILL: function (e) { if ("A" == e) return 1; } };'
        rules = dispatch_by_function(parse(source), source)["_event_KILL"].taken
        assert [r.key for r in rules] == ["A"]

    def test_an_event_handler_is_never_taken_whole(self) -> None:
        # A handler with no chain stays out. Taking the 631 of them whole is a
        # separate document -- a list of engine calls -- and not this corpus.
        source = b"Qa.prototype = { _event_KILL: function (e) { return e; } };"
        assert dispatch_by_function(parse(source), source) == {}

    def test_the_engine_s_own_property_functions_stay_out(self) -> None:
        # 7,663 functions in the bundle are written as properties and only 1,391
        # are the game's. `handleTouch`, `addEventListener` and `assemble` all
        # dispatch on strings -- of touch phases and device events -- and would
        # render as four rules of the runtime's own.
        source = b'Ga.prototype = { handleTouch: function (e) { if ("end" == e) return 1; } };'
        assert dispatch_by_function(parse(source), source) == {}


def test_a_return_is_read_at_the_function_s_own_level_only() -> None:
    source = b"r._customBlock_D = function (e) { return e; };"
    definition = next(
        d for d in find_definitions(parse(source)) if d.name == "_customBlock_D"
    )
    assert returns_a_value(definition.body)


def scan_source(js: bytes) -> Dispatch:
    """Scan one ``_customBlock_D(e)`` body written out in full."""
    source = b"r._customBlock_D = function (e) {" + js + b"};"
    definition = next(
        d for d in find_definitions(parse(source)) if d.name == "_customBlock_D"
    )
    return scan(definition, source)


class TestTheChainIsFoundInEveryShapeTheBundleWritesIt:
    """The game's dispatch survives minification in more than one shape.

    Walking only the direct children of the function body finds the first of
    these and none of the rest, which is how a corpus ends up holding one branch
    of a function that has twenty-two.
    """

    def test_a_flat_run_of_ifs_is_every_branch(self) -> None:
        found = scan_source(b'if ("A" == e) return 1; if ("B" == e) return 2;')
        assert [b.key for b in found.taken] == ["A", "B"]

    def test_a_chained_else_if_is_a_branch_like_any_other(self) -> None:
        # Each link of the chain is nested inside the link before it, so none
        # after the first is a child of the function body at all.
        found = scan_source(
            b'if ("A" == e) return 1; else if ("B" == e) return 2; '
            b'else if ("C" == e) return 3;'
        )
        assert [b.key for b in found.taken] == ["A", "B", "C"]

    def test_a_minified_ternary_chain_is_a_branch_like_any_other(self) -> None:
        # What the minifier makes of a chain whose arms are all values. Nothing
        # here is an `if` statement, so a walk looking only for those finds none
        # of it.
        found = scan_source(b'return "A" == e ? 1 : "B" == e ? 2 : "C" == e ? 3 : 0;')
        assert [b.key for b in found.taken] == ["A", "B", "C"]

    def test_the_branches_come_back_in_source_order(self) -> None:
        found = scan_source(
            b'if ("A" == e) return 1; if ("B" == e) { return "C" == e ? 2 : 3; } '
            b'else if ("D" == e) return 4;'
        )
        assert [b.key for b in found.taken] == ["A", "B", "D"]

    def test_a_key_spelled_twice_keeps_only_its_first_spelling(self) -> None:
        # The second can never be reached: the first has already returned. A
        # corpus holding it would carry a rule the game never runs.
        found = scan_source(b'if ("A" == e) return 1; if ("A" == e) return 2;')
        assert [b.key for b in found.taken] == ["A"]

    def test_a_nested_functions_parameter_is_not_the_dispatch_key(self) -> None:
        # The inner function spells its own first parameter `e` too. Its body is
        # not part of this chain, and reading it as one would invent a branch.
        found = scan_source(b'x = function (e) { if ("Inner" == e) return 1; };')
        assert found.taken == []


class TestAGuardIsSettledAgainstTheKey:
    """A branch is taken only where the dispatch key alone decides it runs.

    Anything else is reported with its reason. Recording a guarded branch
    without its guard would state a conditional rule as an unconditional one,
    which no later check over the corpus could see.
    """

    def test_a_prefix_test_on_the_key_is_discharged(self) -> None:
        found = scan_source(
            b'if (0 == e.indexOf("Fish")) { if ("FishSpeed" == e) return 1; }'
        )
        assert [b.key for b in found.taken] == ["FishSpeed"]
        assert found.refused == []

    def test_a_substring_test_on_the_key_is_discharged(self) -> None:
        found = scan_source(
            b'if (-1 != e.indexOf("Prow")) { if ("ChopProw" == e) return 1; }'
        )
        assert [b.key for b in found.taken] == ["ChopProw"]

    def test_a_disjunction_of_key_tests_is_discharged(self) -> None:
        found = scan_source(
            b'if ("A" == e || "B" == e) { if ("A" == e) return 1; }'
        )
        assert [b.key for b in found.taken] == ["A"]

    def test_the_else_of_a_key_test_is_discharged(self) -> None:
        # Reaching the `else` means the key was neither of those two, which the
        # key settles as surely as the `if` side does.
        found = scan_source(
            b'if ("A" == e || "B" == e) { return 0; } else { if ("C" == e) return 1; }'
        )
        assert [b.key for b in found.taken] == ["C"]

    def test_a_guard_the_key_cannot_settle_refuses_the_branch(self) -> None:
        found = scan_source(b'if (save.On == 1) { if ("A" == e) return 1; }')
        assert found.taken == []
        assert [(r.key, r.reason) for r in found.refused] == [
            ("A", "guarded by save.On == 1")
        ]

    def test_a_guard_that_assigns_before_it_tests_keeps_the_assignment(self) -> None:
        # The assignment runs before the branch does, so it is carried on the
        # branch and rendered in front of the formula. **This test said the
        # opposite until Task A112**: the branch was refused, on the same worry
        # -- that taking it would drop the assignment and leave the rule quietly
        # wrong. Refusing cost 33 branches in seven functions that then rendered
        # nothing at all, `AFKgains`'s MINING and CHOPPIN among them, and a
        # sequence's value is its last element either way. See
        # `logic.dispatch._effects_and_test`.
        found = scan_source(b'if ((save.N = 0), 0 == e.indexOf("M")) { if ("Mx" == e) return 1; }')
        assert [b.key for b in found.taken] == ["Mx"]
        kept = found.taken[0].prelude
        assert [one.text.decode() if one.text else "" for one in kept] == ["save.N = 0"]

    def test_a_branch_inside_a_loop_refuses(self) -> None:
        found = scan_source(b'for (i = 0; i < 3; i++) { if ("A" == e) return 1; }')
        assert found.taken == []
        assert [r.reason for r in found.refused] == [
            "inside a loop, which may not reach it"
        ]

    def test_a_branch_inside_a_condition_is_reported_rather_than_lost(self) -> None:
        # The game writes chains inside the condition of another `if`, where
        # they run for their effect. They cannot be taken, and the point of
        # reaching them at all is that they are named instead of missed.
        found = scan_source(b'if (("A" == e ? f() : 0), save.On) { return 1; }')
        assert found.taken == []
        assert [(r.key, r.reason) for r in found.refused] == [
            ("A", "inside a condition, evaluated for its effect")
        ]

    def test_a_refusal_names_the_rule_and_the_reason(self) -> None:
        found = scan_source(b'if (save.On == 1) { if ("A" == e) return 1; }')
        assert str(found.refused[0]) == "D.A: guarded by save.On == 1"


class TestATernaryArmIsRenderedAsTheReturnItIs:
    """A ternary arm is an expression; every other rule's body is a statement.

    The arm is the function's value for its key, so it renders with an explicit
    `return`. Without one these rules reach the page as a bare expression, which
    the value check's statement half cannot run -- so the corpus would grow while
    the share of it that anything checks fell.
    """

    def test_an_arm_is_marked_as_an_expression_and_an_if_body_is_not(self) -> None:
        found = scan_source(b'if ("A" == e) return 1; return "B" == e ? 2 : 0;')
        marked = {b.key: b.returns_expression for b in found.taken}
        assert marked == {"A": False, "B": True}

    def test_an_arm_reaches_the_page_with_its_return(self, tmp_path: Path) -> None:
        sections = tmp_path / "sections"
        (sections / "1.0").mkdir(parents=True)
        source = (
            b"r._customBlock_Chain = function (e) {"
            b'return "Plain" == e ? 1 + 2 : "Other" == e ? 4 : 0; };'
        )
        decipherer = Decipherer("1.0", bundle=source, sections_root=sections)
        assert decipherer.decipher("Chain", "Plain").formula == "return 1 + 2"
        assert decipherer.decipher("Chain", "Other").formula == "return 4"


class TestRewrite:
    def test_custom_block_calls_lose_their_prefix_and_module(self) -> None:
        assert demo("Simple") == 'return 1 + StampBonusOfTypeX("QuestExp") / 100'

    def test_engine_plumbing_is_stripped(self) -> None:
        # asNumber(getGameAttribute("DNSM").h.BoxRewards.h.Spawn)
        # `cache.` marks the developer's scratch store of calculated values.
        # It used to read `save.`, which claimed DNSM was the player's own
        # progress, which it is not. See CACHE_CONTAINERS in
        # logic/rewrite_base.py, and DATA_CONTAINERS for the shipped tables.
        assert demo("Plumbing") == "return cache.DNSM.BoxRewards.Spawn"

    def test_the_integer_cast_becomes_floor(self) -> None:
        assert demo("Cast") == "return floor(save.Lv0[1]) + 1"

    def test_ternaries_read_as_words(self) -> None:
        # The comparison is de-yoda'd too: `-1 == Dungon()` reads backwards, so the
        # literal moves to the right and the branch reads `Dungon() == -1`.
        assert demo("Choice") == "return if Dungon() == -1 then 5 else 9"

    def test_math_is_unqualified(self) -> None:
        assert demo("Maths") == "return max(1, floor(3.5))"

    def test_unrecognised_code_is_kept_not_dropped(self) -> None:
        # Faithfulness matters more than tidiness: a loop we cannot express
        # must still appear in the output.
        out = demo("Odd")
        assert "for" in out and "return i" in out

    def test_renaming_applies_to_call_names(self) -> None:
        tree = parse(BUNDLE)
        branch = find_branch(tree, BUNDLE, "Demo", "Simple")
        assert branch is not None
        text = Rewriter(BUNDLE, rename={"StampBonusOfTypeX": "StampBonus"}).rewrite(
            branch.body
        ).text
        assert "StampBonus(" in text

    def test_references_are_collected(self) -> None:
        tree = parse(BUNDLE)
        branch = find_branch(tree, BUNDLE, "Ids", "Ids") or find_branch(
            tree, BUNDLE, "Demo", "Ids"
        )
        assert branch is not None
        result = Rewriter(BUNDLE).rewrite(branch.body)
        assert {"GetTalentNumber", "Shrine"} <= result.calls


class TestAnnotate:
    @pytest.fixture
    def version(self, tmp_path: Path) -> Version:
        directory = tmp_path / "1.19"
        directory.mkdir(parents=True)
        (directory / "TalentIconNames.json").write_text(
            json.dumps(["ZERO", "ONE", "CMON_OUT_CRYSTALS"]), encoding="utf-8"
        )
        (directory / "ShrineInfo.json").write_text(
            json.dumps([["First_Shrine", "x"], ["Crescent_Shrine", "y"]]),
            encoding="utf-8",
        )
        (directory / "IDforCardBonus.json").write_text(
            json.dumps({"14": "+{%_Crystal_Mob_Spawn_Chance"}), encoding="utf-8"
        )
        return Version("1.19", tmp_path)

    def test_a_list_id_becomes_a_name(self, version: Version) -> None:
        # Resolvers are declared against the game's own call name.
        out = Annotator(version).annotate("GetTalentNumber(1, 2) / 100")
        assert out == "GetTalentNumber(1, 2 = CMON OUT CRYSTALS) / 100"

    def test_a_name_with_a_comma_stays_inside_its_argument(
        self, tmp_path: Path
    ) -> None:
        # `Talent(1, 289 = WOAH, THAT WAS FAST!)` is the game's own name for
        # talent 289, and the comma splits the argument the annotation sits
        # inside: anything reading the page back sees three arguments where the
        # rule has two, and 2 rules could not be parsed at all.
        directory = tmp_path / "1.19"
        directory.mkdir(parents=True)
        (directory / "TalentIconNames.json").write_text(
            json.dumps(["ZERO", "ONE", "WOAH,_THAT_WAS_FAST!"]), encoding="utf-8"
        )
        out = Annotator(Version("1.19", tmp_path)).annotate("GetTalentNumber(1, 2)")
        assert out == "GetTalentNumber(1, 2 = WOAH THAT WAS FAST!)"

    def test_a_row_id_uses_the_named_column(self, version: Version) -> None:
        assert Annotator(version).annotate("Shrine(1)") == "Shrine(1 = Crescent Shrine)"

    def test_a_dict_id_becomes_its_value(self, version: Version) -> None:
        out = Annotator(version).annotate("CardBonusREAL(14)")
        assert "Crystal Mob Spawn Chance" in out

    def test_an_unknown_call_is_left_alone(self, version: Version) -> None:
        assert Annotator(version).annotate("Mystery(3)") == "Mystery(3)"

    def test_an_out_of_range_id_is_left_alone(self, version: Version) -> None:
        assert Annotator(version).annotate("Shrine(99)") == "Shrine(99)"

    def test_a_non_numeric_argument_is_left_alone(self, version: Version) -> None:
        text = 'GetTalentNumber(1, "x")'
        assert Annotator(version).annotate(text) == text

    def test_renamed_calls_still_resolve(self, version: Version) -> None:
        out = Annotator(version, rename={"GetTalentNumber": "Talent"}).annotate(
            "Talent(1, 2)"
        )
        assert "CMON OUT CRYSTALS" in out


class TestAgainstTheRealBundle:
    """The shape the whole thing depends on: flat `if ("Name" == e)` sequences."""

    pytestmark = pytest.mark.slow

    def test_the_real_dispatch_shape_still_holds(
        self, real_decipherer: Decipherer
    ) -> None:
        names = dict(real_decipherer.names())
        assert names.get("ArbitraryCode", 0) > 10
        assert sum(names.values()) > 500

    def test_a_known_formula_reads_cleanly(self, real_decipherer: Decipherer) -> None:
        result = real_decipherer.decipher("ArbitraryCode", "QuestEXP")
        assert result.formula == 'return 1 + StampBonus("QuestExp") / 100'

    def test_the_default_argument_guard_is_folded(
        self, real_decipherer: Decipherer
    ) -> None:
        # A default-argument guard prints as `if null == r = temp = e = 0:`; it
        # never fires, so the statement is the assignment, in every rule.
        guard = re.compile(r"^if null == \w+ = ")
        for branch in real_decipherer.keys("ArbitraryCode"):
            formula = real_decipherer.decipher("ArbitraryCode", branch.key).formula
            assert not any(guard.match(line.strip()) for line in formula.split("\n")), branch.key

    def test_a_rule_reports_the_inputs_it_reads(
        self, real_decipherer: Decipherer
    ) -> None:
        # `AtomCollider(e, t, i)`: `t` selects the bonus and indexes the tables.
        # `i` is declared by the enclosing dispatch function and never appears
        # in this branch, so it is left out -- the header exists to explain the
        # free variables in the body, and a name that is not in the body
        # explains nothing. The expectation changed deliberately.
        result = real_decipherer.decipher("AtomCollider", "AtomBonuses")
        assert result.params == ["t"]
        assert result.reused == []

    def test_a_reused_input_is_listed_and_flagged(
        self, real_decipherer: Decipherer
    ) -> None:
        # `DungeonCalc.RNGdropID` branches five ways on its argument and then
        # sets it to 0 and loops on it. Both meanings are on the page, so the
        # name stays listed and says so; dropping it would claim the rule takes
        # nothing while it dispatches on its argument.
        result = real_decipherer.decipher("DungeonCalc", "RNGdropID")
        [name] = result.params
        assert result.reused == [name]
        assert result.input_line() == f"{name} (read, then reused as a counter)"

    def test_an_input_the_rule_only_uses_as_scratch_is_not_listed(
        self, real_decipherer: Decipherer
    ) -> None:
        # `Breeding.ShinyBonusS` declares `t, i, s`. `t` is written before it is
        # ever read -- the compiler recycling the parameter slot as
        # `for t in range(4)` -- and `s` never appears. `i` is the real input.
        result = real_decipherer.decipher("Breeding", "ShinyBonusS")
        assert result.params == ["i"]

    def test_a_rule_that_reads_none_of_its_inputs_prints_no_header(
        self, real_decipherer: Decipherer
    ) -> None:
        # 493 of the 975 rules that declare inputs. An empty line is worse than
        # no line: it says the question was asked and came back blank.
        result = real_decipherer.decipher("Summoning", "GrimoireUpgTotal")
        assert result.params == []
        assert "inputs:" not in result.render()


class TestTheCorpusHoldsNothingThatComputesNothing:
    """The boundary of what the corpus is, against the bundle itself.

    697 functions in the game return no value of their own -- 66 marked blocks
    and all 631 event definitions -- and 14 are in the corpus because they hold
    a string chain, which is a separate test. The other 683 stay out: nothing
    here can check a run of engine calls, because the value check needs a return
    and the changelog reports arithmetic that changed.

    These pin the property rather than the 683, so a new game build cannot fail
    them by adding a handler.
    """

    pytestmark = pytest.mark.slow

    def test_a_rule_taken_whole_always_returns_a_value(
        self, real_decipherer: Decipherer
    ) -> None:
        # Lifting the gate renders 5.9 million characters that no check reaches,
        # under a heading saying these are the game's rules.
        whole = [
            (name, branch)
            for name, branches in real_decipherer.functions.items()
            for branch in branches
            if branch.whole
        ]
        assert len(whole) > 50, "the whole-function mode found nothing to check"
        assert [name for name, branch in whole if not returns_a_value(branch.body)] == []

    def test_no_event_handler_is_in_the_corpus_whole(
        self, real_decipherer: Decipherer
    ) -> None:
        # The 631 handlers are the bulk of what stays out. One reaching the
        # corpus whole means the marker gate moved, which is a decision and not
        # a side effect of another change.
        assert [
            name
            for name, branches in real_decipherer.functions.items()
            if name.startswith(("_event_", "_customEvent_"))
            and any(branch.whole for branch in branches)
        ] == []


class TestTheConsoleFold:
    """`logic --function X --key Y` folds a long line; the file keeps the line.

    Only this renderer. `Deciphered.formula` is unwrapped, `_rules.json` holds
    that, and the markdown pages fold with `logic.layout.wrap` instead.
    """

    LONG = "save.Thing[0] * " * 12 + "1"

    def test_an_indented_line_keeps_its_indent_on_the_first_piece(self) -> None:
        # It did not. `line.split(" ")` gives an empty token per space of the
        # indent and the accumulator drops every one, so the statement came back
        # at column zero with its continuations indented -- reading as a line
        # that had left its block. Invisible because the lines that fold are the
        # long ones and nobody reads those in a terminal.
        shown = _wrap(f"    {self.LONG}", 96).splitlines()
        assert len(shown) > 1
        assert shown[0].startswith("    save.Thing")
        assert all(one.startswith("        *") for one in shown[1:])

    def test_a_line_at_column_zero_folds_exactly_as_before(self) -> None:
        shown = _wrap(self.LONG, 96).splitlines()
        assert shown[0].startswith("save.Thing")
        assert all(one.startswith("    *") for one in shown[1:])

    def test_folding_rebuilds_the_line_word_for_word(self) -> None:
        # The indent is the only thing added: what is between the words is what
        # was there, at every depth of block.
        for indent in ("", "    ", "        "):
            line = f"{indent}{self.LONG}"
            shown = _wrap(line, 96).splitlines()
            assert " ".join(one.strip() for one in shown) == " ".join(line.split())

    def test_a_line_that_fits_is_returned_untouched(self) -> None:
        assert _wrap("    cache.DNSM.X = 1", 96) == "    cache.DNSM.X = 1"


class TestInlining:
    """Minifier temporaries are substituted away; anything mutated is not."""

    def test_a_single_use_temporary_is_inlined(self) -> None:
        source = b"""
        r._customBlock_D = function (e) {
            if ("T" == e) {
                var t = a.engine.getGameAttribute("DNSM").h.BoxRewards;
                return t.h.Spawn;
            }
        };
        """
        branch = find_branch(parse(source), source, "D", "T")
        assert branch is not None
        text = Rewriter(source).rewrite(branch.body).text
        assert text.strip() == "return cache.DNSM.BoxRewards.Spawn"

    def test_a_loop_counter_is_never_inlined(self) -> None:
        """It changes, so replacing it with its initial value would be wrong."""
        source = b"""
        r._customBlock_D = function (e) {
            if ("T" == e) { for (var i = 0; i < 3; ) i++; return i; }
        };
        """
        branch = find_branch(parse(source), source, "D", "T")
        assert branch is not None
        text = Rewriter(source).rewrite(branch.body).text
        assert "return i" in text

    def test_inlining_can_be_turned_off(self) -> None:
        source = b"""
        r._customBlock_D = function (e) {
            if ("T" == e) { var t = a.engine.getGameAttribute("Lv0"); return t; }
        };
        """
        branch = find_branch(parse(source), source, "D", "T")
        assert branch is not None
        assert "t = save.Lv0" in Rewriter(source, inline=False).rewrite(branch.body).text


class TestPlainNumbers:
    def test_scientific_notation_becomes_digits(self) -> None:
        from idleonwikibot.core.logic.rewrite_base import plain_number

        assert plain_number("2e3") == "2000"
        assert plain_number("86e3") == "86000"

    def test_small_fractions_stay_readable(self) -> None:
        from idleonwikibot.core.logic.rewrite_base import plain_number

        assert plain_number("1e-5") == "0.00001"

    def test_ordinary_numbers_are_untouched(self) -> None:
        from idleonwikibot.core.logic.rewrite_base import plain_number

        assert plain_number("7") == "7"
        assert plain_number("0.5") == "0.5"


class TestSectionIndexAnnotation:
    """Ragged-section entries get named from overrides/names/section_indexes/."""

    @pytest.fixture
    def annotator(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> Iterator[Annotator]:
        from conftest import fake_overrides


        # Every override file `annotate()` reads, not only the two the save-index
        # path reads: a fake directory missing one makes this class pass only
        # when something earlier in the session has already warmed the cache.
        fake = fake_overrides(
            tmp_path,
            copy=("logic_ids", "placeholders"),
            write={
                "section_indexes": '[[entry]]\nsection = "HolesInfo"\n'
                'index = 42\nname = "BellCosts"\n'
            },
        )
        monkeypatch.setattr("idleonwikibot.repos._core.overrides.loader.OVERRIDES_DIR", fake)
        overrides.forget_everything_read()

        directory = tmp_path / "sections" / "1.19"
        directory.mkdir(parents=True)
        yield Annotator(Version("1.19", tmp_path / "sections"))
        overrides.forget_everything_read()

    def test_a_known_entry_is_named(self, annotator: Annotator) -> None:
        assert annotator.annotate_indexes("HolesInfo[42]") == "HolesInfo[42 = BellCosts]"

    def test_an_unknown_entry_is_left_alone(self, annotator: Annotator) -> None:
        assert annotator.annotate_indexes("HolesInfo[99]") == "HolesInfo[99]"

    def test_other_subscripts_are_untouched(self, annotator: Annotator) -> None:
        assert annotator.annotate_indexes("Holes[16]") == "Holes[16]"

    def test_it_runs_as_part_of_annotate(self, annotator: Annotator) -> None:
        assert "BellCosts" in annotator.annotate("CustomLists.HolesInfo[42][0]")


class TestSaveIndexAnnotation:
    """A proposed save-slot name is opt-in and always marked."""

    @pytest.fixture
    def annotator_for(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> Iterator[Any]:
        from conftest import fake_overrides


        # Every override file `annotate()` reads, not only the two the save-index
        # path reads: a fake directory missing one makes this class pass only
        # when something earlier in the session has already warmed the cache.
        fake = fake_overrides(
            tmp_path,
            copy=("logic_ids", "placeholders", "section_indexes"),
            write={
                "save_indexes": '[[entry]]\n'
                'container = "OptionsListAccount"\n'
                "index = 369\n"
                'name = "Emperor kills"\n'
                'verdict = "confirmed"\n'
                'source = "write"\n'
                'evidence = "test"\n'
                "\n"
                "[[entry]]\n"
                'container = "OptionsListAccount"\n'
                "index = 42\n"
                'name = "Some guess"\n'
                'verdict = "proposed"\n'
                'source = "write"\n'
                'evidence = "test"\n'
            },
        )
        monkeypatch.setattr("idleonwikibot.repos._core.overrides.loader.OVERRIDES_DIR", fake)
        overrides.forget_everything_read()

        (tmp_path / "sections" / "1.19").mkdir(parents=True)

        def make(with_proposals: bool = False) -> Annotator:
            return Annotator(
                Version("1.19", tmp_path / "sections"), with_proposals=with_proposals
            )

        yield make
        overrides.forget_everything_read()

    def test_default_output_hides_a_proposal(self, annotator_for: Any) -> None:
        annotator = annotator_for()
        text = "save.OptionsListAccount[42]"
        assert annotator.annotate_save_indexes(text) == text
        assert annotator.proposed_save_names == 0

    def test_a_confirmed_name_is_shown_regardless_of_the_flag(
        self, annotator_for: Any
    ) -> None:
        annotator = annotator_for()
        out = annotator.annotate_save_indexes("save.OptionsListAccount[369]")
        assert out == "save.OptionsListAccount[369 = Emperor kills]"
        assert annotator.confirmed_save_names == 1

    def test_a_proposal_is_shown_only_when_asked_for(self, annotator_for: Any) -> None:
        annotator = annotator_for(with_proposals=True)
        out = annotator.annotate_save_indexes("save.OptionsListAccount[42]")
        assert out == "save.OptionsListAccount[42 ?Some guess]"
        assert annotator.proposed_save_names == 1

    def test_a_proposal_never_uses_the_confirmed_mark(self, annotator_for: Any) -> None:
        annotator = annotator_for(with_proposals=True)
        out = annotator.annotate_save_indexes("save.OptionsListAccount[42]")
        assert "=" not in out
        assert "?" in out

    def test_it_runs_as_part_of_annotate(self, annotator_for: Any) -> None:
        annotator = annotator_for(with_proposals=True)
        assert "?Some guess" in annotator.annotate("save.OptionsListAccount[42]")


class TestSavePrefix:
    """`save.` separates the player's own progress from the shipped tables."""

    def rewrite(self, body: bytes) -> str:
        source = b'r._customBlock_D = function (e) { if ("T" == e) return ' + body + b"; };"
        branch = find_branch(parse(source), source, "D", "T")
        assert branch is not None
        return Rewriter(source).rewrite(branch.body).text.strip()

    def test_a_save_read_is_marked(self) -> None:
        assert self.rewrite(b'a.engine.getGameAttribute("Spelunk")[46]') == (
            "return save.Spelunk[46]"
        )

    def test_a_shipped_table_is_not_marked(self) -> None:
        # `CustomLists` is where the extracted sections live, so it is data and
        # reads without the prefix.
        assert self.rewrite(
            b'a.engine.getGameAttribute("CustomLists").h.HolesInfo[42]'
        ) == "return CustomLists.HolesInfo[42]"

    def test_the_two_are_told_apart_in_one_formula(self) -> None:
        # `Research` is both, which is the whole reason the prefix earns its noise.
        text = self.rewrite(
            b'a.engine.getGameAttribute("Research")[12]'
            b' + a.engine.getGameAttribute("CustomLists").h.Research[28]'
        )
        assert text == "return save.Research[12] + CustomLists.Research[28]"


class TestACounterStep:
    """`e++` alone on a line is `e += 1`, and only alone on a line."""

    def test_a_bare_step_is_an_augmented_assignment(self) -> None:
        # The page's language has `+=` and no `++`, so a reader -- and anything
        # reading the page back -- met a token neither of them knew. 17 rules
        # carried one.
        assert rewrite_body(b"e++;") == "e += 1"

    def test_a_bare_decrement_goes_the_other_way(self) -> None:
        assert rewrite_body(b"e--;") == "e -= 1"

    def test_a_step_whose_value_is_used_keeps_the_compilers_spelling(self) -> None:
        # This is what makes the case above safe. Which side the operator sits
        # on decides what the *expression* is worth -- `s = e++` and `s = ++e`
        # differ by one -- and a statement's value goes nowhere, so only a
        # statement may be reworded. Rewording this one would change the rule.
        assert rewrite_body(b"s = e++;") == "s = e++"


class TestJavaScriptIdioms:
    """Idioms the compiler had no operator for, read back as what they ask.

    Every one of these is decided at the parse tree rather than on rendered text,
    because the operator, which side the literal sits on, and what type the
    receiver is are questions only the tree answers.
    """

    def test_a_string_coercion_becomes_str(self) -> None:
        assert rewrite_expr(b'("" + t)') == "return str(t)"

    def test_a_bare_string_coercion_is_caught_too(self) -> None:
        # 135 of the corpus's sites have no brackets round them, almost all of
        # them array subscripts: `save.PlayerDATABASE["" + d]`.
        assert rewrite_expr(b'x["" + d]') == "return x[str(d)]"

    def test_a_real_concatenation_is_left_alone(self) -> None:
        assert rewrite_expr(b'"Kick_" + t') == 'return "Kick_" + t'

    def test_a_negation_is_the_word_the_page_uses(self) -> None:
        # `not` is what the page writes everywhere else -- `not in`, `is not
        # set`, `if not c then`. Four sites kept the compiler's `!`, and a
        # reader who met one had to know two negations for one idea.
        assert rewrite_expr(b"!(t < 4)") == "return not (t < 4)"

    def test_a_negated_name_needs_no_brackets(self) -> None:
        assert rewrite_expr(b"!t") == "return not t"

    def test_length_becomes_len(self) -> None:
        assert rewrite_expr(b"save.Meals[0].length") == "return len(save.Meals[0])"

    def test_counting_an_objects_keys_becomes_len_of_the_object(self) -> None:
        # `Object.keys(x).length` is asking how many keys `x` has. The list of
        # keys is JavaScript's way of counting them, not part of the question.
        assert rewrite_expr(b"Object.keys(t).length") == "return len(t)"

    def test_listing_an_objects_keys_keeps_the_list(self) -> None:
        assert rewrite_expr(b"Object.keys(t)[i]") == "return keys(t)[i]"

    def test_an_arithmetic_identity_is_dropped(self) -> None:
        assert rewrite_expr(b"t * 1") == "return t"
        assert rewrite_expr(b"t / 1") == "return t"
        assert rewrite_expr(b"t + 0") == "return t"
        assert rewrite_expr(b"1 * t") == "return t"

    def test_a_near_miss_identity_is_not_dropped(self) -> None:
        # The survey's text probe for `* 1` also matched `* 1.5`, and its probe
        # for `1 *` matched the `1` ending `AFKgetDN1`. Matching the literal node
        # instead is why neither can happen here.
        assert rewrite_expr(b"t * 1.5") == "return t * 1.5"
        assert rewrite_expr(b"AFKgetDN1 * t") == "return AFKgetDN1 * t"

    def test_a_signed_one_is_not_an_identity(self) -> None:
        # `-1 * t` negates; `-1` parses as a unary minus over a number, never as
        # the literal `1`, so it cannot be mistaken for one.
        assert rewrite_expr(b"-1 * t") == "return -1 * t"

    def test_a_string_concatenation_with_zero_is_not_an_identity(self) -> None:
        assert rewrite_expr(b'"abc" + 0') == 'return "abc" + 0'

    def test_a_non_commuting_identity_only_fires_on_the_right(self) -> None:
        # `t / 1` is `t`; `1 / t` is a reciprocal.
        assert rewrite_expr(b"1 / t") == "return 1 / t"
        assert rewrite_expr(b"0 - t") == "return 0 - t"


class TestIndexSearch:
    """An `.indexOf` compared against a sentinel, read as the test it stands for."""

    def test_not_minus_one_is_membership(self) -> None:
        assert rewrite_expr(b'-1 != x.indexOf("a")') == 'return "a" in x'

    def test_minus_one_is_absence(self) -> None:
        assert rewrite_expr(b'-1 == x.indexOf("a")') == 'return "a" not in x'

    def test_at_least_zero_is_membership(self) -> None:
        assert rewrite_expr(b'x.indexOf("a") >= 0') == 'return "a" in x'

    def test_below_zero_is_absence(self) -> None:
        assert rewrite_expr(b'x.indexOf("a") < 0') == 'return "a" not in x'

    def test_zero_on_a_provable_string_is_a_prefix_test(self) -> None:
        assert rewrite_expr(b'("" + t).indexOf("Mob") == 0') == (
            'return str(t).startswith("Mob")'
        )

    def test_not_zero_on_a_provable_string_negates_the_prefix_test(self) -> None:
        assert rewrite_expr(b'("" + t).indexOf("Mob") != 0') == (
            'return not str(t).startswith("Mob")'
        )

    def test_zero_on_an_unprovable_receiver_is_left_alone(self) -> None:
        # `== 0` means "starts with" for a string and "is the first element" for
        # an array. `t` could be either, so the site stays as it was and is
        # counted as residue -- which is what the residue count is for.
        assert rewrite_expr(b't.indexOf("Crystal") == 0') == (
            'return t.indexOf("Crystal") == 0'
        )

    def test_an_index_used_as_a_position_is_not_a_membership_test(self) -> None:
        # 38 of the corpus's 46 sites ask *where* something is and use the answer
        # as a subscript. That is a real question, not an un-rewritten idiom.
        assert rewrite_expr(b"y[x.indexOf(t)]") == "return y[x.indexOf(t)]"

    def test_a_javascript_builtin_is_not_recorded_as_a_game_rule(self) -> None:
        # `f.call(this, x)` and `Object.keys(x)` were being listed in the Uses
        # line of 74 rules as though they were pieces of Idleon.
        source = b'r._customBlock_D = function (e) { if ("T" == e) return Object.keys(t).length; };'
        branch = find_branch(parse(source), source, "D", "T")
        assert branch is not None
        assert "keys" not in Rewriter(source).rewrite(branch.body).calls


def test_the_rewriter_finds_handlers_from_every_module() -> None:
    """The class is assembled from mixins, and nothing else would notice a gap.

    Handlers are looked up by name off `self`, so a module that stopped being
    mixed in would not fail to import -- it would quietly render those nodes as
    raw source text and count them as unknown.
    """
    for handler, module in (
        ("_n_binary_expression", "rewrite_operators"), ("_n_call_expression", "rewrite_expressions"),
        ("_n_if_statement", "rewrite_statements"),
        ("_index_of", "rewrite_idioms"),
        ("_node", "rewrite_base"),
    ):
        found = getattr(Rewriter, handler, None)
        assert found is not None, handler
        assert found.__module__.endswith(module), handler


def test_a_yoda_index_test_is_read_in_either_direction() -> None:
    """`0 <= x.indexOf(y)` is the same question as `x.indexOf(y) >= 0`.

    The compiler writes both, and the de-yoda flip that makes them look alike
    runs on rendered text -- too late for the tree to still be asking. Missing
    this left one real membership test in the residue count.
    """
    assert rewrite_expr(b'0 <= x.indexOf("a")') == 'return "a" in x'
    assert rewrite_expr(b'0 > x.indexOf("a")') == 'return "a" not in x'
    # `indexOf(y) > 0` is "found, but not first", which is a different claim.
    assert rewrite_expr(b'x.indexOf("a") > 0') == 'return x.indexOf("a") > 0'
    assert rewrite_expr(b'x.indexOf("a") <= 0') == 'return x.indexOf("a") <= 0'


class TestAReturnedLadder:
    """A `?:` chain in return position, once it stops fitting on a line.

    A returned `?:` is a value and is shown as one -- that is what
    `test_a_ternary_in_value_position_stays_an_expression` says, and it still
    holds for a choice between two things. But the compiler chains these: 90
    rules carry three arms or more, and `Minehead.Button_uHave` chains 59 into
    a single line of 2,568 characters reading
    `if t == 0 then ... else if t == 1 then ... else if t == 2 then ...`.
    Nothing is a value at that length. Three arms is where it is written out.
    """

    def test_two_arms_stay_one_value(self) -> None:
        assert rewrite_expr(b"0 == save.T ? 1 : 5 == save.T ? 2 : 3") == (
            "return if save.T == 0 then 1 else if save.T == 5 then 2 else 3"
        )

    def test_three_arms_are_written_out(self) -> None:
        out = rewrite_expr(
            b"0 == save.T ? 1 : 5 == save.T ? 2 : 9 == save.T ? 3 : 4"
        )
        assert out == (
            "if save.T == 0:\n"
            "    return 1\n"
            "elif save.T == 5:\n"
            "    return 2\n"
            "elif save.T == 9:\n"
            "    return 3\n"
            "else:\n"
            "    return 4"
        )

    def test_the_whole_ladder_unfolds_not_just_its_head(self) -> None:
        # Unfolding the first arm and leaving the rest inline would swap one
        # long line for a slightly shorter one, which is not the point.
        out = rewrite_expr(
            b"0 == save.T ? 1 : 1 == save.T ? 2 : 2 == save.T ? 3 : "
            b"3 == save.T ? 4 : 5"
        )
        assert "then" not in out
        assert out.count("elif ") == 3

    def test_arms_are_counted_wherever_they_are_written(self) -> None:
        # `Holes.WellOpal_cost` is `A ? (B ? x : C ? y : z) : w` -- two arms on
        # the else side, three choices in the expression. Counting only the
        # else side left it as 190 characters on one line.
        out = rewrite_expr(
            b"0 == save.T ? (1 == save.X ? 6 : 2 == save.X ? 60 : 7) : 8"
        )
        assert out.startswith("if save.T == 0:")
        assert "else:\n    return 8" in out

    def test_an_arm_that_runs_statements_still_unfolds_at_any_length(self) -> None:
        # The older reason, unchanged: statements inside a bracket opened on
        # the `return` line are unreadable however short the chain is.
        out = rewrite_expr(b"0 == save.T ? (save.X = 1, 2) : 3")
        assert out == (
            "if save.T == 0:\n"
            "    save.X = 1\n"
            "    return 2\n"
            "else:\n"
            "    return 3"
        )


class TestAnOrChainOfEqualityTests:
    """`t == 32 || t == 1 || ...` asks one question, once per value.

    `Summoning.VaultUpgBonus` spells it 30 times in a row. As a membership test
    it is one line a reader takes in at once, and it is the same claim: the
    order is the game's, and so are its duplicates -- that rule really does ask
    `t == 999` twice, and dropping the second would be editing the game rather
    than reading it.

    The refusals are the half that matters. An arm testing something else makes
    the chain a different question, and folding the rest would hide that arm
    inside a list where nobody would look for it. All three chains left in the
    corpus are refused for exactly that reason.
    """

    def test_a_chain_on_one_name_folds(self) -> None:
        assert rewrite_expr(b"1 == save.T || 2 == save.T || 3 == save.T || 4 == save.T") == (
            "return save.T in (1, 2, 3, 4)"
        )

    def test_the_order_and_the_repeats_are_the_games(self) -> None:
        assert rewrite_expr(b"9 == save.T || 1 == save.T || 9 == save.T || 4 == save.T") == (
            "return save.T in (9, 1, 9, 4)"
        )

    def test_a_short_chain_is_left_as_it_reads(self) -> None:
        # `a == 1 or a == 2` is already what a person would say.
        assert rewrite_expr(b"1 == save.T || 2 == save.T") == (
            "return save.T == 1 or save.T == 2"
        )

    def test_a_chain_on_two_different_names_is_refused(self) -> None:
        # `RunCodeOfType.AllowUI` mixes `save.MenuType2 == 70` with a call.
        out = rewrite_expr(
            b"1 == save.T || 2 == save.T || 3 == save.U || 4 == save.T"
        )
        assert " in (" not in out

    def test_an_arm_asking_something_else_is_refused(self) -> None:
        # `RunCodeOfTypeXforThingY.TalentBannedforAllLV` mixes a range test in.
        out = rewrite_expr(
            b"1 == save.T || save.T > 5 || 3 == save.T || 4 == save.T"
        )
        assert " in (" not in out

    def test_a_compound_arm_is_refused(self) -> None:
        # `GamingStatType.PaletteBonus` ands each equality with another test.
        out = rewrite_expr(
            b"1 == save.T && save.U == 1 || 2 == save.T || 3 == save.T || 4 == save.T"
        )
        assert " in (" not in out


class TestAStatementTheCompilerFoldedIntoAnExpression:
    """Statements the minifier wrote inside a value, printed as statements.

    Printed inline they gave lines that are not valid -- `if null == r = temp =
    e = 0:` -- or that put a statement inside a test. Each shape here is from the
    bundle.
    """

    def test_the_dead_default_argument_guard_folds_to_its_assignment(self) -> None:
        # `ArbitraryCode.AddChatMessage`, six times. A number is never null, so
        # the guard never fires and the statement is the assignment.
        assert rewrite_body(b"null==(r=_=o=0)&&(r=0);") == "r = _ = o = 0"

    def test_statements_folded_into_a_condition_unfold(self) -> None:
        # `_event_007sec`: `if (A && (s1, s2, B)) body` is `if A: s1; s2; if B`.
        assert rewrite_body(b"if(t<1&&(s.x=0,s.y=1,s.z>2))q.w=1;") == (
            "if t < 1:\n    s.x = 0\n    s.y = 1\n    if s.z > 2:\n        q.w = 1"
        )

    def test_a_leading_comma_list_whose_test_folds_statements_unfolds(self) -> None:
        # `ActorEvents_498.init` starts its dungeon timers inside a condition.
        assert rewrite_body(b"if(q.a=1,0<q.b&&(c.go(1),q.c>2))q.w=1;") == (
            "q.a = 1\nif q.b > 0:\n    c.go(1)\n    if q.c > 2:\n        q.w = 1"
        )

    def test_an_assignment_that_runs_first_is_lifted(self) -> None:
        # `_event_Quests`: the `108` in front reads nothing `s` could change.
        assert rewrite_body(b"if(108+(s=o++)<=109||q.x)q.w=1;") == (
            "s = o\no += 1\nif (108 + s <= 109 or q.x):\n    q.w = 1"
        )

    def test_an_assignment_that_may_not_run_keeps_its_brackets(self) -> None:
        assert rewrite_body(b"if(q.x||(s=q.y)>2)q.w=1;") == (
            "if (q.x or (s = q.y) > 2):\n    q.w = 1"
        )

    def test_a_returned_assignment_is_made_then_returned(self) -> None:
        # `AFKcode.Cauldron`.
        assert rewrite_body(b"return q.x=q.x+t;") == "q.x = q.x + t\nreturn q.x"

    def test_a_callback_is_a_block_under_its_call(self) -> None:
        # `_event_KILL`.
        assert rewrite_body(
            b"var r=this;c.runLater(700,function(o){r.actor.growTo(2)},this.actor);"
        ) == "c.runLater(700, this.actor):\n    this.actor.growTo(2)"

    def test_a_loop_capture_is_a_block_with_its_captured_values(self) -> None:
        # `_event_Boss0Death`: the outer function is called at once with the
        # loop's values and returns the callback that runs later.
        assert rewrite_body(
            b"c.runLater(850,function(o){return function(n){q.x=o[0]}}(s),this.actor);"
        ) == "c.runLater(850, this.actor) with o = s:\n    q.x = o[0]"

    def test_a_callback_parameter_is_not_the_temporary_of_the_same_letter(self) -> None:
        body = rewrite_body(b"var o=q.x;c.runLater(9,function(o){o.stop()});q.y=o;")
        assert "o.stop()" in body
        assert "given o" in body

    def test_a_closure_alias_is_this_outside_a_callback_that_shadows_it(self) -> None:
        # `var o = this` reaches every callback that does not take `o` itself.
        body = rewrite_body(
            b"var o=this;c.runLater(1,function(n){o.x=1});c.runLater(2,function(o){o.stop()});"
        )
        assert "this.x = 1" in body
        assert "o.stop()" in body

    def test_a_callback_writing_its_own_parameter_leaves_the_alias_alone(self) -> None:
        # `ActorEvents_481.init`: `function(o){ o = 0; ... }` writes the
        # callback's `o`, and the `var o = this` around it is still `this`.
        body = rewrite_body(
            b"var o=this;c.runLater(5,function(o){o=0;q.x=o});q.y=o._GenINFO[64];"
        )
        assert "q.y = this._GenINFO[64]" in body
        assert "q.x = o" in body

    def test_an_engine_binding_read_only_as_the_engine_is_dropped(self) -> None:
        # `_event_KILL` binds the engine 37 times to write one attribute each.
        assert (
            rewrite_body(b"var n=a.engine;n.gameAttributes.h.X=1;n=q.y;q.z=n;")
            == "save.X = 1\nn = q.y\nq.z = n"
        )

    def test_an_engine_binding_read_some_other_way_is_kept(self) -> None:
        body = rewrite_body(b"var n=a.engine;n.gameAttributes.h.X=1;q.z=n.scenes;n=q.y;q.w=n;")
        assert body.startswith("n = a.engine")

    def test_an_engine_alias_write_is_a_save_write(self) -> None:
        assert (
            rewrite_body(b"var n=a.engine;n.gameAttributes.h.DummyNumber4=5;")
            == "save.DummyNumber4 = 5"
        )

    def test_a_var_with_no_value_assigns_nothing(self) -> None:
        # A `var` inside a loop does not clear the name on the next pass.
        assert rewrite_body(b"var s;q.x=1;") == "q.x = 1"


class TestAnAssignmentUsedAsAReceiver:
    """The compiler parks a container in a temporary *while* writing through it.

    Rendered as one line, `(e = D).h.X = v` came out `e = cache.DNSM.X = v`,
    which reads as a chain -- and the peephole then split it the way chains
    split, into `e = v` and `cache.DNSM.X = v`. So the page carried a write to
    `e` that never happens, and once the de-aliaser resolved the temporary it
    read `cache.DNSM = v`: a claim that the whole cache had been replaced by one
    value. **12 rules said it, and none do now.**

    `against_bare` could never have caught this. It asks what the page is
    missing, and this was the page saying something extra.
    """

    def test_the_binding_and_the_write_are_two_statements(self) -> None:
        out = rewrite_body(b'(e=a.engine.getGameAttribute("DNSM")).h.X=5;')
        assert out == "e = cache.DNSM\ncache.DNSM.X = 5"

    def test_the_container_is_written_not_the_temporary(self) -> None:
        out = rewrite_body(b'(e=a.engine.getGameAttribute("DNSM")).h.X=5;')
        assert "cache.DNSM = 5" not in out
        assert "e = 5" not in out

    def test_an_ordinary_chain_is_still_a_chain(self) -> None:
        # `save.A = save.B = 0` really does write both, and must not be touched.
        assert rewrite_body(b"save.A=save.B=0;") == "save.A = save.B = 0"


class TestAConstantIsWrittenOutExactly:
    """A constant is the one thing on the page that has to be itself.

    `f"{value:f}"` stops at six decimal places and rounds silently.
    `FarmingStuffs.NextCropChanceDENOM` tests `6942e-8` and the page said
    `t == 0.000069`: not a tidier spelling of the same constant but **a
    different comparison**, which a reader checking the threshold against the
    game would have got wrong.

    The same six-place format put float noise into the other direction:
    `Spelunk.AmberDenominator` returned `1000000000000000042420637374017961984`
    where the game writes `1e36`.
    """

    def test_a_fraction_keeps_every_digit(self) -> None:
        assert plain_number("6942e-8") == "0.00006942"
        assert plain_number("5e-7") == "0.0000005"

    def test_a_large_integer_has_no_float_noise(self) -> None:
        assert plain_number("1e36") == "1" + "0" * 36

    def test_a_large_integer_keeps_its_zeros(self) -> None:
        # Stripping trailing zeros is only safe after a decimal point: this
        # expands to a 22-digit integer, and stripping them leaves `3`.
        assert plain_number("3e21") == "3" + "0" * 21

    def test_the_readable_spellings_are_unchanged(self) -> None:
        # What this function was written for in the first place.
        assert plain_number("2e3") == "2000"
        assert plain_number(".37") == "0.37"
        assert plain_number("-.5") == "-0.5"
        assert plain_number("0x1F") == "0x1F"


def test_the_cache_has_one_name_whichever_the_game_reached_for() -> None:
    # The game reads its scratch cache under `DNSM` and under
    # `DummyNumbersStatManager`. Four rules read it both ways within
    # themselves -- `DungeonStat.HP` sets
    # `cache.DummyNumbersStatManager.PlayerHPmaxDN` and adds
    # `cache.DNSM.DungeonStats.maxHp` two lines later -- and a reader has no
    # way to tell those are one container.
    raw = (
        b'r._customBlock_Demo = function (e, t, i) {'
        b' a.engine.getGameAttribute("DummyNumbersStatManager").h.X = 1;'
        b' return a.engine.getGameAttribute("DNSM").h.X; };'
    )
    tree = parse(raw)
    for definition in find_definitions(tree):
        if definition.name == "_customBlock_Demo":
            rendered = Rewriter(raw).rewrite(definition.body).text
            assert rendered == "cache.DNSM.X = 1\nreturn cache.DNSM.X"
            return
    raise AssertionError("no definition named _customBlock_Demo")


def test_a_map_key_called_h_is_not_mistaken_for_the_accessor() -> None:
    # `.h.` is the Haxe map's backing object and carries no meaning, so it is
    # stripped -- but `HourlyKillsMAP.h.h` is the accessor and then a key the
    # game really stores under that name. Stripping both left
    # `HourlyKillRate.SurvivabilityPCT` subtracting the whole map instead of
    # one number, and no drop check sees it: the attribute the read starts
    # from is still there and only the key went.
    raw = (
        b'r._customBlock_Demo = function (e, t, i) {'
        b' return a.engine.getGameAttribute("DNSM").h.Map.h.h; };'
    )
    tree = parse(raw)
    for definition in find_definitions(tree):
        if definition.name == "_customBlock_Demo":
            rendered = Rewriter(raw).rewrite(definition.body).text
            assert rendered == "return cache.DNSM.Map.h"
            return
    raise AssertionError("no definition named _customBlock_Demo")
