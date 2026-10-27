"""World 7 repositories read from composite lists, checked against build 1.22.

Each repository is checked for its row count on 1.22 and for one row the wiki
also shows, read back through the model. The counts are the game's: a
placeholder row the game ships is counted in the ordered view and left out of
the keyed one, and the assertions say which view they count.
"""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_1.orion.orion_bonus_repo import OrionBonusRepo
from idleonwikibot.repos.world_1.orion.orion_upgrade_repo import OrionUpgradeRepo
from idleonwikibot.repos.world_2.alchemy.alchemy_bubbles.alchemy_bubble_repo import (
    AlchemyBubbleRepo,
)
from idleonwikibot.repos.world_2.poppy.poppy_bonus_repo import PoppyBonusRepo
from idleonwikibot.repos.world_3.bubba.bubba_bonus_repo import BubbaBonusRepo
from idleonwikibot.repos.world_3.bubba.bubba_gift_repo import BubbaGiftRepo
from idleonwikibot.repos.world_4.tome_epilogue.tome_epilogue_bonus_repo import (
    TomeEpilogueBonusRepo,
)
from idleonwikibot.repos.world_7.coral_reef.coral_kid.coral_kid_upgrade_repo import (
    CoralKidUpgradeRepo,
)
from idleonwikibot.repos.world_7.coral_reef.coral_reef_fish_repo import CoralReefFishRepo
from idleonwikibot.repos.world_7.coral_reef.dancing_coral.dancing_coral_upgrade_repo import (
    DancingCoralUpgradeRepo,
)
from idleonwikibot.repos.world_7.minehead.minehead_opponent_repo import (
    MineheadOpponentRepo,
)
from idleonwikibot.repos.world_7.research.research_posty_note_repo import (
    ResearchPostyNoteRepo,
)
from idleonwikibot.repos.world_7.research.research_shape_repo import ResearchShapeRepo
from idleonwikibot.repos.world_7.the_clamworks.clamworks_promotion_repo import (
    ClamworksPromotionRepo,
)
from idleonwikibot.repos.world_7.the_clamworks.clamworks_upgrade_repo import (
    ClamworksUpgradeRepo,
)


class TestMineheadOpponents:
    def test_one_opponent_per_position(self, cut_build: Version) -> None:
        assert len(MineheadOpponentRepo.load(cut_build)) == 32

    def test_the_name_is_looked_up_by_id_and_the_rest_by_position(
        self, cut_build: Version
    ) -> None:
        # Position 0 is id 20. Reading the name by position would call the first
        # opponent Brainhead; reading the bonus by id would give it the
        # twenty-first opponent's bonus.
        first = MineheadOpponentRepo.load(cut_build).require("0")
        assert first.opponent_id == 20
        assert str(first.name) == "Bronzehead"
        assert str(first.ordinal) == "first"
        assert str(first.title) == "the honorable"
        assert str(first.bonus).startswith("}x Total Damage and }x Drop Rate!")
        assert first.bonus_amount == 10


class TestTomeEpilogueBonuses:
    def test_ten_bonuses_and_the_games_filler(self, cut_build: Version) -> None:
        repo = TomeEpilogueBonusRepo.load(cut_build)
        assert len(repo.by_key) == 10
        # The filler stays in the ordered view: the Anemone Coral's level
        # counts positions, and dropping it would shorten the list the game has.
        assert len(repo) == 11

    def test_the_two_numbers_are_split_in_order(self, cut_build: Version) -> None:
        bones = TomeEpilogueBonusRepo.load(cut_build).require("0")
        assert str(bones.bonus) == "}x Bones"
        assert (bones.bonus_max, bones.tome_score_threshold) == (420, 7000)


class TestCoralReefFish:
    def test_four_fish_and_six_placeholders(self, cut_build: Version) -> None:
        repo = CoralReefFishRepo.load(cut_build)
        assert len(repo.by_key) == 4
        assert len(repo) == 10

    def test_the_brain_coral_fish(self, cut_build: Version) -> None:
        fish = CoralReefFishRepo.load(cut_build).require("0")
        assert (fish.map_id, fish.pow_mantissa, fish.pow_exponent) == (301, 5, 3)
        assert (fish.cage_x, fish.cage_y) == (241, 614)
        assert (fish.fish_offset_x, fish.fish_offset_y) == (4, 0)


class TestCoralKidUpgrades:
    def test_six_upgrades(self, cut_build: Version) -> None:
        assert len(CoralKidUpgradeRepo.load(cut_build)) == 6

    def test_the_blessing_upgrade(self, cut_build: Version) -> None:
        upgrade = CoralKidUpgradeRepo.load(cut_build).require("1")
        assert "Max Level of the ''Blessing'' upgrade" in str(upgrade.description)


class TestDancingCoral:
    def test_nine_upgrades(self, cut_build: Version) -> None:
        assert len(DancingCoralUpgradeRepo.load(cut_build)) == 9

    def test_the_glowing_coral_upgrade(self, cut_build: Version) -> None:
        coral = DancingCoralUpgradeRepo.load(cut_build).require("2")
        # The listed base: the wiki's 248 is this divided by 1.01, rounded up.
        assert coral.cost == 250
        assert str(coral.bonus) == "+{% Spelunking Amber gain"
        assert coral.bonus_per_level == 3
        assert str(coral.shrine) == "Crystal Shrine"


