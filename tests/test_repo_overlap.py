"""The overlap report sorts a pair on what its key is, not on how many it shares.

Everything here defends one line: a positional key is not evidence. Two tables
of the same length share every key, and a report that read that as a shared
subject would propose merging the arena's wave bonuses into the rift's tasks.
"""

from __future__ import annotations

import pytest

from idleonwikibot.core.tools.reports import repo_overlap
from idleonwikibot.core.tools.reports.repo_overlap import classify, shared_sections
from idleonwikibot.core.tools.reports.repo_overlap_kinds import (
    Kind,
    Overlap,
    SharedSection,
    positional,
)
from idleonwikibot.repos._core.overrides import shared_identities


def test_a_key_of_only_digits_is_a_position() -> None:
    assert positional({"0", "1", "2"})
    assert positional({"-1", "12"})


def test_a_key_the_game_names_is_not_a_position() -> None:
    assert not positional({"Copper_Ore", "Bandit_Bob"})
    # One name among positions is enough. A repository keyed mostly by number
    # still identifies its rows if any of them carry a name.
    assert not positional({"0", "1", "Pet0"})


def test_an_empty_repository_is_not_treated_as_positional() -> None:
    # `all()` over nothing is true, which would file every empty repository as
    # keyed by position and pair it with every other.
    assert not positional(set())


def test_identical_named_keys_are_one_identity() -> None:
    keys = {"A": {"Copper_Ore", "Iron_Ore"}, "B": {"Copper_Ore", "Iron_Ore"}}
    kind, subject = classify("A", "B", keys, {"A": set(), "B": set()})
    assert kind is Kind.IDENTITY
    assert subject == ""


def test_identical_positional_keys_are_a_coincidence() -> None:
    # The whole point. `BellBonusRepo` and `TaskUnlockRepo` both hold seven
    # rows and have nothing to do with each other; reading equal length as a
    # shared subject is how the wrong answer gets in.
    keys = {"A": {"0", "1", "2"}, "B": {"0", "1", "2"}}
    kind, _ = classify("A", "B", keys, {"A": set(), "B": set()})
    assert kind is Kind.COINCIDENCE


def test_a_positional_pair_is_an_identity_only_when_it_is_written_down() -> None:
    keys = {
        "MapPortalRepo": {"0", "1", "2"},
        "MapSceneRepo": {"0", "1", "2"},
    }
    kind, subject = classify(
        "MapPortalRepo",
        "MapSceneRepo",
        keys,
        {"MapPortalRepo": set(), "MapSceneRepo": set()},
    )
    assert kind is Kind.IDENTITY
    assert subject == "the map"


def test_named_keys_that_are_not_identical_are_a_subset() -> None:
    keys = {"A": {"Copper_Ore"}, "B": {"Copper_Ore", "Iron_Ore"}}
    kind, _ = classify("A", "B", keys, {"A": set(), "B": set()})
    assert kind is Kind.SUBSET


def test_positional_keys_over_one_section_are_shared_input() -> None:
    keys = {"A": {"0", "1"}, "B": {"0", "1", "2"}}
    sections = {"A": {"Owlz"}, "B": {"Owlz"}}
    kind, _ = classify("A", "B", keys, sections)
    assert kind is Kind.SHARED_INPUT


def test_a_shared_section_is_reported_with_the_keys_it_does_not_buy() -> None:
    # 17 of the 18 real ones share no key at all, and the count is the finding:
    # dropping it would leave shared input reading like shared identity.
    keys = {"A": {"0", "1"}, "B": {"9"}}
    found = shared_sections(keys, {"A": {"Owlz"}, "B": {"Owlz"}})
    assert found == [SharedSection("Owlz", ("A", "B"), 0)]


def test_a_section_only_one_repository_reads_is_not_a_shared_input() -> None:
    keys = {"A": {"0"}, "B": {"0"}}
    assert shared_sections(keys, {"A": {"Owlz"}, "B": {"RiftStuff"}}) == []


def test_containment_is_measured_against_the_smaller_repository() -> None:
    # Against the larger, a nine-row table wholly inside a 680-row one would
    # score 1%, and every real subset would fall under the threshold.
    one = Overlap("A", "B", smaller_rows=9, larger_rows=680, shared=9, kind=Kind.SUBSET)
    assert one.containment == pytest.approx(1.0)
    assert not one.identical


def test_the_shipped_identities_each_name_a_subject_and_its_evidence() -> None:
    # `shared_identities` raises on an entry missing either, so loading the real
    # file at all is most of what this checks.
    established = shared_identities()
    assert established
    for pair, (subject, evidence) in established.items():
        assert len(pair) == 2
        assert subject and evidence


