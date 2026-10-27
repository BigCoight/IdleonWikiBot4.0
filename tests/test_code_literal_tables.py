"""The tables read from literals in the game's code, checked on build 1.22.

Each repository reads a record the extract stage wrote to `_customblocks`; the
counts and rows below are the game's, and where the wiki's hand-kept table
differs the difference is the wiki's to explain.
"""

from __future__ import annotations

from typing import Any

import pytest

from idleonwikibot.models._core.types import GameText
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.cards.card_packs.card_pack_facts import CardPackFacts
from idleonwikibot.repos.events.event_box_facts import EventBoxFacts
from idleonwikibot.repos.npcs.dialogue_line_repo import DialogueLineRepo
from idleonwikibot.repos.world_1.anvil.anvil_point_cost_facts import AnvilPointCostFacts
from idleonwikibot.repos.world_3.construction.construction_cog_boost_area_repo import (
    ConstructionCogBoostAreaRepo,
)
from idleonwikibot.repos.world_4.rift.rift_construct_mastery_facts import (
    RiftConstructMasteryFacts,
)
from idleonwikibot.repos.world_4.rift.skill_mastery.rift_skill_mastery_facts import (
    RiftSkillMasteryFacts,
)
from idleonwikibot.repos.world_6.sneaking.sneaking_upgrade_repo import SneakingUpgradeRepo


def raw(text: Any) -> str:
    """The game's own spelling of a text field, underscores and all."""
    assert isinstance(text, GameText)
    return text.raw


def test_anvil_points_are_26_steps(cut_build: Version) -> None:
    costs = AnvilPointCostFacts.load(cut_build).as_list
    assert len(costs) == 26
    # The wiki's first row: points 1-5 cost Spore Caps (`Grasslands1`).
    assert (costs[0].bought_from, costs[0].bought_below, costs[0].item) == (0, 5, "Grasslands1")
    assert (costs[-1].bought_from, costs[-1].bought_below, costs[-1].item) == (600, None, "GalaxyC4")


def test_skill_mastery_is_the_rifts_own_lines(cut_build: Version) -> None:
    mastery = RiftSkillMasteryFacts.load(cut_build)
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


def test_construct_mastery(cut_build: Version) -> None:
    lines = RiftConstructMasteryFacts.load(cut_build).as_list
    assert [one.level_required for one in lines] == [250, 500, 750, 1000, 1250, 1500, 2500]


def test_a_cog_area_carries_the_word_that_picks_it(cut_build: Version) -> None:
    areas = ConstructionCogBoostAreaRepo.load(cut_build)
    assert areas.require("0").area_word == "adjacent"
    assert areas.require("10").area_word == "around"
    # No word picks entry 6: a name here would be invented.
    assert areas.require("6").area_word is None


def test_the_coral_reef_opens_ninja_rows_from_17(cut_build: Version) -> None:
    rows = SneakingUpgradeRepo.load(cut_build).as_list
    assert rows[16].coral_level_required is None
    # The wiki's Coral Reef "Corals" #2: level 1 opens Strange Symbols.
    assert (raw(rows[17].name), rows[17].coral_level_required) == ("Strange_Symbols", 1)
    assert rows[28].coral_level_required == 12


def test_the_emperors_lines_by_where_he_says_them(cut_build: Version) -> None:
    lines = DialogueLineRepo.load(cut_build).as_list
    emperor = [one for one in lines if one.speaker == "Emperor"]
    groups = {one.group for one in emperor}
    assert "SceneEvents_136._DeadDialogue" in groups
    assert sum(one.group == "SceneEvents_136._DeadDialogue" for one in emperor) == 19
    assert sum(one.group == "SceneEvents_136._customEvent_AttackBoss" for one in emperor) == 5


def test_king_doot_and_the_mobile_phone_have_their_lines(cut_build: Version) -> None:
    lines = DialogueLineRepo.load(cut_build).as_list
    doot = [str(one.text) for one in lines if one.speaker == "King_Doot"]
    # Nineteen pushes, the last two the same line.
    assert (len(doot), doot[0]) == (19, "Huh?? Who dares wake me?")
    phone = [str(one.text) for one in lines if one.speaker == "Mobile_Phone"]
    assert phone[0].startswith("Yo (Name), IdleOn is now available on iOS")


def test_an_event_box_is_its_rolled_outcomes(cut_build: Version) -> None:
    boxes = EventBoxFacts.load(cut_build).as_list
    egg = [one for one in boxes if one.box == "Quest42"]
    # The Egg Capsule: eleven outcomes, no state test, summing to one.
    assert len(egg) == 11
    assert sum(one.chance or 0 for one in egg) == pytest.approx(1)
    giftmas = [one for one in boxes if one.box == "Quest113" and one.item == "GfoodcouponS"]
    # The wiki's 0.3535: a float draw from 1 to 100 spans 99.
    assert giftmas[0].chance == pytest.approx(35 / 99)
    assert (giftmas[0].quantity_low, giftmas[0].quantity_high) == (5, 50)


def test_a_summoning_box_names_its_monsters(cut_build: Version) -> None:
    gold_egg = {one.item: one.chance for one in EventBoxFacts.load(cut_build).as_list if one.box == "Quest44"}
    assert gold_egg["mushG"] == pytest.approx(0.37)
    oyster = [one for one in EventBoxFacts.load(cut_build).as_list if one.box == "Quest50"]
    assert {one.monster for one in oyster} == {"crabcakeB", "shovelY"}


def test_a_card_pack_splits_a_family_member_out(cut_build: Version) -> None:
    pack = [one for one in CardPackFacts.load(cut_build).as_list if one.pack == "CardPack1"]
    assert pack[0].passes == 3
    swapped = [one for one in pack if one.item == "CardsA16"]
    # 95% a normal card, 59% of those the A set, one in sixteen of it swapped,
    # and half of those with no border.
    no_border = [one for one in swapped if one.quantity == 1]
    assert no_border[0].chance == pytest.approx(0.95 * 0.59 / 16 * 0.5)
