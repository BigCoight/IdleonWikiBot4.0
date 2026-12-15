"""Comparing two versions: assets, logic and exported data."""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

import pytest

from idleonwikibot.core.diff.assets import diff_assets
from idleonwikibot.core.diff.canonical import normalise, unbracketed
from idleonwikibot.core.diff.changelog.logic_pages import logic_pages
from idleonwikibot.core.diff.data import diff_exports, diff_keyed, diff_repo, load_keyed
from idleonwikibot.core.diff.logic import diff_rules
from idleonwikibot.core.diff.term_edit import TermEdit
from idleonwikibot.core.diff.term_runs import NOT_ISOLATED
from idleonwikibot.core.diff.whole import marked, runs
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.logic.annotate import Annotator
from idleonwikibot.core.logic.rules import RuleRecord, load_rules, write_rules
from idleonwikibot.core.logic.tokens import balanced
from idleonwikibot.models.plumbing.assets.asset_records import AssetRecord
from idleonwikibot.repos._core.overrides import shared_index_names
from idleonwikibot.repos._core.version import Version

# ----------------------------------------------------------------------
# assets
# ----------------------------------------------------------------------


def asset(identifier: str, digest: str | None = None, size: int = 100) -> AssetRecord:
    if digest is None:
        return AssetRecord.from_entry({"id": identifier, "kind": "IMAGE", "bytes": size, "preload": False})
    return AssetRecord(id=identifier, kind="IMAGE", bytes=size, preload=False, hash=digest)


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
    # The changelog's redrawn-art view pulls the actual bytes through
    # BlobStore.read, by digest. render() and describe() never need the hash.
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
    """A rule only reworded between builds must compare equal.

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
    old: dict[str, dict[str, Json]] = {"Alpha": {"cost": 1}, "Gamma": {"cost": 3}}
    new: dict[str, dict[str, Json]] = {"Alpha": {"cost": 1}, "Beta": {"cost": 2}, "Gamma": {"cost": 3}}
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


def test_a_nested_folder_survives_the_key(tmp_path: Path) -> None:
    # Keyed on the stem, `Misc/Equinox/GoneRepo` would arrive as `GoneRepo`
    # under `Equinox`, silently losing `Misc`. A repository no build has today
    # keeps the folder its capture wrote.
    for version in ("1", "2"):
        folder = tmp_path / version / "repo" / "Misc" / "Equinox"
        folder.mkdir(parents=True)
        (folder / "GoneRepo.json").write_text(
            json.dumps({"row": {"n": int(version)}}), encoding="utf-8"
        )

    result = diff_exports("1", "2", tmp_path)
    assert [(r.category, r.name) for r in result.repos] == [("Misc/Equinox", "GoneRepo")]


def test_a_repository_is_compared_under_todays_folder(tmp_path: Path) -> None:
    # A system moved to another area between two captures compares as itself.
    from idleonwikibot.repos._core.places import key_of

    for version, folder in (("1", ("Misc", "Equinox")), ("2", ("World 3", "Equinox"))):
        held = tmp_path / version / "repo" / Path(*folder)
        held.mkdir(parents=True)
        (held / "EquinoxChallengeRepo.json").write_text(
            json.dumps({"row": {"n": int(version)}}), encoding="utf-8"
        )

    result = diff_exports("1", "2", tmp_path)
    assert [f"{r.category}/{r.name}" for r in result.repos] == [key_of("EquinoxChallengeRepo")]
    assert not result.repos[0].only_in


def test_an_archived_export_and_a_live_one_compare_the_same(tmp_path: Path) -> None:
    # `update` archives the merged export and compares against it later, so the
    # two shapes have to reduce to the same keys or every row would look new.
    for version in ("1", "2"):
        folder = tmp_path / version / "repo" / "Worlds" / "6"
        folder.mkdir(parents=True)
        (folder / "JadeEmporiumUpgradeRepo.json").write_text(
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
    # The operator leads, whichever end the term matcher left it on. Which end
    # that is depends on where the run of changed tokens happened to open, not
    # on anything the game did, so the same term would otherwise be written two
    # ways in the same report.
    assert only_change(
        "return 1 + (Spelunk[46].length + (10 * Summoning(30))) / 100",
        "return 1 + (Spelunk[46].length + (Companions(31) + 10 * Summoning(30))) / 100",
    ) == ["added    + Companions(31)"]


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
    from idleonwikibot.core.logic.tokens import _tokens

    assert _tokens("6 == t && x >= 2") == ["6", "==", "t", "&&", "x", ">=", "2"]


def test_a_save_slot_is_not_named_from_a_table_that_shares_its_name(
    newest: Callable[[], Version],
) -> None:
    # `save.Research[12]` is the player's research levels. Entry 12 of the
    # `Research` table is something else entirely, and labelling one with the
    # other would be confidently wrong.
    from idleonwikibot.core.logic.annotate import Annotator

    annotator = Annotator(newest())
    annotator._indexes = {("Research", 12): "SomeTableEntry"}
    assert annotator.annotate_indexes("save.Research[12]") == "save.Research[12]"
    assert (
        annotator.annotate_indexes("CustomLists.Research[12]")
        == "CustomLists.Research[12 = SomeTableEntry]"
    )


# ----------------------------------------------------------------------
# one edit per line, and no broken slices
# ----------------------------------------------------------------------


#: `ArbitraryCode.CrystalSpawn`, exactly as 1.19 and 1.20 deciphered it. A real
#: extracted pair rather than an invented one: what makes this hard is where the
#: token matcher chooses to open and close its runs, and an invented formula
#: aligns differently and stops testing the thing.
CRYSTAL_OLD = (
    'return (5 * Summoning("EventShopOwned", 42, 0) '
    "+ (1 + Talent(1, 26 = CMON OUT CRYSTALS) / 100) "
    "* (1 + (save.DNSM.BoxRewards.CrystalSpawn + Shrine(6 = Crescent Shrine)) / 100) "
    "* (1 + Talent(1, 619 = CRYSTALS 4 DAYYS) / 100) "
    '* (1 + StampBonus("CrySpawn") / 100) '
    "* (1 + CardBonus(14 = +{% Crystal Mob Spawn Chance) / 100)) / 2000"
)

CRYSTAL_NEW = (
    'return (5 * Summoning("EventShopOwned", 42, 0) '
    "+ (1 + Talent(1, 26 = CMON OUT CRYSTALS) / 100) "
    "* (1 + (save.DNSM.BoxRewards.CrystalSpawn + (Shrine(6 = Crescent Shrine) "
    "+ (Companions(171 = Armadillo) "
    "+ CardBonus(14 = +{% Crystal Mob Spawn Chance)))) / 100) "
    "* (1 + Talent(1, 619 = CRYSTALS 4 DAYYS) / 100) "
    '* (1 + StampBonus("CrySpawn") / 100)) / 2000'
)


def test_two_bonuses_arriving_together_are_two_edits() -> None:
    # One line held `Companions(171) + CardBonus(14)` and called both of them
    # added. Only the companion was.
    kinds = [edit.describe().split()[0] for edit in _crystal()]
    assert kinds == ["added", "moved"]


def _crystal() -> list[TermEdit]:
    result = diff_rules({"Fn.R": CRYSTAL_OLD}, {"Fn.R": CRYSTAL_NEW})
    (change,) = result.changed
    assert change.isolated()
    return change.edits()


def test_an_add_and_a_remove_of_the_same_term_is_one_move() -> None:
    # The pair that made this task exist. Verified against the live formula:
    # `CardBonus(14)` is still in the rule after 1.20, inside the shared
    # crystal-spawn pool. Reported as a removal it says the card no longer helps
    # crystal spawn, which is false -- and the same report also called it added.
    (_, move) = _crystal()
    assert move.kind == "moved"
    assert move.read() == (
        "CardBonus 14 (+{% Crystal Mob Spawn Chance), "
        "no longer as a percentage bonus; now additive"
    )


def test_the_games_own_word_for_how_a_bonus_stacks_survives_the_move() -> None:
    # `CompanionDB[171]`'s effect text is `{100%_additive_Crystal_Monster_Spawn
    # _chance`. "Additive" is the game's word and is not to be reworded into
    # something that reads more neatly.
    (added, move) = _crystal()
    assert added.read() == "Companions 171 (Armadillo), additive"
    moved = move.read()
    assert moved is not None and moved.endswith("now additive")


def test_the_genuinely_new_companion_is_still_reported_added() -> None:
    # The move must not swallow the term beside it. Armadillo is new.
    (added, _) = _crystal()
    assert added.kind == "added"
    assert added.maths == "+ Companions(171 = Armadillo)"


def test_a_fragment_whose_brackets_do_not_close_is_not_a_term() -> None:
    assert balanced("* max(1, Comp(9))")
    # The shape this exists for: a slice through the middle of a procedural
    # rule, which closes a bracket it never opened and opens one it never
    # closes.
    assert not balanced('RoyalG("StatueBon", 2, 0) / 100) * (1 +')


def test_a_rule_the_matcher_cut_through_is_read_off_its_line_diff() -> None:
    # This shape falls back to the whole rule without the line diff. The token
    # matcher does cut through it -- a `return` repeating a product gives back
    # `Royal(9) / 100) * (1 +` -- but the *wrapped line* diff lands on the whole
    # factor, and within one line pair the run has one place to go rather than
    # several. `KillPerKill` and `RooCatchFishQTY` are the two real cases, and
    # both were opening their page saying the change could not be isolated.
    result = diff_rules(
        {"Fn.R": "if x:\n    a = 1\nreturn (1 + Comp(4)) * (1 + Other(2))"},
        {"Fn.R": "if x:\n    a = 1\nreturn (1 + Comp(4)) * (1 + Royal(9) / 100) * (1 + Other(2))"},
    )
    (change,) = result.changed
    assert not all(edit.isolated for edit in change.edits())
    assert change.isolated()
    (edit,) = change.readable() or []
    assert edit.kind == "added"
    assert edit.maths == "* (1 + Royal(9) / 100)"
    assert edit.read() == "Royal(9), as a percentage bonus"


def test_a_rule_that_was_rewritten_is_still_shown_whole_and_says_why() -> None:
    # The fallback stays honest. A rule whose body was replaced has no term to
    # name -- the line route finds a removed `return` and an added one, and
    # neither reads as a sentence -- and a rule tuned until nothing falls back
    # is one that will some day summarise a rewrite as a tweak.
    result = diff_rules(
        {"Fn.R": "if x:\n    a = 1\nreturn if save.A[1] < Other(2) then 0.05 else 1"},
        {"Fn.R": 'if x:\n    a = 1\nreturn Fn2("Prefix", 0, 0) * (1 + Other(2) / 100)'},
    )
    (change,) = result.changed
    assert not change.isolated()
    rows = change.marked()
    assert rows[0].text == "if x:"
    assert not any(span.changed for row in rows[:2] for span in row.spans)
    assert any(span.changed for row in rows[2:] for span in row.spans)
    page = logic_pages(result)[0]
    assert page.rules[0].edits == ()
    assert page.rules[0].why == NOT_ISOLATED
    assert page.rules[0].rule == rows


def test_a_rule_shown_whole_prints_no_broken_fragment() -> None:
    result = diff_rules(
        {"Fn.R": "if x:\n    a = 1\nreturn if save.A[1] < Other(2) then 0.05 else 1"},
        {"Fn.R": 'if x:\n    a = 1\nreturn Fn2("Prefix", 0, 0) * (1 + Other(2) / 100)'},
    )
    printed = result.render()
    assert NOT_ISOLATED in printed
    # Every fragment that reaches the page closes its own brackets.
    for line in printed.splitlines():
        if line.strip().startswith(("Added", "Removed", "Moved", "Retuned")):
            assert balanced(line)


def test_a_long_rule_collapses_its_unchanged_runs_and_is_still_whole() -> None:
    # 1,070 rules, median 1 line and 90th percentile 10, so whole display is
    # cheap almost everywhere. Fourteen are over 40 lines and the largest is
    # 200; printing those in full would bury the one line that moved.
    body = "\n".join(f"    step{i} = {i}" for i in range(60))
    rows = marked(f"a = 1\n{body}", f"a = 2\n{body}")
    assert [(one.state, one.text) for one in rows[0].spans if one.changed] == [
        ("changed", "2")
    ]
    (elided,) = [row for row in rows if row.elided]
    assert elided.elided == 57
    # The count of real lines shown plus the count collapsed is the whole rule.
    assert sum(1 for row in rows if not row.elided) + 57 == 61


def test_the_three_buckets_account_for_every_term_change() -> None:
    result = diff_rules(
        {
            "Fn.A": "return 5",
            "Fn.B": "return t = 1",
            "Fn.C": "if x:\n    a = 1\nreturn (1 + Comp(4)) * (1 + Other(2))",
        },
        {
            "Fn.A": "return 5 + CompLV2(2)",
            "Fn.B": "return t = 1 if x else 2",
            "Fn.C": "if x:\n    a = 1\nreturn (1 + Comp(4)) * (1 + Royal(9) / 100) * (1 + Other(2))",
        },
    )
    tally = result.readings()
    assert tally.total == sum(len(change.edits()) for change in result.changed)
    assert tally.whole > 0


def test_a_factor_appended_inside_a_bracket_reads_as_the_one_term_it_is() -> None:
    # Part E's own case. `DamageDealed.Max` appends one factor inside a
    # `max(1, ...)` the top-level wrapping cannot reach, and both 200-character
    # lines were printed whole to show it. 47 changed line pairs across the
    # logic changelog are more than 80% identical.
    before = "cache.DNSM.X = max(1, (1 + Comp(12)) * (1 + 0.5 * Comp(168)))"
    after = "cache.DNSM.X = max(1, (1 + Comp(12)) * (1 + 0.5 * Comp(168)) * (1 + Comp(170)))"
    result = diff_rules({"Fn.R": before}, {"Fn.R": after})
    (change,) = result.changed
    (edit,) = change.readable() or []
    assert edit.kind == "added"
    assert edit.maths == "* (1 + Comp(170))"


def test_the_same_term_added_in_two_places_is_one_finding_that_counts_them() -> None:
    # A conditional bonus is written into both arms of a ternary, so the
    # compiler produces it twice and the two are one event. It has always been
    # collapsed; it never said it had been.
    result = diff_rules(
        {"Fn.R": "return if x then Comp(4) * Other(2) else Comp(4) * Other(2)"},
        {
            "Fn.R": "return if x then Comp(4) * Royal(9) * Other(2)"
            " else Comp(4) * Royal(9) * Other(2)"
        },
    )
    (change,) = result.changed
    (edit,) = change.readable() or []
    assert edit.repeats == 2

    # And the page's own number is counted off the marked rule underneath it,
    # not off `repeats`, so the count and the marks a reader counts are one
    # thing. `read()` no longer carries it: two sources for one number is how
    # `9 times` came to sit above a rule holding three branches.
    assert edit.read() == "Royal(9), multiplicative"
    (line,) = logic_pages(result)[0].rules
    assert [one.places for one in line.edits] == [2]
    assert line.edits[0].said == "Royal(9), multiplicative, in 2 places"


def test_a_count_the_marking_cannot_confirm_is_not_printed() -> None:
    # Where the marked rule decomposes a change differently -- one run
    # covering what the term matcher
    # split into several fragments -- there is no number a reader could check
    # against the marks, so none is printed rather than one taken from the
    # matcher they cannot see.
    result = diff_rules(
        {"Fn.R": "return Comp(4) * Other(2)"},
        {"Fn.R": "return Comp(4) * Royal(9) * Other(2)"},
    )
    (line,) = logic_pages(result)[0].rules
    assert [one.places for one in line.edits] == [1]
    assert line.edits[0].said == "Royal(9), multiplicative"


def test_a_whole_branch_is_reported_with_its_reads_one_to_a_line() -> None:
    # The bar's own example, `DungeonCalc.ArcadeCost`. A whole added price tier
    # carrying three reads and no settled reading for any of them: the branch
    # names itself and the reads go one to a line, rather than a wall.
    tier = (
        'else if t >= 70 then round(max(0.6, 1 - StampBonus("GoldBallz") / 100)'
        " * (20 + (10 * save.ArcadeUpg[floor(t)]"
        " + pow(save.ArcadeUpg[floor(t)], 1.92))))"
    )
    edit = TermEdit("added", after=tier)
    assert edit.isolated
    assert edit.read() == "a branch for `t >= 70`, reading:"
    assert len(edit.beneath) == 3
    # The maths is not printed beside it -- the body is the thing that would be
    # the wall -- so the lines under it are all the reader gets and all they need.
    assert edit.lines()[0].endswith("a branch for `t >= 70`, reading:")
    assert len(edit.lines()) == 4


class TestDroppingABracketLeavesAWordBoundary:
    """`unbracketed` deleted the character, welding its neighbours together.

    `elif (t == 1):` reduced to `elif~ == 1:` while the same branch written
    without the bracket gave `elif ~ == 1:`, so two rules differing by exactly
    one bracket compared unequal -- in the function whose whole purpose is to
    make them compare equal. Substituting a space fails the other
    way, splitting `x):` into `x :`. The brackets are dropped as tokens and the
    line re-rendered, so both spellings reduce to one.
    """

    def test_a_bracketed_condition_matches_the_bare_one(self) -> None:
        assert unbracketed("if (t == 1):") == unbracketed("if t == 1:")

    def test_a_call_does_not_weld_into_one_name(self) -> None:
        # `floor(x)` reducing to `floorx` would collide with a rule that spells
        # `floorx` for real.
        assert "floorx" not in unbracketed("save.A = floor(x)")

    def test_two_different_sums_still_differ(self) -> None:
        # The whole point of the bracket-blind bucket is that it is a *bucket*,
        # not a verdict: these two are different values and must not match.
        assert unbracketed("a = (b + c) * d") == unbracketed("a = b + c * d")


class TestALabelThatNamesSeveralSlots:
    """A ragged-section label is really *the rule that reads this slot*.

    Good evidence when one rule reads one slot: `ArtifactInfo[25]` is read by
    `ArtifactBonus` and reads as what it holds. When one rule reads five --
    `WeeklyBoss.TaskQTY` reads `MapDetails` at 1, 53, 116, 158 and 205 -- the
    same label lands on all five, reads as a name for each, and identifies
    none. 23 names in the corpus are in that position, on 41 reads across 12
    rules. They are dropped from the page and escalated to the report instead,
    which is where a slot nothing names belongs.
    """

    def test_a_label_claiming_one_slot_is_printed(
        self, newest: Callable[[], Version]
    ) -> None:
        annotator = Annotator(newest())
        annotator._indexes = {("Tbl", 3): "OnlyRule"}
        assert (
            annotator.annotate_indexes("CustomLists.Tbl[3]")
            == "CustomLists.Tbl[3 = OnlyRule]"
        )

    def test_a_label_claiming_several_slots_is_not(self, monkeypatch, newest) -> None:  # type: ignore[no-untyped-def]
        monkeypatch.setattr(
            "idleonwikibot.core.logic.annotate.shared_index_names",
            lambda: frozenset({("Tbl", "BusyRule")}),
        )
        annotator = Annotator(newest())
        annotator._indexes = {("Tbl", 3): "BusyRule", ("Tbl", 9): "BusyRule"}
        assert annotator.annotate_indexes("CustomLists.Tbl[3]") == "CustomLists.Tbl[3]"
        assert annotator.annotate_indexes("CustomLists.Tbl[9]") == "CustomLists.Tbl[9]"

    def test_the_corpus_case_is_bare_on_the_page(self) -> None:
        # The five `MapDetails` slots `WeeklyBoss.TaskQTY` reads. A real fact
        # about the shipped overrides, so it fails if one of them ever gets a
        # name of its own -- which is the point of asking the developer.
        assert ("MapDetails", "TaskQTY") in shared_index_names()

    def test_the_names_are_read_from_one_place(self) -> None:
        # The page and the report both ask this function. A label the page
        # prints and the report calls unknown is worse than either alone.
        shared = shared_index_names()
        assert all(isinstance(one, tuple) and len(one) == 2 for one in shared)


def test_the_marking_and_the_term_matcher_agree_on_how_many_places() -> None:
    # The cross-check between the two counts. `repeats` is the term matcher's
    # and the pages print the marking's; they are two
    # decompositions of one change and they agree wherever the marking has a run
    # that is the matcher's fragment. Where they stop agreeing, that is a defect
    # to look at rather than something to find out from a wrong number on a page.
    result = diff_rules(
        {
            "Fn.Twice": "return if x then Comp(4) * Other(2) else Comp(4) * Other(2)",
            "Fn.Thrice": "return A(1) + B(2) + C(3)",
            "Fn.Once": "return Comp(4) * Other(2)",
        },
        {
            "Fn.Twice": "return if x then Comp(4) * Royal(9) * Other(2)"
            " else Comp(4) * Royal(9) * Other(2)",
            "Fn.Thrice": "return A(1) * (1 + R(9)) + B(2) * (1 + R(9))"
            " + C(3) * (1 + R(9))",
            "Fn.Once": "return Comp(4) * Royal(9) * Other(2)",
        },
    )
    for change in result.changed:
        places = change.occurrences()
        for edit in change.readable() or []:
            key = " ".join((edit.after or edit.before).split())
            assert places[key] == edit.repeats, change.name


def test_a_repeat_count_is_as_many_marks_as_the_rule_shows() -> None:
    # The whole point of counting off the marking: the number above the rule and
    # the marks inside it are one computation, so a reader who counts gets the
    # number the page printed.
    result = diff_rules(
        {"Fn.R": "return if x then Comp(4) * Other(2) else Comp(4) * Other(2)"},
        {
            "Fn.R": "return if x then Comp(4) * Royal(9) * Other(2)"
            " else Comp(4) * Royal(9) * Other(2)"
        },
    )
    (change,) = result.changed
    (line,) = logic_pages(result)[0].rules

    assert line.edits[0].places == 2
    assert len(runs(line.rule)) == 2
    assert all(one.text.strip() == "* Royal(9)" for one in runs(line.rule))


def test_bracket_only_runs_are_not_counted_as_changes() -> None:
    # Two builds bracket the same sum differently. The term matcher has always
    # dropped these; counting them in the marking is what made the two disagree
    # on 28 rules of 267 rather than 12.
    from idleonwikibot.core.diff.whole import marked as _marked

    rows = _marked("return (A(1) + B(2)) * C(3)", "return (A(1) + B(2) + D(4)) * C(3)")
    assert [one.text.strip() for one in runs(rows)] == ["+ D(4)"]


def test_a_row_inserted_mid_list_is_one_new_row() -> None:
    old: dict[str, dict[str, Json]] = {str(at): {"index": at, "name": name} for at, name in enumerate(["A", "B", "C"])}
    new: dict[str, dict[str, Json]] = {str(at): {"index": at, "name": name} for at, name in enumerate(["A", "X", "B", "C"])}
    got = diff_repo("R", old, new)
    assert got.added == ["1"] and got.removed == [] and got.changed == []
    assert got.unchanged == 3


def test_a_row_dropped_mid_list_keeps_its_old_position() -> None:
    old: dict[str, dict[str, Json]] = {str(at): {"index": at, "name": name} for at, name in enumerate(["A", "B", "C"])}
    new: dict[str, dict[str, Json]] = {str(at): {"index": at, "name": name} for at, name in enumerate(["A", "C"])}
    got = diff_repo("R", old, new)
    assert got.removed == ["old 1"] and got.added == [] and got.changed == []
    assert got.rows["old 1"] == {"index": 1, "name": "B"}


def test_rows_renamed_in_place_stay_paired() -> None:
    old: dict[str, dict[str, Json]] = {"0": {"index": 0, "name": "GLAZED HAM", "text": "x"}, "1": {"index": 1, "name": "PORK CUBE", "text": "y"}}
    new: dict[str, dict[str, Json]] = {"0": {"index": 0, "name": "GLAZED MEGAFLESH", "text": "x"}, "1": {"index": 1, "name": "PORK MEGAFLESH", "text": "y"}}
    got = diff_repo("R", old, new)
    assert [(one.key, [f.field for f in one.fields]) for one in got.changed] == [("0", ["name"]), ("1", ["name"])]


def test_a_changed_row_after_an_insertion_pairs_with_itself() -> None:
    old: dict[str, dict[str, Json]] = {str(at): {"index": at, "name": n, "cost": c} for at, (n, c) in enumerate([("A", 1), ("B", 2), ("C", 3)])}
    new: dict[str, dict[str, Json]] = {str(at): {"index": at, "name": n, "cost": c} for at, (n, c) in enumerate([("A", 1), ("X", 9), ("B", 5), ("C", 3)])}
    got = diff_repo("R", old, new)
    assert got.added == ["1"]
    assert [(one.key, [(f.field, f.before, f.after) for f in one.fields]) for one in got.changed] == [("2", [("cost", 2, 5)])]


def test_a_table_keyed_by_name_is_compared_by_key() -> None:
    got = diff_repo("R", {"a": {"v": 1}, "b": {"v": 2}}, {"b": {"v": 2}, "a": {"v": 3}})
    assert [one.key for one in got.changed] == ["a"] and got.unchanged == 1


# ----------------------------------------------------------------------
# the structural route: rules compared by expression tree
# ----------------------------------------------------------------------


def _readings(before: str, after: str, others: dict[str, str] | None = None) -> list[str]:
    """Each reading of the one changed rule `Fn.R`, every edit read as prose."""
    old = {"Fn.R": before, **(others or {})}
    new = {"Fn.R": after, **(others or {})}
    (change,) = [one for one in diff_rules(old, new).changed if one.name == "Fn.R"]
    edits = change.readable()
    assert edits is not None, "shown whole"
    said = [edit.read() for edit in edits]
    assert all(said), said
    return [one for one in said if one]


def test_a_case_split_out_of_an_or_chain_is_named_by_its_condition() -> None:
    chain = "if t == 0:\n    return 5\nelif {}:\n    return 100\nelse:\n    return 0"
    (said,) = _readings(
        chain.format("t == 1 or t == 2 or t == 3"),
        chain.format("t == 1:\n    return 100\nelif t == 2:\n    return 300\nelif t == 3"),
    )
    assert "`t == 2`" in said and "100" in said and "300" in said
    assert "t == 1" not in said and "t == 3" not in said


def test_a_new_gate_around_a_whole_rule_is_read_as_one() -> None:
    body = "if t == 0 then max(1, Other(1) * 3) else max(1, Other(1) * 2)"
    (said,) = _readings(f"return {body}", f'return if Fn("Unlock", 13, 0) == 1 then {body} else 1')
    assert "gate" in said and 'Fn("Unlock", 13, 0) == 1' in said and "`1`" in said


def test_a_term_at_the_tail_of_a_nested_sum_is_one_addition() -> None:
    # Every closing bracket after the new term moves; the token route reports
    # the brackets, the tree reports the term.
    nested = "return floor(A(0) + (B(1) + (C(2) + {})) + floor(A(0) / 10))"
    (said,) = _readings(nested.format("D(3)"), nested.format("(D(3) + New(4))"))
    assert "New(4)" in said and "additive" in said


def test_several_edits_in_one_product_are_each_listed() -> None:
    old = "return (1 + A(1) / 100) * (1 + K(5) / 100) * max(1, (1 + 0.15 * C(54)))"
    new = ("return (1 + A(1) / 100) * max(1, min(15, 1 + E(108) / 100)) * max(1, K(5))"
           " * max(1, (1 + 0.5 * C(54)))")
    said = _readings(old, new)
    assert len(said) == 3
    assert any("E(108)" in one and "x15" in one for one in said)
    assert any("K(5)" in one and "no longer" in one for one in said)
    assert any("0.15" in one and "0.5" in one and "buff" in one for one in said)


def test_a_call_to_a_rule_new_in_the_patch_is_read_once_beside_it() -> None:
    old = "bonus_value = max(0, B(1))\nif t > 2:\n    return bonus_value\nelse:\n    return entry"
    new = ('bonus_value = Fn("Most", t, 0) + max(0, B(1))\nif t > 2:\n    return bonus_value\n'
           'else:\n    return round(entry + Fn("Most", t, 0))')
    result = diff_rules({"Fn.R": old}, {"Fn.R": new, "Fn.Most": "return 25 * B(2)"})
    edits = result.changed[0].readable()
    assert edits is not None
    said = [edit.read() or "" for edit in edits]
    assert sum("is new in this patch" in one for one in said) == 1
    assert any("`bonus_value`" in one for one in said) and any("the fallback" in one for one in said)
    assert any("`round`" in one for one in said)


def test_a_retuned_constant_on_a_switch_reads_as_its_factor() -> None:
    switch = {"Br.Cruc": "return if arena > i then 1 else 0"}
    term = 'return Base(0) * (1 + {} * Br("Cruc", "0", 15 = 1.20X CLASS EXP, 0))'
    (said,) = _readings(term.format("20"), term.format("0.2"), switch)
    assert "×21" in said and "×1.2" in said and "a nerf" in said
    assert "1.20X CLASS EXP" in said and "now matches" in said


def test_a_larger_cost_is_a_nerf() -> None:
    old, new = "return 1 + 0.1 * Lv(1)", "return 1 + 0.2 * Lv(1)"
    result = diff_rules({"Fn.UpgCost": old}, {"Fn.UpgCost": new})
    (edit,) = result.changed[0].readable() or []
    assert "a nerf" in (edit.read() or "")
    result = diff_rules({"Fn.Bonus": old}, {"Fn.Bonus": new})
    (edit,) = result.changed[0].readable() or []
    assert "a buff" in (edit.read() or "")


def test_a_name_the_annotator_learned_is_not_a_change() -> None:
    from idleonwikibot.core.diff.structure.edits import edits as structure_edits

    assert structure_edits(
        "return CustomLists.Research[52][t]", "return CustomLists.Research[52 = Texts][t]"
    ) == []


def test_every_crucible_bonus_is_named_from_its_own_row(newest: Callable[[], Version]) -> None:
    from idleonwikibot.repos.world_4.breeding.pet_arena.breeding_arena_bonus_repo import (
        BreedingArenaBonusRepo,
    )

    version = newest()
    rows = [row for row in BreedingArenaBonusRepo.load(version).as_list if row.crucible]
    if not rows:
        pytest.skip("this build has no Crucible bonuses")
    annotator = Annotator(version)
    for index, row in enumerate(rows):
        named = annotator.annotate(f'Breeding("PetArenaCrucBonus", "0", {index}, 0)')
        assert f"{index} = " in named
        assert named.split(" = ", 1)[1].split(",")[0].split()[0] in row.description
