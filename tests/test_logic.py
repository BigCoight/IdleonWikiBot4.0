"""Tests for turning the game's compiled logic into readable formulas.

The rewriter must be faithful: it strips engine plumbing, never invents a value,
and prints anything it does not recognise unchanged rather than dropping it.
"""

from __future__ import annotations

import json
from collections.abc import Iterator
from pathlib import Path

import pytest

from extract.locate import find_definitions, parse
from logic.annotate import Annotator
from logic.dispatch import branches_of, find_branch, logic_functions
from logic.rewrite import Rewriter
from repos.version import Version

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
        assert demo("Choice") == "return if -1 == Dungon() then 5 else 9"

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
        from logic.report import Decipherer

        try:
            decipherer = Decipherer("1.19")
        except Exception:  # pragma: no cover - game not installed
            pytest.skip("game bundle not available")
        names = dict(decipherer.names())
        assert names.get("ArbitraryCode", 0) > 10
        assert sum(names.values()) > 500

    def test_a_known_formula_reads_cleanly(self) -> None:
        from logic.report import Decipherer

        try:
            decipherer = Decipherer("1.19")
        except Exception:  # pragma: no cover - game not installed
            pytest.skip("game bundle not available")
        result = decipherer.decipher("ArbitraryCode", "QuestEXP")
        assert result.formula == 'return 1 + StampBonus("QuestExp") / 100'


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
        from logic.rewrite import plain_number

        assert plain_number("2e3") == "2000"
        assert plain_number("86e3") == "86000"

    def test_small_fractions_stay_readable(self) -> None:
        from logic.rewrite import plain_number

        assert plain_number("1e-5") == "0.00001"

    def test_ordinary_numbers_are_untouched(self) -> None:
        from logic.rewrite import plain_number

        assert plain_number("7") == "7"
        assert plain_number("0.5") == "0.5"


class TestSectionIndexAnnotation:
    """Ragged-section entries get named from overrides/section_indexes.toml."""

    @pytest.fixture
    def annotator(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> Iterator[Annotator]:
        import shutil

        from repos.overrides import OVERRIDES_DIR, load, placeholder_names

        fake = tmp_path / "overrides"
        fake.mkdir()
        (fake / "section_indexes.toml").write_text(
            '[[entry]]\nsection = "HolesInfo"\nindex = 42\nname = "BellCosts"\n',
            encoding="utf-8",
        )
        for name in ("logic_ids", "placeholders"):
            shutil.copy(OVERRIDES_DIR / f"{name}.toml", fake / f"{name}.toml")
        monkeypatch.setattr("repos.overrides.OVERRIDES_DIR", fake)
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
