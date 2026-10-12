"""Cooking's recipes, spices and ribbons, checked on build 1.22.

The recipe figures are the live wiki table's own rows (fire and chance), which
the game's rule reproduces; the ribbon figures are RibbonBonus worked by hand.
"""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.facts.world4.recipe_rules import RecipeRulesRecord
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.world4.cooking_recipe_repo import (
    CookingRecipeRepo,
    chances,
    possible,
)
from idleonwikibot.repos.world4.cooking_ribbon_repo import CookingRibbonRepo
from idleonwikibot.repos.world4.cooking_spice_repo import CookingSpiceRepo

#: The recipe rule's constants on 1.22, as the code fact reads them: the record
#: with the fields the roll reads.
RULES = RecipeRulesRecord.model_construct(
    first_below=71, first_most=55, second_below=87, second_most=65, second_less=14,
    third_less=22, window=3, last_meal=73,
)
SINGLES = [0, 3, 5, 8, 10, 13, 15, 19, 20, 23, 27, 31, 33, 37, 41, 45, 48, 50, 53, 56, 58, 60, 63, 66, 70, 73]
ODDS = [1, 0.2, 0.1, 0.05, 0.02, 0.01, 0.004, 0.001, 0.0005, 0.0003]


@pytest.fixture(scope="module")
def v122(extracted: Callable[..., Version]) -> Version:
    return extracted("1.22")


def test_one_spice_gives_its_meal_and_the_one_its_index_names() -> None:
    # Jungle (spice 1) alone: its own meal 3 and the window meal 1 (Egg), which
    # the live table gives 80%: Egg is rolled second, after meal 3's 20%.
    meals = possible((1,), SINGLES, RULES)
    assert meals == [1, 3]
    assert chances(meals, ODDS) == pytest.approx([0.8, 0.2])


def test_the_roll_runs_from_the_last_meal_down() -> None:
    # Grasslands and Jungle: Egg (position 1) is 0.95 * 0.9 * 0.2 = 17.1%,
    # the live table's figure.
    meals = possible((0, 1), SINGLES, RULES)
    assert meals == [0, 1, 2, 3]
    assert chances(meals, ODDS)[1] == pytest.approx(0.171)


def test_a_meal_a_spice_gives_alone_is_not_added_twice() -> None:
    # Spirit Fields (20) alone: its window meal is 20, which Coarse Mountains
    # gives alone, so Sticky Bun (58) is the only meal, certain.
    assert possible((20,), SINGLES, RULES) == [58]


def test_every_meal_has_three_combinations(v122: Version) -> None:
    recipes = CookingRecipeRepo.load(v122).as_list
    assert len(recipes) == 74
    egg = next(one for one in recipes if one.meal == 1)
    assert egg.best_luck is not None and egg.best_luck.spices == [1]
    assert egg.best_luck.chance == pytest.approx(0.8)
    assert egg.best_fire is not None and egg.best_fire.fire == 80


def test_spices_skip_the_territory_that_forages_none(v122: Version) -> None:
    spices = {one.index: one for one in CookingSpiceRepo.load(v122).as_list}
    assert len(spices) == 26
    assert spices[13].territory == 13
    assert spices[14].territory == 15  # row 14, BRuh, forages no spice


def test_ribbons_reach_rank_25_with_each_bonus(v122: Version) -> None:
    ribbons = {one.rank: one for one in CookingRibbonRepo.load(v122).as_list}
    assert max(ribbons) == 25
    twenty = ribbons[20]
    assert (twenty.base, twenty.with_emperor, twenty.with_equinox, twenty.with_both, twenty.with_all) == \
        pytest.approx((5.0, 5.25, 5.02, 5.27, 5.32))
    assert ribbons[4].with_emperor == pytest.approx(1.33)
    assert ribbons[10].rank_ones == 512


def test_ribbon_bonus_texts_carry_what_their_marks_stand_for(v122: Version) -> None:
    repo = CookingRibbonRepo.load(v122)
    assert "}x" in repo.bonus_texts["emperor"] and "+{%" in repo.bonus_texts["jelly"]
    assert repo.bonus_values == pytest.approx({"emperor": 1.2, "jelly": 5.0})
