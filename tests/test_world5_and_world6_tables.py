"""Worlds 4-6 repositories read from composite lists, checked against build 1.22.

Each repository is checked for its row count on 1.22 and for one row the wiki
also shows, read back through the model. The counts are the game's: a
placeholder row the game ships is counted in the ordered view and left out of
the keyed one, and the assertions say which view they count.
"""

from __future__ import annotations

from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_4.breeding.breeding_infinite_territory_repo import (
    BreedingInfiniteTerritoryRepo,
)
from idleonwikibot.repos.world_5.gaming.gaming_import_repo import GamingImportRepo
from idleonwikibot.repos.world_5.gaming.gaming_mutation_repo import GamingMutationRepo
from idleonwikibot.repos.world_5.gaming.gaming_palette.gaming_palette_tip_repo import (
    GamingPaletteTipRepo,
)
from idleonwikibot.repos.world_5.sailing.bog_log_guess_repo import BogLogGuessRepo
from idleonwikibot.repos.world_6.farming.land_ranks.farming_land_rank_upgrade_repo import (
    FarmingLandRankUpgradeRepo,
)
from idleonwikibot.repos.world_6.farming.stickers.farming_sticker_repo import (
    FarmingStickerRepo,
)
from idleonwikibot.repos.world_6.sneaking.sneaking_floor_repo import SneakingFloorRepo
from idleonwikibot.repos.world_6.sneaking.sneaking_twin_repo import SneakingTwinRepo
from idleonwikibot.repos.world_6.summoning.summoning_battle_repo import (
    SummoningBattleRepo,
)


class TestGamingMutations:
    def test_nine_mutations(self, cut_build: Version) -> None:
        # The wiki's tenth row, Sprout, is the screen's prompt with nothing
        # selected; the game draws it from code, not from this list.
        assert len(GamingMutationRepo.load(cut_build)) == 9

    def test_fungi_is_the_first(self, cut_build: Version) -> None:
        fungi = GamingMutationRepo.load(cut_build).require("0")
        assert str(fungi.description).startswith(
            "Gives 3x more ₣ when picked, but gives no gaming exp."
        )
        # `RandoListo2[3]` holds x and y in turn, so mutation 0 takes the first
        # pair.
        assert (fungi.mark_x, fungi.mark_y) == (85, 143)


class TestGamingImports:
    def test_nine_imports_and_the_games_unfinished_tenth(self, cut_build: Version) -> None:
        imports = GamingImportRepo.load(cut_build)
        assert len(imports.by_key) == 9
        assert len(imports.as_list) == 10

    def test_the_little_sprinkler(self, cut_build: Version) -> None:
        # Texts from four RandoListo2 entries and the price from GamingBoxes,
        # all at position 0. The wiki prints the price as 2e5.
        sprinkler = GamingImportRepo.load(cut_build).require("Little Sprinkler")
        assert sprinkler.index == 0
        assert str(sprinkler.bonus) == "Recharges +{% faster"
        assert str(sprinkler.effect).startswith("Instantly grows sprouts")
        assert sprinkler.cost_mantissa == 2
        assert sprinkler.cost_exponent == 5


class TestPaletteTips:
    def test_eight_messages(self, cut_build: Version) -> None:
        assert len(GamingPaletteTipRepo.load(cut_build)) == 8

    def test_the_first_message(self, cut_build: Version) -> None:
        first = GamingPaletteTipRepo.load(cut_build).require("0")
        assert str(first.text).startswith("YOU HAVE NO COLOURS ON YOUR PALETTE!!!")


class TestLandRankUpgrades:
    def test_twenty_upgrades(self, cut_build: Version) -> None:
        assert len(FarmingLandRankUpgradeRepo.load(cut_build)) == 20

    def test_evolution_boost(self, cut_build: Version) -> None:
        boost = FarmingLandRankUpgradeRepo.load(cut_build).require("Evolution Boost")
        assert boost.rank_required == 1
        assert boost.value == 250
        assert str(boost.description) == (
            "Increases next crop chance by +{% per rank of the land plot"
        )


class TestStickers:
    def test_seven_stickers_and_the_games_joke_rows(self, cut_build: Version) -> None:
        stickers = FarmingStickerRepo.load(cut_build)
        assert len(stickers.by_key) == 7
        assert len(stickers.as_list) == 12

    def test_mega_mongo_is_the_basic_seeds(self, cut_build: Version) -> None:
        mongo = FarmingStickerRepo.load(cut_build).require("Mega Mongo Sticker")
        assert str(mongo.seed) == "BASIC"
        assert mongo.value_per_sticker == 10
        assert str(mongo.description).startswith("Multiplies Class EXP gain")

    def test_a_sticker_past_the_last_seed_has_none(self, cut_build: Version) -> None:
        # Seven seeds and twelve stickers: a joke row names no seed rather than
        # wrapping round to one.
        assert FarmingStickerRepo.load(cut_build).as_list[7].seed is None


