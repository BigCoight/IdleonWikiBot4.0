"""Talent enhancements: the stats each enhancement reaches, by tier, and enhancement text without raw marks.

The text rules are checked on the game's own strings; the grants on every
extracted build that holds the enhancement thresholds.
"""

from __future__ import annotations

from collections.abc import Iterator

import pytest

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import FactMissing
from idleonwikibot.paths import SECTIONS_ROOT
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.talents.talent_enhancement_threshold_facts import (
    TalentEnhancementThresholdFacts,
)
from idleonwikibot.subjects.talents.talent import (
    ENHANCEMENT_MARKS,
    ENHANCEMENT_RULE,
    TALENTS,
    _enhancement,
    _enhancement_marks,
    talent_rows,
)

MARKS = {
    "Lucky Charms": {"mark": "}", "note": "From LUK."},
    "Apocalypse Chow": {"mark": "{", "note": "Super Chows."},
    "Enhancement Eclipse": {"mark": ">", "note": "Your level."},
}


def test_a_clause_ending_in_a_mark_is_dropped_and_its_note_given() -> None:
    said = _enhancement("Lucky Charms", "Lucky Charms also gives you Skill EXP equal to the Class EXP that "
                                        "LUK gives you, which is }%", MARKS)
    assert said == {"enhancement": "Lucky Charms also gives you Skill EXP equal to the Class EXP that "
                                   "LUK gives you.", "enhancementNote": "From LUK."}


def test_a_sentence_holding_only_a_mark_is_dropped() -> None:
    said = _enhancement("Apocalypse Chow", "Each one gives 1.1x cooking spd on all characters. {", MARKS)
    assert said["enhancement"] == "Each one gives 1.1x cooking spd on all characters."


def test_a_text_that_is_only_a_mark_is_left_empty() -> None:
    assert _enhancement("Enhancement Eclipse", ">", MARKS) == {"enhancement": "", "enhancementNote": "Your level."}


def test_a_mark_no_entry_names_is_refused() -> None:
    with pytest.raises(ValueError, match="name it"):
        _enhancement("Green Tube", "Green Tube boosts {", MARKS)


def test_an_entry_whose_text_lost_its_mark_is_refused() -> None:
    with pytest.raises(ValueError, match="no longer holds"):
        _enhancement("Lucky Charms", "Lucky Charms also gives you Skill EXP.", MARKS)


def test_every_marks_entry_names_a_mark_the_screen_fills() -> None:
    entries = _enhancement_marks()
    assert entries
    assert all(one["mark"] in ENHANCEMENT_MARKS and one["note"] for one in entries.values())


def _enhancing_builds() -> Iterator[Source]:
    """Each extracted build that holds the enhancement thresholds."""
    labels = sorted(one.name for one in SECTIONS_ROOT.iterdir() if one.is_dir()) if SECTIONS_ROOT.is_dir() else []
    for label in labels:
        try:
            source = Source.for_version(Version(label, SECTIONS_ROOT))
        except (FileNotFoundError, ValueError):
            continue
        if source.repo(TalentEnhancementThresholdFacts).as_list:
            yield source


@pytest.fixture(scope="module")
def builds() -> list[Source]:
    found = list(_enhancing_builds())
    if not found:
        pytest.skip("no extracted build holds the enhancement thresholds")
    return found


def test_every_enhancement_grant_names_a_talent_the_threshold_fact_holds(builds: list[Source]) -> None:
    for source in builds:
        held = {one.talent for one in source.repo(TalentEnhancementThresholdFacts).as_list}
        # A named stat; the rule's own build (`TalentEnh(-1)`) sits in an unnamed one.
        grants = [grant for stat in source.repo(StatBonusRepo).as_list if stat.name for grant in stat.grants
                  if grant.via == ENHANCEMENT_RULE and grant.repository == TALENTS]
        assert grants
        assert all(grant.via_argument.isdigit() and int(grant.via_argument) in held for grant in grants)


def _talent_rows(builds: list[Source]) -> list[list[dict]]:
    """The talent rows of each build that holds every fact the talent page reads; a build extracted before
    a fact existed is left out, as its page would be."""
    found = []
    for source in builds:
        try:
            found.append(talent_rows(source))
        except FactMissing:
            continue
    if not found:
        pytest.skip("no extracted build holds every fact the talent page reads")
    return found


def test_every_tier_names_an_enhanced_talent_and_no_text_holds_a_mark(builds: list[Source]) -> None:
    for rows in _talent_rows(builds):
        enhanced = {row["name"] for row in rows if "enhancedAt" in row}
        tiers = [feed["tier"] for row in rows for feed in row.get("feeds", []) if "tier" in feed]
        assert tiers
        assert all(tier["talent"] in enhanced and tier["level"] > 0 for tier in tiers)
        assert not [row["name"] for row in rows if any(one in row["enhancement"] for one in ENHANCEMENT_MARKS)]


def test_a_stat_both_bonuses_add_to_lists_bonus_1_first(builds: list[Source]) -> None:
    for rows in _talent_rows(builds):
        for row in rows:
            plain = [(feed["stat"], feed["bonus"]) for feed in row.get("feeds", []) if "tier" not in feed and "bonus" in feed]
            assert plain == sorted(plain)
