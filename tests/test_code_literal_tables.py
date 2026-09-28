"""The tables read from literals in the game's code, checked on build 1.22.

Each repository reads a record the extract stage wrote to `_customblocks`; the
counts and rows below are the game's, and where the wiki's hand-kept table
differs the difference is the wiki's to explain.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.models.types import GameText
from idleonwikibot.repos.misc.dialogue_line_repo import DialogueLineRepo
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.world1.anvil_point_cost_repo import AnvilPointCostRepo
from idleonwikibot.repos.world3.cog_boost_area_repo import CogBoostAreaRepo
from idleonwikibot.repos.world4.construct_mastery_repo import ConstructMasteryRepo
from idleonwikibot.repos.world4.skill_mastery_repo import SkillMasteryRepo
from idleonwikibot.repos.world6.ninja_upgrade_repo import NinjaUpgradeRepo


@pytest.fixture(scope="module")
def v122(extracted: Callable[..., Version]) -> Version:
    return extracted("1.22")


def raw(text: Any) -> str:
    """The game's own spelling of a text field, underscores and all."""
    assert isinstance(text, GameText)
    return text.raw


def test_anvil_points_are_26_steps(v122: Version) -> None:
    costs = AnvilPointCostRepo.load(v122).as_list
    assert len(costs) == 26
    # The wiki's first row: points 1-5 cost Spore Caps (`Grasslands1`).
    assert (costs[0].bought_from, costs[0].bought_below, costs[0].item) == (0, 5, "Grasslands1")
    assert (costs[-1].bought_from, costs[-1].bought_below, costs[-1].item) == (600, None, "GalaxyC4")


def test_skill_mastery_is_the_rifts_own_lines(v122: Version) -> None:
    mastery = SkillMasteryRepo.load(v122)
    # 18 skills and Spelunking, 7 lines each.
    assert len(mastery.as_list) == 19 * 7
    # The wiki's Alchemy row: "200 | +5% All liquid cap".
    alchemy = mastery.require("4:1")
    assert (alchemy.level_required, raw(alchemy.bonus)) == (200, "+5%_ALL_LIQUID_CAP")
    # The game gives Smithing +25%, where the wiki's Smithing page says +10%.
    assert raw(mastery.require("1:1").bonus) == "+25%_FORGE_ORE_CAPACITY"
    assert raw(mastery.require("0:2").bonus) == "ALL_MINING_CARDS_ARE_NOW_PASSIVE"
    spelunking = mastery.require("18:6")
    assert spelunking.skill_word is None
    assert raw(spelunking.bonus) == "1.50X_ALL_AMBER_GAIN"


def test_construct_mastery(v122: Version) -> None:
    lines = ConstructMasteryRepo.load(v122).as_list
    assert [one.level_required for one in lines] == [250, 500, 750, 1000, 1250, 1500, 2500]


def test_a_cog_area_carries_the_word_that_picks_it(v122: Version) -> None:
    areas = CogBoostAreaRepo.load(v122)
    assert areas.require("0").area_word == "adjacent"
    assert areas.require("10").area_word == "around"
    # No word picks entry 6: a name here would be invented.
    assert areas.require("6").area_word is None


def test_the_coral_reef_opens_ninja_rows_from_17(v122: Version) -> None:
    rows = NinjaUpgradeRepo.load(v122).as_list
    assert rows[16].coral_level_required is None
    # The wiki's Coral Reef "Corals" #2: level 1 opens Strange Symbols.
    assert (raw(rows[17].name), rows[17].coral_level_required) == ("Strange_Symbols", 1)
    assert rows[28].coral_level_required == 12


def test_the_emperors_lines_by_where_he_says_them(v122: Version) -> None:
    lines = DialogueLineRepo.load(v122).as_list
    emperor = [one for one in lines if one.speaker == "Emperor"]
    groups = {one.group for one in emperor}
    assert "SceneEvents_136._DeadDialogue" in groups
    assert sum(one.group == "SceneEvents_136._DeadDialogue" for one in emperor) == 19
    assert sum(one.group == "SceneEvents_136._customEvent_AttackBoss" for one in emperor) == 5