class TestClamworks:
    def test_nine_upgrades_and_nine_promotions(self, cut_build: Version) -> None:
        assert len(ClamworksUpgradeRepo.load(cut_build)) == 9
        assert len(ClamworksPromotionRepo.load(cut_build)) == 9

    def test_the_lucky_day_upgrade(self, cut_build: Version) -> None:
        upgrade = ClamworksUpgradeRepo.load(cut_build).require("2")
        assert str(upgrade.description).startswith("Pearls have a $% chance")
        assert (upgrade.bonus_per_level, upgrade.cost_growth) == (3, 1.5)

    def test_the_third_promotion(self, cut_build: Version) -> None:
        promotion = ClamworksPromotionRepo.load(cut_build).require("2")
        assert str(promotion.bonus) == "+10 LV/day for Kattlekruk bubbles"


class TestPostyNotes:
    def test_fourteen_notes(self, cut_build: Version) -> None:
        assert len(ResearchPostyNoteRepo.load(cut_build)) == 14

    def test_the_second_note_and_where_it_is_drawn(self, cut_build: Version) -> None:
        note = ResearchPostyNoteRepo.load(cut_build).require("1")
        assert str(note.description).startswith("Adds a new shape to your Research Grid")
        assert (note.start_x, note.start_y, note.angle, note.x, note.y) == (
            60,
            -129,
            13,
            125,
            69,
        )


class TestResearchShapes:
    def test_ten_shapes(self, cut_build: Version) -> None:
        assert len(ResearchShapeRepo.load(cut_build)) == 10

    def test_the_green_microsquare(self, cut_build: Version) -> None:
        shape = ResearchShapeRepo.load(cut_build).require("Green Microsquare")
        assert shape.index == 2
        assert str(shape.description) == "Multiplies highlighted bonuses by }x"
        assert shape.bonus == 50
        assert shape.vertices == "1,1;31,1;31,31;1,31"
        assert shape.size == "33,33"

    def test_two_shapes_grant_experience_rather_than_multiply(
        self, cut_build: Version
    ) -> None:
        # The wiki writes these two as multipliers; the game's text does not.
        shapes = ResearchShapeRepo.load(cut_build)
        for name in ("Cyan Hexagon", "Maroon Triangle"):
            said = str(shapes.require(name).description)
            assert said == "+{% Research EXP per highlighted bonus"


class TestBubba:
    def test_six_gifts(self, cut_build: Version) -> None:
        assert len(BubbaGiftRepo.load(cut_build)) == 6

    def test_the_beach_ball(self, cut_build: Version) -> None:
        gift = BubbaGiftRepo.load(cut_build).require("Beach Ball")
        assert str(gift.description).startswith("+{% extra happiness for Bubba")
        assert "Gives +200 happiness instantly when triggered" in str(gift.description)
        assert gift.bonus == 50

    def test_seven_bonuses_without_the_meat_slice_rate(self, cut_build: Version) -> None:
        # Position 0 is the panel's `{/minute`; counting it gives eight.
        repo = BubbaBonusRepo.load(cut_build)
        assert len(repo) == 7
        assert repo.get("0") is None

    def test_the_critter_bonus(self, cut_build: Version) -> None:
        bonus = BubbaBonusRepo.load(cut_build).require("2")
        assert str(bonus.bonus) == "+{% Critter Gain"
        assert bonus.bonus_per_level == 5


class TestOrionAndPoppyBonuses:
    def test_six_orion_bonuses_and_seven_of_poppys(self, cut_build: Version) -> None:
        assert len(OrionBonusRepo.load(cut_build)) == 6
        assert len(PoppyBonusRepo.load(cut_build)) == 7

    def test_the_second_orion_bonus_is_the_panels_not_the_rows_upgrade(
        self, cut_build: Version
    ) -> None:
        # `Owlz[2][4]` sits in the row of the Feather Multiplier upgrade and is
        # the panel's second bonus. Read as that upgrade's bonus, a feather
        # upgrade would publish as granting base damage.
        assert str(OrionBonusRepo.load(cut_build).require("1").bonus) == "+{ Base DMG"

    def test_the_sixth_poppy_bonus(self, cut_build: Version) -> None:
        assert str(PoppyBonusRepo.load(cut_build).require("5").bonus) == "+{% AFK Gains"

    def test_an_upgrade_no_longer_carries_column_4(self, cut_build: Version) -> None:
        upgrade = OrionUpgradeRepo.load(cut_build).require("2")
        assert "bonus" not in type(upgrade).model_fields
        assert str(upgrade.description) == "Boosts feather generation by +}%"


@pytest.fixture(scope="module")
def v122_lenient(cut: Callable[..., Version]) -> Version:
    # The Liquid Shop sells two rows named TALENT POINT, which `AlchemyBubbleRepo`
    # reports as a duplicate key. That report is the repository working, not
    # this change failing, so these checks read the build without raising on it.
    return cut()


class TestLiquidShop:
    def test_every_liquid_shop_row_carries_its_growth(
        self, v122_lenient: Version
    ) -> None:
        bubbles = AlchemyBubbleRepo.load(v122_lenient).as_list
        rows = [one for one in bubbles if one.cauldron == "Liquid Shop"]
        assert len(rows) == 18
        assert all(one.cost_growth is not None for one in rows)

    def test_the_water_and_bargain_tag_growths(self, v122_lenient: Version) -> None:
        bubbles = AlchemyBubbleRepo.load(v122_lenient)
        assert bubbles.require("Liquid Shop: DISTILLED WATER").cost_growth == 1.37
        assert bubbles.require("Liquid Shop: DENSE WATER").cost_growth == 1.37
        assert bubbles.require("Liquid Shop: BARGAIN TAG").cost_growth == 1.19

    def test_a_cauldron_bubble_has_no_growth(self, v122_lenient: Version) -> None:
        # Column 4 of a cauldron row is something else, and the cost rule does
        # not read it there.
        roid = AlchemyBubbleRepo.load(v122_lenient).require("Power Cauldron: ROID RAGIN")
        assert roid.cost_growth is None