def test_every_pair_falls_into_exactly_one_of_the_four_kinds() -> None:
    # A pair that matched no branch would be dropped from the report silently,
    # and a reader counting the four kinds would still get the right total.
    named = {"Copper_Ore", "Iron_Ore"}
    positions = {"0", "1"}
    seen = set()
    for left in (named, positions):
        for right in (named, {*named, "Gold_Ore"}, positions, {*positions, "2"}):
            for held in (set[str](), {"Owlz"}):
                kind, _ = classify(
                    "A", "B", {"A": left, "B": right}, {"A": held, "B": held}
                )
                seen.add(kind)
    assert seen <= set(Kind)
    assert len(seen) == 4


def test_the_report_names_the_module_that_writes_it() -> None:
    # `reports/README.md` is the index of which tool owns which file, and a
    # report whose writer nobody records is a report nobody dares regenerate.
    index = (repo_overlap.REPORT.parent / "README.md").read_text(encoding="utf-8")
    assert f"`{repo_overlap.REPORT.name}`" in index
    assert "`core.tools.reports.repo_overlap`" in index


def test_a_name_that_is_a_number_identifies_nothing() -> None:
    # The second sweep has to refuse numbers for the same reason the first
    # does. Without it, `id` fields make every short repository a subset of
    # every long one and the report fills with positions again.
    assert repo_overlap.named(3) == ""
    assert repo_overlap.named("12") == ""
    assert repo_overlap.named("-1.5") == ""


def test_a_name_is_levelled_across_the_spellings_the_game_uses() -> None:
    # One talent is `FIST_OF_RAGE` in the talent list and `FIST OF RAGE` where
    # the moves are keyed. Comparing raw, 13 of the game's 93 moves match a
    # talent instead of 92 -- which reads as a correct join over a smaller game.
    assert repo_overlap.named("FIST_OF_RAGE") == repo_overlap.named("fist of rage")


def test_a_pair_already_visible_on_keys_is_not_reported_twice() -> None:
    # Otherwise one finding reads as two, and the counts stop adding up.
    keys = {"A": {"COPPER"}, "B": {"COPPER"}}
    identities = {"A": {"COPPER"}, "B": {"COPPER"}}
    assert repo_overlap.by_name_only(keys, identities) == []


def test_a_pair_keyed_differently_is_reported() -> None:
    # The talent case in miniature: no key in common, every subject in common.
    keys = {"A": {"0"}, "B": {"FIST OF RAGE"}}
    identities = {"A": {"FIST OF RAGE"}, "B": {"FIST OF RAGE"}}
    (found,) = repo_overlap.by_name_only(keys, identities)
    assert {found.smaller, found.larger} == {"A", "B"}


def test_an_embedded_pair_is_not_filed_as_a_subset() -> None:
    # The label matters more than the count here. On keys alone `AnvilRecipeRepo`
    # inside `ItemRepo` is a subset, and a subset says cross-reference and do
    # not join -- when the join is already done and the parent is there.
    keys = {"AnvilRecipeRepo": {"Copper"}, "ItemRepo": {"Copper", "Iron"}}
    sections = {"AnvilRecipeRepo": set[str](), "ItemRepo": set[str]()}
    plain, _ = classify("AnvilRecipeRepo", "ItemRepo", keys, sections)
    assert plain is Kind.SUBSET
    inside = frozenset({frozenset({"AnvilRecipeRepo", "ItemRepo"})})
    kind, _ = classify("AnvilRecipeRepo", "ItemRepo", keys, sections, inside)
    assert kind is Kind.EMBEDDED


def test_being_embedded_outranks_every_other_reading_of_a_pair() -> None:
    # Including identical keys. `TalentDetailRepo` and `TalentRepo` hold the
    # same 680 keys and one carries the other, and the second fact is the
    # useful one.
    keys = {"A": {"Copper"}, "B": {"Copper"}}
    inside = frozenset({frozenset({"A", "B"})})
    kind, _ = classify("A", "B", keys, {"A": set(), "B": set()}, inside)
    assert kind is Kind.EMBEDDED


def test_what_a_reader_loses_is_counted_from_the_rows_not_reached() -> None:
    # The number that decides whether the carried repository still needs
    # publishing. `TalentRepo` carries 92 of `ActiveTalentRepo`'s 93, and the
    # 93rd is why that file stays.
    from idleonwikibot.core.tools.reports.repo_overlap_kinds import Embedded

    whole = Embedded("EnemyRepo", "navigation", "EnemyNavRepo", carried=146, rows=146)
    assert whole.unreached == 0
    partial = Embedded("TalentRepo", "active", "ActiveTalentRepo", carried=92, rows=93)
    assert partial.unreached == 1
    # Never negative: several item rows can carry one trap box, so a field can
    # hold more values than the repository has rows.
    many = Embedded("SpecificItemRepo", "trapBox", "TrappingTrapBoxRepo", carried=11, rows=7)
    assert many.unreached == 0
