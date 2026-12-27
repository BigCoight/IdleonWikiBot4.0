"""The tables the game ships as parallel lists rather than as rows.

Most of these sections are not a table of rows at all: they are two or three
lists read side by side, or one flat run read a fixed number of values at a
time. A repository that reads one has to assemble a row itself, and the
assertions here are about that assembly -- which list means what, what happens
when the lists disagree in length, and which repeats are ordinary.
"""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.models.world_6.sneaking.sneaking_item import (
    SneakingCharm,
    SneakingGemstone,
    SneakingHandItem,
    SneakingHat,
    SneakingItem,
)
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.enemies.deathnote.death_note_monster_repo import (
    DeathNoteMonsterRepo,
)
from idleonwikibot.repos.items.carry_capacity_repo import CarryCapacityRepo
from idleonwikibot.repos.items.item_equip_note_repo import ItemEquipNoteRepo
from idleonwikibot.repos.talents.talent_enhancement_repo import TalentEnhancementRepo
from idleonwikibot.repos.world_1.stamps.stamp_bonus_index_repo import StampBonusIndexRepo
from idleonwikibot.repos.world_2.arcade.arcade_reward_repo import ArcadeRewardRepo
from idleonwikibot.repos.world_2.obols.obol_rarity_repo import ObolRarityRepo
from idleonwikibot.repos.world_4.rift.rift_bonus_repo import RiftBonusRepo
from idleonwikibot.repos.world_4.rift.rift_monster_repo import RiftMonsterRepo
from idleonwikibot.repos.world_4.rift.rift_task_repo import RiftTaskRepo
from idleonwikibot.repos.world_5.the_caverns.cosmo_upgrade_repo import (
    CosmoUpgradeRepo,
)
from idleonwikibot.repos.world_5.the_caverns.fountain.fountain_upgrade_repo import (
    FountainUpgradeRepo,
)
from idleonwikibot.repos.world_6.emperor.emperor_bonus_repo import EmperorBonusRepo
from idleonwikibot.repos.world_6.sneaking.sneaking_item_repo import SneakingItemRepo

BuildVersion = Callable[..., Version]


def rift(**replace: object) -> list[object]:
    """`RiftStuff` as the section holds it: seven lists, not rows."""
    lists: dict[str, object] = {
        "descriptions": ["DEFEAT_500", "KILL_200000"],
        "bonuses": ["336", "421", "Trap_Box_Vacuum", "Filler", "Filler"],
        "monsters": ["slimeG", "frogG", "slimeG"],
        "hues": ["80", "80", "10"],
        "order": ["0", "1", "0", "0"],
        "requirements": ["500", "200000"],
        "bonus_hues": ["0", "180"],
    }
    lists.update(replace)
    return list(lists.values())



def _kind[T: SneakingItem](item: SneakingItem, kind: type[T]) -> T:
    """``item`` as the kind of ninja item its row reads as."""
    assert isinstance(item, kind)
    return item

def test_a_task_carries_every_level_that_runs_it(tmp_build: BuildVersion) -> None:
    # The fifth list is the only place the game states which task a rift level
    # sets. Reading it forwards and not storing it would publish the tasks
    # without the one thing that says when any of them happens.
    tasks = RiftTaskRepo.load(tmp_build(RiftStuff=rift()))

    assert [task.levels for task in tasks.as_list] == [[0, 2, 3], [1]]


def test_a_level_naming_a_task_that_is_not_there_is_reported(
    tmp_build: BuildVersion,
) -> None:
    # Silently dropping it would publish a rift that sets a task this export
    # cannot describe, and nothing would say so.
    version = tmp_build(RiftStuff=rift(order=["0", "9"]))

    RiftTaskRepo.load(version)

    assert any("runs task 9" in problem for problem in version.warnings)


