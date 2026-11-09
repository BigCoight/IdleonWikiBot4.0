"""Rules whose code changed on build 1.23, read from that build's extract.

Each is a fact or a repository that read nothing, or too little, until its
reader followed the new code: the Tiny Cog roll, the Clamworks names, the
research grid, the Coral Kid, the endless arena and the three rules that gained
a Menagerie unlock.
"""

from __future__ import annotations

import pytest

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.world_7.the_clamworks.clamworks_names import CLAMWORKS_NAMES
from idleonwikibot.models.world_3.construction.tiny_cog_roll import TinyCogRoll
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos.world_1.statues.statue_flair_repo import StatueFlairRepo
from idleonwikibot.repos.world_3.construction.tiny_cog_roll_facts import TinyCogRollFacts
from idleonwikibot.repos.world_4.breeding.breeding_infinite_territory_repo import (
    BreedingInfiniteTerritoryRepo,
)
from idleonwikibot.repos.world_4.cooking.cooking_meal_level_cost_repo import (
    CookingMealLevelCostRepo,
)
from idleonwikibot.repos.world_5.sailing.sailing_ship_frame_facts import (
    SailingShipFrameFacts,
)
from idleonwikibot.repos.world_7.coral_reef.coral_rules_facts import CoralRulesFacts
from idleonwikibot.repos.world_7.research.research_grid_fills_facts import (
    ResearchGridFillsFacts,
)
from idleonwikibot.repos.world_7.the_clamworks.clamworks_upgrade_repo import (
    ClamworksUpgradeRepo,
)


def rows(cut_source: Source, repository: type[Repository]) -> list:  # type: ignore[type-arg]
    return list(cut_source.repo(repository).as_list)


def test_the_tiny_cog_loop_limit_is_nine_plus_a_menagerie_unlock(cut_source: Source) -> None:
    roll = cut_source.repo(TinyCogRollFacts).row()
    assert roll is not None
    assert (roll.climbs, roll.climb_unlock, roll.tier_cap) == (9, 21, 10)
    assert len(roll.tier_chances()) == 11


def test_the_unlock_adds_a_climb_and_every_chance_sums_to_one() -> None:
    roll = TinyCogRoll(
        start_cap=2, grid_bonus=69, jelly_bonus=29, climbs=9, climb_unlock=21, climb_chance=0.5, kinds=3, tier_cap=10
    )
    without, owned = roll.tier_chances(), roll.tier_chances(unlocked=True)
    assert without[10] == 0 and owned[10] > 0
    assert sum(without) == pytest.approx(1) and sum(owned) == pytest.approx(1)


def test_a_higher_cap_no_climb_reaches_changes_no_chance_until_a_start_bonus() -> None:
    climb = TinyCogRoll(
        start_cap=2, grid_bonus=69, jelly_bonus=29, climbs=9, climb_unlock=21, climb_chance=0.5, kinds=3, tier_cap=10
    )
    cap = TinyCogRoll(start_cap=2, grid_bonus=69, jelly_bonus=29, climbs=9, climb_chance=0.5, kinds=3, tier_cap=9, cap_unlock=21)
    assert climb.unlock_changes()
    assert not cap.unlock_changes() and cap.unlock_changes(bonus=100)


def test_a_start_bonus_reaches_t11_without_the_unlock_and_at_the_cap_the_unlock_changes_nothing(cut_source: Source) -> None:
    roll = cut_source.repo(TinyCogRollFacts).row()
    assert roll is not None
    assert roll.tier_chances(bonus=20)[10] == pytest.approx(1 / 2560)
    most = roll.tier_chances(bonus=100 * roll.start_cap)
    assert most == pytest.approx(roll.tier_chances(bonus=100 * roll.start_cap, unlocked=True))
    assert most[:2] == [0, 0] and most[10] == pytest.approx(1 / 256)


def test_the_construction_page_names_what_lifts_a_tiny_cog_s_start(cut_source: Source) -> None:
    from idleonwikibot.subjects.world_3.construction.construction import _tiny_cogs

    start = _tiny_cogs(cut_source)["start"]
    assert start["square"] == {"name": "Adequate Sized, Actually", "perLevel": 50.0, "maxLevel": 2}
    assert start["jelly"] == {"name": "Cosmico", "bonus": 20.0}
    assert start["shapes"] == pytest.approx([1.15, 1.6])


def test_the_clamworks_names_run_over_both_pages(cut_source: Source) -> None:
    record = cut_source.repo(ClamworksUpgradeRepo).fact(CLAMWORKS_NAMES)
    assert record is not None
    names = record.names
    assert len(names) == 18 and names[9] == "RECKONING" and names[-1] == "TRUE_SCURGE"
    # The upgrades' text and growth are still nine rows each; the second page's are the Menagerie's.
    assert len(rows(cut_source, ClamworksUpgradeRepo)) == 9


