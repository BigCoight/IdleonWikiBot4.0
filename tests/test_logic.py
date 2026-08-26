"""Tests for turning the game's compiled logic into readable formulas.

The rewriter must be faithful: it strips engine plumbing, never invents a value,
and prints anything it does not recognise unchanged rather than dropping it.
"""

from __future__ import annotations

import json
from collections.abc import Iterator
from pathlib import Path

import pytest

from idleonwikibot.extract.locate import find_definitions, parse
from idleonwikibot.logic.annotate import Annotator
from idleonwikibot.logic.dispatch import branches_of, find_branch, logic_functions
from idleonwikibot.logic.rewrite import Rewriter
from idleonwikibot.repos.version import Version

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
    """Decision 39: comparisons read the way a person says them, `and`/`or`, `in`."""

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


class TestRewrite:
    def test_custom_block_calls_lose_their_prefix_and_module(self) -> None:
        assert demo("Simple") == 'return 1 + StampBonusOfTypeX("QuestExp") / 100'

    def test_engine_plumbing_is_stripped(self) -> None:
        # asNumber(getGameAttribute("DNSM").h.BoxRewards.h.Spawn)
        # `save.` marks a read of the player's save file rather than a
        # shipped table -- see DATA_CONTAINERS in logic/rewrite.py.
        assert demo("Plumbing") == "return save.DNSM.BoxRewards.Spawn"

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

    def test_the_real_dispatch_shape_still_holds(self) -> None:
        from idleonwikibot.logic.report import Decipherer

        try:
            decipherer = Decipherer("1.19")
        except Exception:  # pragma: no cover - game not installed
            pytest.skip("game bundle not available")
        names = dict(decipherer.names())
        assert names.get("ArbitraryCode", 0) > 10
        assert sum(names.values()) > 500

    def test_a_known_formula_reads_cleanly(self) -> None:
        from idleonwikibot.logic.report import Decipherer

        try:
            decipherer = Decipherer("1.19")
        except Exception:  # pragma: no cover - game not installed
            pytest.skip("game bundle not available")
        result = decipherer.decipher("ArbitraryCode", "QuestEXP")
        assert result.formula == 'return 1 + StampBonus("QuestExp") / 100'

    def test_a_rule_reports_the_inputs_it_reads(self) -> None:
        from idleonwikibot.logic.report import Decipherer

        try:
            decipherer = Decipherer("1.19")
        except Exception:  # pragma: no cover - game not installed
            pytest.skip("game bundle not available")
        # `AtomCollider(e, t, i)`: `t` selects the bonus and indexes the tables.
        result = decipherer.decipher("AtomCollider", "AtomBonuses")
        assert result.params == ["t", "i"]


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
        assert text.strip() == "return save.DNSM.BoxRewards.Spawn"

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
        from idleonwikibot.logic.rewrite_base import plain_number

        assert plain_number("2e3") == "2000"
        assert plain_number("86e3") == "86000"

    def test_small_fractions_stay_readable(self) -> None:
        from idleonwikibot.logic.rewrite_base import plain_number

        assert plain_number("1e-5") == "0.00001"

    def test_ordinary_numbers_are_untouched(self) -> None:
        from idleonwikibot.logic.rewrite_base import plain_number

        assert plain_number("7") == "7"
        assert plain_number("0.5") == "0.5"


class TestSectionIndexAnnotation:
    """Ragged-section entries get named from overrides/section_indexes.toml."""

    @pytest.fixture
    def annotator(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> Iterator[Annotator]:
        import shutil

        from idleonwikibot.repos.overrides import OVERRIDES_DIR, load, placeholder_names

        fake = tmp_path / "overrides"
        fake.mkdir()
        (fake / "section_indexes.toml").write_text(
            '[[entry]]\nsection = "HolesInfo"\nindex = 42\nname = "BellCosts"\n',
            encoding="utf-8",
        )
        for name in ("logic_ids", "placeholders"):
            shutil.copy(OVERRIDES_DIR / f"{name}.toml", fake / f"{name}.toml")
        monkeypatch.setattr("idleonwikibot.repos.overrides.OVERRIDES_DIR", fake)
        load.cache_clear()
        placeholder_names.cache_clear()

        directory = tmp_path / "sections" / "1.19"
        directory.mkdir(parents=True)
        yield Annotator(Version("1.19", tmp_path / "sections"))
        load.cache_clear()
        placeholder_names.cache_clear()

    def test_a_known_entry_is_named(self, annotator: Annotator) -> None:
        assert annotator.annotate_indexes("HolesInfo[42]") == "HolesInfo[42 = BellCosts]"

    def test_an_unknown_entry_is_left_alone(self, annotator: Annotator) -> None:
        assert annotator.annotate_indexes("HolesInfo[99]") == "HolesInfo[99]"

    def test_other_subscripts_are_untouched(self, annotator: Annotator) -> None:
        assert annotator.annotate_indexes("Holes[16]") == "Holes[16]"

    def test_it_runs_as_part_of_annotate(self, annotator: Annotator) -> None:
        assert "BellCosts" in annotator.annotate("CustomLists.HolesInfo[42][0]")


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
