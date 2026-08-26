"""Comparing two versions: assets, logic and exported data."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from idleonwikibot.diff.assets import diff_assets
from idleonwikibot.diff.canonical import normalise, unbracketed
from idleonwikibot.diff.data import diff_exports, diff_keyed, diff_repo, load_keyed
from idleonwikibot.diff.logic import diff_rules
from idleonwikibot.logic.rules import RuleRecord, load_rules, write_rules

# ----------------------------------------------------------------------
# assets
# ----------------------------------------------------------------------


def asset(identifier: str, digest: str | None = None, size: int = 100) -> dict[str, object]:
    record: dict[str, object] = {"id": identifier, "kind": "IMAGE", "bytes": size}
    if digest is not None:
        record["hash"] = digest
    return record


def test_redrawn_art_is_found_by_content_not_by_size() -> None:
    # The whole point: an icon repainted at the same size is invisible to a
    # filename or size comparison.
    old = [asset("assets/data/Ccards1.png", "aaaa")]
    new = [asset("assets/data/Ccards1.png", "bbbb")]
    result = diff_assets(old, new)
    assert [c.id for c in result.redrawn] == ["assets/data/Ccards1.png"]
    assert result.unchanged == 0


def test_identical_art_is_not_reported() -> None:
    both = [asset("assets/data/Ccards1.png", "aaaa")]
    result = diff_assets(both, list(both))
    assert not result.needs_attention
    assert result.unchanged == 1


def test_added_and_removed() -> None:
    result = diff_assets(
        [asset("a.png", "1"), asset("b.png", "2")],
        [asset("b.png", "2"), asset("c.png", "3")],
    )
    assert [c.id for c in result.added] == ["c.png"]
    assert [c.id for c in result.removed] == ["a.png"]
    assert result.unchanged == 1


def test_names_are_used_where_the_catalogue_has_one() -> None:
    result = diff_assets(
        [asset("assets/data/2CardsA0.png", "aaaa")],
        [asset("assets/data/2CardsA0.png", "bbbb")],
        names={"assets/data/2CardsA0.png": "Green Mushroom"},
    )
    assert "Green Mushroom" in result.redrawn[0].describe()


def test_redrawn_art_keeps_both_hashes_for_the_app_to_fetch_by() -> None:
    # Task 07's changelog view pulls the actual bytes through BlobStore.read, by
    # digest -- render()/describe() never needed the hash, but the app does.
    result = diff_assets(
        [asset("a.png", "aaaa")], [asset("a.png", "bbbb")]
    )
    assert result.redrawn[0].old_hash == "aaaa"
    assert result.redrawn[0].new_hash == "bbbb"


def test_without_hashes_only_a_size_change_can_be_seen() -> None:
    # Old versions were extracted before hashes existed, and their bundles
    # cannot be re-fetched -- so this path has to stay honest rather than
    # claiming nothing changed.
    result = diff_assets([asset("a.png", size=10)], [asset("a.png", size=20)])
    assert not result.hashed
    assert [c.id for c in result.resized] == ["a.png"]
    assert not result.redrawn
    assert "no content hashes" in result.render()


# ----------------------------------------------------------------------
# logic
# ----------------------------------------------------------------------


def test_compiler_renames_are_not_reported_as_changes() -> None:
    # `R` in one build is `S` in the next, and nothing about the game moved.
    old = {"Fn.Rule": "o = u.deepCopyMap(R.get())"}
    new = {"Fn.Rule": "o = u.deepCopyMap(S.get())"}
    result = diff_rules(old, new)
    assert not result.changed
    assert result.unchanged == 1


def test_a_real_change_survives_the_masking() -> None:
    old = {"Fn.Rule": "return min(2000000000, Cap * 2)"}
    new = {"Fn.Rule": "return min(2000000000, Cap * 3)"}
    result = diff_rules(old, new)
    assert [c.name for c in result.changed] == ["Fn.Rule"]
    assert "-return" in result.changed[0].unified()


def test_bracketing_is_kept_apart_rather_than_ignored() -> None:
    # Two builds bracket the same sum differently. That is not a change worth
    # reporting -- but it is not provably nothing either, so it gets its own
    # bucket instead of being counted as unchanged.
    old = {"Fn.Rule": "return ((1 + Alpha) * Beta)"}
    new = {"Fn.Rule": "return (1 + Alpha) * Beta"}
    result = diff_rules(old, new)
    assert not result.changed
    assert [c.name for c in result.rebracketed] == ["Fn.Rule"]
    assert result.unchanged == 0


def test_new_and_removed_rules() -> None:
    result = diff_rules({"Fn.A": "x"}, {"Fn.A": "x", "Fn.B": "y"})
    assert result.added == ["Fn.B"]
    assert not result.added_functions


def test_a_wholly_new_function_is_reported_once_and_with_its_size() -> None:
    # Without the size the arithmetic cannot close. `1.19 -> 1.20` added 73 rules
    # and reported `NEW functions (1)` and `NEW rules (10)`, which reads as "this
    # patch added ten rules"; the 63 inside the new function were nowhere.
    result = diff_rules({"Fn.A": "x"}, {"Fn.A": "x", "New.B": "y", "New.C": "z"})
    assert [(f.name, f.rules) for f in result.added_functions] == [("New", 2)]
    assert result.added == []


def test_a_removed_function_carries_its_size_too() -> None:
    # Counted from the old side, which is the only one that still has the rules.
    result = diff_rules({"Fn.A": "x", "Old.B": "y", "Old.C": "z"}, {"Fn.A": "x"})
    assert [(f.name, f.rules) for f in result.removed_functions] == [("Old", 2)]
    assert result.removed == []


def test_the_new_function_and_new_rule_counts_add_up() -> None:
    old = {"Fn.A": "x"}
    new = {"Fn.A": "x", "Fn.B": "b", "New.C": "c", "New.D": "d"}
    result = diff_rules(old, new)
    report = result.render()
    assert "New  (2 rules)" in report
    assert "NEW rules (1)  -- in functions that already existed" in report
    added = sum(f.rules for f in result.added_functions) + len(result.added)
    assert added == len(set(new) - set(old)) == 3


def test_the_qualifier_is_left_off_when_no_function_is_new() -> None:
    # With nothing to confuse the new rules with, the clarification is noise.
    report = diff_rules({"Fn.A": "x"}, {"Fn.A": "x", "Fn.B": "y"}).render()
    assert "NEW rules (1)\n" in report


def test_normalise_leaves_real_names_alone() -> None:
    assert normalise("AnvilPA[floor(x)]") == "AnvilPA[floor(~)]"
    assert unbracketed("a * (b + c)") == "~ * ~ + ~"


class TestNotationCanonicalisation:
    """Decision 40: a rule only reworded between builds must compare equal.

    The rewriter's notation changes -- flipping `9 > i` to `i < 9`, `&&` to `and`,
    `indexOf` to `in` -- would otherwise report a version captured before the
    reformat as wholly changed against one captured after. The diff canonicalises
    both sides so the wording cannot masquerade as a game change.
    """

    def unchanged(self, old: str, new: str) -> bool:
        result = diff_rules({"F.R": old}, {"F.R": new})
        return not result.changed and not result.rebracketed

    def test_yoda_and_natural_comparisons_are_equal(self) -> None:
        assert self.unchanged("return 9 > i", "return i < 9")

    def test_the_inclusive_operators_canonicalise(self) -> None:
        assert self.unchanged("return 5 <= x", "return x >= 5")
        assert self.unchanged("return 5 >= x", "return x <= 5")

    def test_operator_words_and_symbols_are_equal(self) -> None:
        assert self.unchanged("return a && b", "return a and b")
        assert self.unchanged("return a || b", "return a or b")

    def test_an_index_search_equals_its_membership(self) -> None:
        assert self.unchanged('return -1 != Str.indexOf("T")', 'return "T" in Str')
        assert self.unchanged('return -1 == Str.indexOf("T")', 'return "T" not in Str')

    def test_a_literal_inside_arithmetic_is_not_reordered(self) -> None:
        # `x % 2 == 1` and `x % 1 == 2` are different claims. Canonicalisation must
        # not collapse them by mistaking the `2` for the whole left operand.
        result = diff_rules({"F.R": "return x % 2 == 1"}, {"F.R": "return x % 1 == 2"})
        assert [c.name for c in result.changed] == ["F.R"]

    def test_a_real_retune_still_shows_through_the_flip(self) -> None:
        # The flip reorders operands; it must not hide a changed bound.
        result = diff_rules({"F.R": "return 9 > i"}, {"F.R": "return 8 > i"})
        assert [c.name for c in result.changed] == ["F.R"]


def test_saved_rules_round_trip(tmp_path: Path) -> None:
    record = RuleRecord(formula="body", calls=["Ceil"], state=["DNSM"], params=["t"])
    write_rules({"Fn.Rule": record}, tmp_path)
    root = tmp_path.parent / "root"
    (root / "9.9" / "logic").mkdir(parents=True)
    (root / "9.9" / "logic" / "_rules.json").write_text(
        (tmp_path / "_rules.json").read_text(encoding="utf-8"), encoding="utf-8"
    )
    assert load_rules("9.9", root) == {"Fn.Rule": record}


def test_a_bare_string_rule_reads_back_as_a_body_only_record(tmp_path: Path) -> None:
    # The archive's own 1.18 and 1.19 were captured before RuleRecord existed --
    # a capture keyed on this flat, older shape must not fail to load.
    logic = tmp_path / "9.9" / "logic"
    logic.mkdir(parents=True)
    (logic / "_rules.json").write_text('{"Fn.Rule": "body"}', encoding="utf-8")
    assert load_rules("9.9", tmp_path) == {"Fn.Rule": RuleRecord(formula="body")}


def test_missing_saved_rules_says_how_to_produce_them(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError, match="--markdown"):
        load_rules("9.9", tmp_path)


# ----------------------------------------------------------------------
# exported data
# ----------------------------------------------------------------------


def test_rows_are_matched_by_key_not_position() -> None:
    # The game inserts rows mid-array. Matching positionally would call every
    # later row changed, which buries the one that really is.
    old = {"Alpha": {"cost": 1}, "Gamma": {"cost": 3}}
    new = {"Alpha": {"cost": 1}, "Beta": {"cost": 2}, "Gamma": {"cost": 3}}
    result = diff_repo("R", old, new)
    assert result.added == ["Beta"]
    assert not result.changed
    assert result.unchanged == 2


def test_field_level_changes_are_named() -> None:
    result = diff_repo("R", {"A": {"hp": 1, "exp": 5}}, {"A": {"hp": 2, "exp": 5}})
    (row,) = result.changed
    assert [c.field for c in row.fields] == ["hp"]
    assert row.fields[0].describe() == "hp: 1 -> 2"


def test_repository_present_in_only_one_version(tmp_path: Path) -> None:
    versions: tuple[tuple[str, dict[str, dict[str, object]]], ...] = (
        ("1", {"Old": {}}),
        ("2", {"New": {}}),
    )
    for version, repos in versions:
        folder = tmp_path / version / "repo" / "Misc"
        folder.mkdir(parents=True)
        for name, body in repos.items():
            (folder / f"{name}.json").write_text(json.dumps(body), encoding="utf-8")

    result = diff_exports("1", "2", tmp_path)
    only = {repo.name: repo.only_in for repo in result.repos if repo.only_in}
    assert only == {"Old": "1", "New": "2"}


def test_a_nested_category_survives_the_key(tmp_path: Path) -> None:
    # Keyed on the stem, `Misc/Equinox/DreamChallengeRepo` arrived as
    # `DreamChallengeRepo` with a category of `Equinox`, silently losing `Misc`.
    # The archive stores these keys, so the loss would have been baked in.
    for version in ("1", "2"):
        folder = tmp_path / version / "repo" / "Misc" / "Equinox"
        folder.mkdir(parents=True)
        (folder / "DreamChallengeRepo.json").write_text(
            json.dumps({"row": {"n": int(version)}}), encoding="utf-8"
        )

    result = diff_exports("1", "2", tmp_path)
    assert [(r.category, r.name) for r in result.repos] == [
        ("Misc/Equinox", "DreamChallengeRepo")
    ]


def test_an_archived_export_and_a_live_one_compare_the_same(tmp_path: Path) -> None:
    # `update` archives the merged export and compares against it later, so the
    # two shapes have to reduce to the same keys or every row would look new.
    for version in ("1", "2"):
        folder = tmp_path / version / "repo" / "Worlds" / "6"
        folder.mkdir(parents=True)
        (folder / "JadeUpgradeRepo.json").write_text(
            json.dumps({"row": {"cost": int(version)}}), encoding="utf-8"
        )

    live = diff_exports("1", "2", tmp_path)
    merged = diff_keyed(
        load_keyed("1", tmp_path), load_keyed("2", tmp_path), "1", "2"
    )
    assert live.render() == merged.render()


def test_missing_export_says_how_to_produce_it(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError, match="idleonwikibot export"):
        diff_exports("1", "2", tmp_path)


# ----------------------------------------------------------------------
# term-level edits
# ----------------------------------------------------------------------


def only_change(old: str, new: str) -> list[str]:
    result = diff_rules({"Fn.Rule": old}, {"Fn.Rule": new})
    assert len(result.changed) == 1, result
    return [e.describe() for e in result.changed[0].edits()]


def test_an_added_term_is_named_rather_than_the_whole_formula() -> None:
    assert only_change(
        "return 1 + (Spelunk[46].length + (10 * Summoning(30))) / 100",
        "return 1 + (Spelunk[46].length + (Companions(31) + 10 * Summoning(30))) / 100",
    ) == ["added    Companions(31) +"]


def test_a_retuned_constant_is_reported_as_a_value() -> None:
    assert only_change(
        'return min(2 * CardLv("w7b4"), 10)',
        'return min(2 * CardLv("w7b4"), 15)',
    ) == ["retuned  10  ->  15"]


def test_a_changed_string_is_reported_as_a_value() -> None:
    assert only_change('return "Poppy"', 'return "Bin_Goosey"') == [
        'retuned  "Poppy"  ->  "Bin_Goosey"'
    ]


def test_brackets_alone_produce_no_edits() -> None:
    # These land in the rebracketed bucket, so `changed` is empty and there is
    # nothing to describe.
    result = diff_rules({"Fn.R": "return ((1 + A) * B)"}, {"Fn.R": "return (1 + A) * B"})
    assert not result.changed
    assert len(result.rebracketed) == 1


def test_a_fragment_closes_the_brackets_it_opens() -> None:
    (edit,) = only_change(
        "return max(0.1, 1 - Cost / 100)",
        "return max(0.1, 1 - Cost / 100) * max(0.2, 1 - Companions(57) / 100)",
    )
    assert edit == "added    * max(0.2, 1 - Companions(57) / 100)"


def test_calls_and_subscripts_keep_their_spacing() -> None:
    (edit,) = only_change("return Alpha", "return Alpha + Options[607]")
    assert edit == "added    + Options[607]"


def test_the_same_edit_in_two_branches_is_reported_once() -> None:
    (edit,) = only_change(
        "return if Cond then Alpha else Alpha",
        "return if Cond then Alpha + Beta else Alpha + Beta",
    )
    assert edit == "added    + Beta"


def test_two_character_operators_are_one_token() -> None:
    from idleonwikibot.diff.tokens import _tokens

    assert _tokens("6 == t && x >= 2") == ["6", "==", "t", "&&", "x", ">=", "2"]


def test_a_save_slot_is_not_named_from_a_table_that_shares_its_name() -> None:
    # `save.Research[12]` is the player's research levels. Entry 12 of the
    # `Research` table is something else entirely, and labelling one with the
    # other would be confidently wrong.
    from idleonwikibot.logic.annotate import Annotator
    from idleonwikibot.repos.version import Version

    annotator = Annotator(Version("1.19", strict=False))
    annotator._indexes = {("Research", 12): "SomeTableEntry"}
    assert annotator.annotate_indexes("save.Research[12]") == "save.Research[12]"
    assert (
        annotator.annotate_indexes("CustomLists.Research[12]")
        == "CustomLists.Research[12 = SomeTableEntry]"
    )