def test_rift_bonuses_are_read_five_values_at_a_time(tmp_build: BuildVersion) -> None:
    # The second list is one flat run, not rows. Reading it as rows would make
    # the first bonus `336` and lose the other twelve.
    bonuses = RiftBonusRepo.load(
        tmp_build(
            RiftStuff=rift(
                bonuses=[
                    "336",
                    "421",
                    "Trap_Box_Vacuum",
                    "Filler",
                    "Filler",
                    "505",
                    "421",
                    "Infinite_Stars",
                    "Filler",
                    "Filler",
                ]
            )
        )
    )

    assert [(one.name, one.x, one.y) for one in bonuses.as_list] == [
        ("Trap Box Vacuum", 336, 421),
        ("Infinite Stars", 505, 421),
    ]


def test_a_bonus_list_that_is_not_a_multiple_of_five_is_reported(
    tmp_build: BuildVersion,
) -> None:
    # A short tail means the stride has changed, which misaligns every bonus
    # after the first rather than losing one.
    version = tmp_build(RiftStuff=rift(bonuses=["336", "421", "Trap_Box_Vacuum"]))

    RiftBonusRepo.load(version)

    assert any("multiple of the 5" in problem for problem in version.warnings)


def test_a_monster_on_two_rungs_keeps_both_rungs(tmp_build: BuildVersion) -> None:
    # The ladder reuses monsters -- `rift1` holds four rungs on 1.20c. Treating
    # the repeat as a fault would report ten problems on a clean build; dropping
    # it would shift every later rung.
    ladder = RiftMonsterRepo.load(tmp_build(RiftStuff=rift()))

    assert [one.index for one in ladder.as_list] == [0, 1, 2]
    assert len(ladder.items()) == 2


def test_an_emperor_bonus_carries_the_positions_that_grant_it(
    tmp_build: BuildVersion,
) -> None:
    # The third list is the game's own: it reads a bonus id out of it and then
    # adds the second list's value at that id. Publishing the first two lists
    # alone would drop the only statement of when a bonus is given.
    bonuses = EmperorBonusRepo.load(
        tmp_build(
            EmperorBon=[
                ["}x_Ninja_Stealth", "+{_Opals"],
                ["30", "1"],
                ["0", "1", "0"],
            ]
        )
    )

    assert [one.awarded_at for one in bonuses.as_list] == [[0, 2], [1]]


def test_a_five_wide_ninja_row_is_read_rather_than_refused(
    tmp_build: BuildVersion,
) -> None:
    # 28 of the 87 rows are five wide. Refusing them would drop a third of the
    # table. The narrow kinds no longer declare a sixth column at all, so the
    # missing value is expressed by the model rather than by a `None` a reader
    # has to know to expect.
    items = SneakingItemRepo.load(
        tmp_build(
            NjEQ={
                "NjItem0": ["0", "0", "Straw_Hat", "A_basic_hat", "filler"],
                "NjTr0": ["2", "0", "Ninja_Log", "8", "If_detected", "13"],
            }
        )
    )

    assert isinstance(items.require("NjItem0"), SneakingHat)
    assert _kind(items.require("NjItem0"), SneakingHat).description == "A basic hat"
    assert _kind(items.require("NjTr0"), SneakingCharm).growth == 13


def test_each_ninja_kind_reads_its_own_columns(tmp_build: BuildVersion) -> None:
    # Column 3 is a hat's description and every other kind's bonus value. One
    # model reading both would be a model half of whose fields are wrong on any
    # given row, which is why the game branches on column 0 before reading it.
    items = SneakingItemRepo.load(
        tmp_build(
            NjEQ={
                "NjItem0": ["0", "0", "Straw_Hat", "A_basic_hat", "filler"],
                "NjGl0": ["1", "0", "Leather_Gloves", "5", "0"],
                "NjWep0": ["1", "1", "Wood_Nunchaku", "10", "0"],
                "NjGem0": ["4", "130", "Aquamarine", "40", "Hold_down", "10000"],
            }
        )
    )

    assert _kind(items.require("NjItem0"), SneakingHat).description == "A basic hat"
    assert _kind(items.require("NjGl0"), SneakingHandItem).hand_kind == 0
    assert _kind(items.require("NjWep0"), SneakingHandItem).hand_kind == 1
    assert _kind(items.require("NjWep0"), SneakingHandItem).base_value == 10
    assert _kind(items.require("NjGem0"), SneakingGemstone).scale == 10000