class TestSneakingFloors:
    def test_twelve_floors(self, cut_build: Version) -> None:
        assert len(SneakingFloorRepo.load(cut_build)) == 12

    def test_the_second_floor(self, cut_build: Version) -> None:
        # The wiki's floor 2: stealth 150 for 0% detection is ten times the
        # shipped 15, door 150, coins 100, experience 40.
        floor = SneakingFloorRepo.load(cut_build).require("1")
        assert floor.detection == 15
        assert floor.door_hp == 150
        assert floor.coins == 100
        assert floor.exp == 40

    def test_the_first_floors_loot(self, cut_build: Version) -> None:
        loot = SneakingFloorRepo.load(cut_build).require("0").loot
        assert [str(entry.item_name) for entry in loot] == ["Funky Hat", "Straw Hat"]
        assert [entry.chance for entry in loot] == [0.001, 0.10]


class TestNinjaTwins:
    def test_twelve_slots(self, cut_build: Version) -> None:
        assert len(SneakingTwinRepo.load(cut_build)) == 12

    def test_the_second_character_starts_on_the_third_floor(self, cut_build: Version) -> None:
        # The wiki numbers both from 1: character 2, floor 3.
        twin = SneakingTwinRepo.load(cut_build).require("1")
        assert twin.start_floor == 2
        assert twin.untie_required == 10

    def test_the_first_slot_starts_untied(self, cut_build: Version) -> None:
        assert SneakingTwinRepo.load(cut_build).require("0").untie_required == 0


class TestSummoningBattles:
    def test_every_named_opponent(self, cut_build: Version) -> None:
        # 108 stone battles, 5 rift opponents, 6 Gambit challenges and 9
        # bosses. The five `_` positions are not opponents.
        assert len(SummoningBattleRepo.load(cut_build)) == 128

    def test_walter(self, cut_build: Version) -> None:
        walter = SummoningBattleRepo.load(cut_build).require("Walter and his Lil Shrooms")
        assert walter.index == 12
        assert walter.enemy_id == "mushR"
        assert walter.win_bonus == 7
        assert walter.win_bonus_value == 10
        assert walter.difficulty == 5

    def test_the_gambit_challenges_are_rows(self, cut_build: Version) -> None:
        battles = SummoningBattleRepo.load(cut_build)
        gambits = [battle for battle in battles.as_list if 100 <= battle.index <= 105]
        assert [str(battle.name) for battle in gambits][0] == "King's Gambit"
        assert len(gambits) == 6

    def test_an_opponent_shipped_without_a_difficulty_has_none(
        self, cut_build: Version
    ) -> None:
        # The game writes `_` there; reading it as 0 would put Bob first in his
        # colour's order.
        bob = SummoningBattleRepo.load(cut_build).require("Bob and his Boops of Death")
        assert bob.difficulty is None


class TestBogLogGuesses:
    def test_thirteen_distinct_rounds(self, cut_build: Version) -> None:
        # The hours stop changing at round 12, the death cards at round 9.
        assert len(BogLogGuessRepo.load(cut_build)) == 13

    def test_the_first_guess(self, cut_build: Version) -> None:
        first = BogLogGuessRepo.load(cut_build).as_list[0]
        assert (first.guess, first.death_cards, first.hours_won) == (1, 1, 1)

    def test_the_last_guess(self, cut_build: Version) -> None:
        last = BogLogGuessRepo.load(cut_build).as_list[-1]
        assert (last.guess, last.death_cards, last.hours_won) == (13, 9, 120)


class TestInfiniteTerritory:
    def test_fifty_waves(self, cut_build: Version) -> None:
        assert len(BreedingInfiniteTerritoryRepo.load(cut_build)) == 50

    def test_the_second_wave_has_two_enemies(self, cut_build: Version) -> None:
        # Its third slot is `Mob3` with a numeric health. The arena draws no
        # enemy whose id begins `Mob`; reading it would add a phantom third
        # enemy to the wave.
        wave = BreedingInfiniteTerritoryRepo.load(cut_build).require("1")
        assert wave.enemies == ["mushG", "beanG"]
        assert wave.unread_column_20 == 0

    def test_a_wave_keeps_the_enemies_whose_health_is_a_placeholder(self, cut_build: Version) -> None:
        # Wave 12 ships `HP2` for its second and third enemies' health; the
        # arena spawns them and computes their health itself.
        assert BreedingInfiniteTerritoryRepo.load(cut_build).require("11").enemies == ["mimicA", "mimicA", "jarSand"]