def test_the_research_grid_keeps_all_four_legend_talent_squares_and_the_menagerie_rule(cut_source: Source) -> None:
    fills = cut_source.repo(ResearchGridFillsFacts).row()
    assert fills is not None and fills.menagerie_legend_talents is not None
    assert sorted(fills.legend_talents) == ["130", "131", "132", "152"]
    assert fills.menagerie_legend_talents.unlock == 19
    assert fills.menagerie_legend_talents.levels == 3
    assert fills.menagerie_legend_talents.talents == [35, 33, 36, 0, 20, 31, 15, 32, 6]


def test_the_coral_kid_has_twelve_upgrades_each_with_a_cost_and_a_bonus(cut_source: Source) -> None:
    rules = cut_source.repo(CoralRulesFacts).row()
    assert rules is not None
    assert rules.kid_cost_bases is not None
    assert len(rules.kid_bonuses) == len(rules.kid_level_growth) == len(rules.kid_cost_bases) == 12
    assert rules.kid_cost_bases[6:] == [1, 9, 121, 2197, 28561, 759375]
    assert rules.kid_bonuses[9].most == 125 and rules.kid_bonuses[9].half == 100
    assert rules.dancing_currencies[-1] == "Eternal_Coral"


def test_the_endless_arena_has_a_second_health_rule(cut_source: Source) -> None:
    waves = rows(cut_source, BreedingInfiniteTerritoryRepo)
    first = waves[0]
    assert len(first.hp_hard_by_cycle) == 4
    # Crucible Mode multiplies the health by 1e5 * 1.03 ** round, the round counted from the first wave.
    assert first.hp_hard_by_cycle[0] == pytest.approx(first.hp_by_cycle[0] * 1e5)
    assert first.hp_hard_by_cycle[1] == pytest.approx(first.hp_by_cycle[1] * 1e5 * 1.03**50)


def test_the_cooking_levels_count_the_menagerie_ten_and_the_seventh_artifact_form(cut_source: Source) -> None:
    assert len(rows(cut_source, CookingMealLevelCostRepo)) == 180


def test_a_statue_flair_has_a_fourth_tier_with_the_menagerie_unlock(cut_source: Source) -> None:
    flairs = rows(cut_source, StatueFlairRepo)
    assert len(flairs) == 32 and {len(one.tiers) for one in flairs} == {4}


def test_the_last_ship_frame_waits_on_the_square_and_the_unlock(cut_source: Source) -> None:
    frames = rows(cut_source, SailingShipFrameFacts)
    assert len(frames) == 8
    last = frames[-1]
    assert (last.level_from, last.needs_grid_square, last.needs_menagerie_unlock) == (600, True, True)
    assert not frames[6].needs_menagerie_unlock and frames[6].needs_grid_square


def test_the_menagerie_adds_two_named_legend_talents(cut_source: Source) -> None:
    from idleonwikibot.repos.world_7.legend_talents.legend_talent_repo import (
        LegendTalentRepo,
    )

    talents = {one.name: one for one in rows(cut_source, LegendTalentRepo)}
    assert len([name for name in talents if name != "filler"]) == 42
    first, second = talents["Minehead My Beloved"], talents["Two Time Jelly Operation"]
    assert (first.max_level, first.bonus_value, first.menagerie_unlock) == (6, 50, 14)
    assert (second.max_level, second.menagerie_unlock) == (6, 14)
    assert talents["Coral Restoration"].menagerie_unlock is None


def test_the_seventh_artifact_form_counts_in_the_talent_book_maximum(cut_source: Source) -> None:
    import json

    from idleonwikibot.subjects.talents.talent_book_library.talent_book_library import (
        TalentBookLibrary,
    )

    most = json.loads(TalentBookLibrary(cut_source, cut_source.version.version).page().text)["_tables"]["levels"]["values"]["most"]
    assert most["sources"]["artifact"] == {"name": "Fury Relic", "each": 25, "times": 7}


def test_a_legend_talent_shows_the_menagerie_max_level_and_the_unlock_that_adds_it(cut_source: Source) -> None:
    import json

    from idleonwikibot.subjects.world_7.legend_talents.legend_talents import LegendTalents

    rows = {r["name"]: r for r in json.loads(LegendTalents(cut_source, cut_source.version.version).page().text)["_tables"]["talents"]["rows"]}
    # Raised by the Menagerie alone, and by a Research Grid square and the Menagerie.
    assert rows["Coral Restoration"]["raised_extra"] == "(+3)"
    assert rows["Inevitable Builder"]["raised_extra"] == "(+6)"
    assert "Luminous Menagerie unlock" in rows["Inevitable Builder"]["raised_hover"]
    white = rows["Minehead My Beloved"]
    assert white["unlocked_by"] == "Adds 2 new White Legend Talents to Whallamus"
    assert white["unlocked_link"] == "Luminous Menagerie#Unlocks"
    assert rows["Great Drop Party Ever" if "Great Drop Party Ever" in rows else "Greatest Drop Party Ever"]["unlocked_by"] is None