def test_a_ninja_kind_the_game_adds_is_a_problem_not_a_base_row(
    tmp_build: BuildVersion,
) -> None:
    # Reading an unknown kind as the shared base would produce a row that
    # validates and is wrong, because the columns it did not read still mean
    # something.
    version = tmp_build(NjEQ={"NjNew0": ["6", "0", "Something", "1", "2", "3"]})
    items = SneakingItemRepo.load(version)

    assert not items.as_list
    assert any("not one of the 6 kinds" in one for one in version.warnings)


def test_the_blank_ninja_row_stays_in_the_ordered_view_only(
    tmp_build: BuildVersion,
) -> None:
    # The game indexes this table by name, but the ordered export has to hold
    # every row it ships or positions into it stop lining up.
    items = SneakingItemRepo.load(
        tmp_build(
            NjEQ={
                "Blank": ["0", "0", "Nothing", "0", "0"],
                "NjItem0": ["0", "0", "Straw_Hat", "A_basic_hat", "filler"],
            }
        )
    )

    assert len(items.as_list) == 2
    assert [key for key, _ in items.items()] == ["NjItem0"]


def test_a_fountain_upgrade_with_no_prerequisite_reads_minus_one(
    tmp_build: BuildVersion,
) -> None:
    # The game's own unlock rule is `column 1 == -1 || Holes[31][g][column 1]
    # >= 10`, so -1 is "nothing unlocks this" and not a missing value.
    upgrades = FountainUpgradeRepo.load(
        tmp_build(
            HoleFountUPG=[
                [
                    ["Penny_Lane", "-1", "390,86", "0", "1", "1.06", "1", "Increases"],
                    [
                        "Yellow_Water",
                        "6",
                        "85,169",
                        "2",
                        "100000",
                        "1.10",
                        "1",
                        "Unlock",
                    ],
                ]
            ],
            # Entry 76 lists the upgrades that cannot be marbleized.
            HolesInfo=[[] for _ in range(76)] + [["0_1"]],
        )
    )

    assert upgrades.require("0:0").unlocked_by == -1
    assert upgrades.require("0:1").unlocked_by == 6
    assert upgrades.require("0:1").base_cost == 100000
    assert upgrades.require("0:0").can_marbleize
    assert not upgrades.require("0:1").can_marbleize


def test_a_cosmo_upgrade_does_not_carry_its_constant_column(
    tmp_build: BuildVersion,
) -> None:
    # Column 1 is the literal 0 on all 33 rows and nothing reads it. Carrying it
    # would put a column that identifies nothing into the export, where it reads
    # as data.
    upgrades = CosmoUpgradeRepo.load(
        tmp_build(
            CosmoUpgrades=[[["25", "0", "Monumental_Vibes", "All_of_your"]]],
            HolesInfo=[[]] * 56,
        )
    )

    assert "x1" not in upgrades.require("0:0").model_dump()
    assert upgrades.require("0:0").bonus_per_level == 25


def test_a_cosmo_upgrade_carries_its_groups_enhance_cap(tmp_build: BuildVersion) -> None:
    # `EnhanceMaxLV` reads `HolesInfo[56 + group][index]`: the second group's
    # caps are entry 57, not entry 56 at the group's offset.
    upgrades = CosmoUpgradeRepo.load(
        tmp_build(
            CosmoUpgrades=[
                [["25", "0", "A", "a"]],
                [["25", "0", "B", "b"], ["25", "0", "C", "c"]],
            ],
            HolesInfo=[[]] * 56 + [["3"], ["4", "2"]],
        )
    )

    assert upgrades.require("0:0").enhance_max_level == 3
    assert upgrades.require("1:1").enhance_max_level == 2


def test_an_arcade_amount_that_is_a_phrase_survives(tmp_build: BuildVersion) -> None:
    # `50xLV` is what the game writes where a payout scales with a level.
    # Coercing the column to a number would read it as 50 or as nothing.
    rewards = ArcadeRewardRepo.load(
        tmp_build(ArcadeRewardPossibilities=[[["a0", "1", "25"], ["a8", "50xLV", "41.7"]]])
    )

    assert rewards.require("0:a8").amount == "50xLV"


def test_a_stamp_bonus_key_is_keyed_by_book_and_position(
    tmp_build: BuildVersion,
) -> None:
    # `Filler` appears in more than one book. Keying on the word would keep one
    # of them and report the rest as duplicates of something they are not.
    keys = StampBonusIndexRepo.load(
        tmp_build(StampBonusIndex=[["BaseDmg", "Filler"], ["MinCap", "Filler"], []])
    )

    assert len(keys.items()) == 4


def test_two_bags_carrying_the_same_things_both_survive(
    tmp_build: BuildVersion,
) -> None:
    # Bags 3 and 8 list the same pair on 1.20c. Keying on the contents would
    # lose one, and the number is what the game's capacity values are stored
    # against.
    bags = CarryCapacityRepo.load(
        tmp_build(CarryCapItemNames=[["Ores"], ["Monster_Parts"], ["Monster_Parts"]])
    )

    assert [bag.index for bag in bags.as_list] == [0, 1, 2]


def test_the_death_note_numbers_its_worlds_from_one(tmp_build: BuildVersion) -> None:
    # The section's first list is world 1. Publishing the list position instead
    # would put every monster one world early.
    mobs = DeathNoteMonsterRepo.load(tmp_build(DeathNoteMobs=[["mushG"], ["jarSand"]]))

    assert [(one.world, one.monster) for one in mobs.as_list] == [
        (1, "mushG"),
        (2, "jarSand"),
    ]


def test_a_talent_enhancement_keeps_the_talent_id_the_game_wrote(
    tmp_build: BuildVersion,
) -> None:
    # Eleven of 680 talents have one. Numbering by position would file the first
    # under talent 0, which is a real and different talent.
    enhancements = TalentEnhancementRepo.load(
        tmp_build(TalentEnhDisp={"318": "Plunderous_mobs", "35": "Lucky_Charms"})
    )

    assert [one.talent for one in enhancements.as_list] == [35, 318]


def test_a_named_list_carries_the_position_the_game_stores(
    tmp_build: BuildVersion,
) -> None:
    # An obol's rarity reaches the item tables as the number. Publishing the
    # words in order without the number leaves nothing able to resolve one.
    rarities = ObolRarityRepo.load(tmp_build(ObolRarities=["Bronze", "Silver"]))

    assert [(one.index, one.name) for one in rarities.as_list] == [
        (0, "Bronze"),
        (1, "Silver"),
    ]


def test_an_unnamed_item_carries_nothing_rather_than_its_own_id(
    tmp_build: BuildVersion,
) -> None:
    # A build that ships no item definitions names no items, and the field says
    # so. Repeating the id back would hide a visible gap behind something that
    # reads like an answer, and the id is already in `item`.
    notes = ItemEquipNoteRepo.load(
        tmp_build(ItemEquipDesc={"Trophy2": "One_in_a_million"})
    )

    assert notes.require("Trophy2").display_name is None


def test_a_rung_past_the_hues_a_build_ships_has_no_hue(tmp_build: BuildVersion) -> None:
    monsters = RiftMonsterRepo.load(tmp_build(RiftStuff=rift(hues=["80", "80"])))

    assert [one.hue for one in monsters.as_list] == [80, 80, None]
