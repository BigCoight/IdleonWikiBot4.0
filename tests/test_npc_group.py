"""Tests for the NPC group.

Neither half of this is read from text. The extractor evaluates the game's own
`addLine_` calls, and
what the wiki knew is written down in an override anyone can edit.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

import pytest

from idleonwikibot.models.common.component import reward_kind
from idleonwikibot.models.enums.component_kind import ComponentKind
from idleonwikibot.repos.npc.npc_head_repo import NpcHeadRepo
from idleonwikibot.repos.npc.npc_repo import NpcRepo
from idleonwikibot.repos.npc.quest_name_repo import QuestNameRepo
from idleonwikibot.repos.overrides import load
from idleonwikibot.repos.version import Version

BuildVersion = Callable[..., Version]

#: The map tables `NpcRepo` joins to for a placement. Empty unless a test says
#: otherwise: an NPC placed nowhere still has its dialogue, and a fixture that
#: left these out would fail every test here on the join rather than on the
#: thing it is checking.
MAP_SECTIONS: dict[str, object] = {
    "MapName": [],
    "MapDispName": [],
    "MapMainNPC": [],
    "MapAFKtargetSide": [],
    "SceneTransitions": [],
    "SceneNPCnodes": [],
}


@pytest.fixture
def build(tmp_path: Path) -> BuildVersion:
    def make(**sections: object) -> Version:
        directory = tmp_path / "1.00"
        directory.mkdir(parents=True, exist_ok=True)
        for name, payload in {**MAP_SECTIONS, **sections}.items():
            directory.joinpath(f"{name.replace('__', '.')}.json").write_text(
                json.dumps(payload), encoding="utf-8"
            )
        return Version("1.00", tmp_path)

    return make


def line(kind: str, **args: object) -> dict[str, object]:
    return {
        "kind": kind,
        "args": [{"DialogueText": "text", "NextIndex": 1, **args}],
    }


class TestQuestNames:
    def test_a_two_digit_difficulty_is_not_truncated(self, build: BuildVersion) -> None:
        # Reading `diff[0]` -- the first *character* -- publishes the three
        # quests at difficulty 10 as difficulty 1.
        version = build(
            SceneNPCquestInfo=[["Royal_Bidding", "Royal_Worm", "10", "32"]],
            SceneNPCquestOrder=["Royal_Worm3"],
            QuestsToRECLAIM=[],
        )
        assert QuestNameRepo.load(version).require("Royal Worm32").difficulty == 10

    def test_a_stray_letter_after_the_number_is_ignored(
        self, build: BuildVersion
    ) -> None:
        # One row of the section reads `4f` where every other reads a number.
        version = build(
            SceneNPCquestInfo=[["Rhyming", "Loominadi", "4f", "3"]],
            SceneNPCquestOrder=["Loominadi2"],
            QuestsToRECLAIM=[],
        )
        assert QuestNameRepo.load(version).require("Loominadi3").difficulty == 4

    def test_the_games_padding_row_is_left_out(self, build: BuildVersion) -> None:
        version = build(
            SceneNPCquestInfo=[["f", "f", "f", "f"]],
            SceneNPCquestOrder=["Blank"],
            QuestsToRECLAIM=[],
        )
        assert not QuestNameRepo.load(version).as_list


class TestRewardKinds:
    @pytest.mark.parametrize(
        ("item", "kind"),
        [
            ("COIN", ComponentKind.Coin),
            ("Experience0", ComponentKind.Experience),
            ("SmithingRecipes1", ComponentKind.Recipe),
            ("TalentBook1", ComponentKind.Talent),
            ("MaxCapBagT1", ComponentKind.Item),
            # Guards against a prefix match swallowing an ordinary item whose
            # name merely starts the same way.
            ("Experiment", ComponentKind.Item),
            ("ExpBalloon1", ComponentKind.Item),
        ],
    )
    def test_a_reward_is_classified_by_the_name_the_game_writes(
        self, item: str, kind: ComponentKind
    ) -> None:
        assert reward_kind(item) is kind


class TestNpcs:
    def test_a_quest_is_identified_by_its_line_not_its_title(
        self, build: BuildVersion
    ) -> None:
        # Keying quests on the title and falling back to the word `Filler`
        # when a line has none makes two unnamed quests on one NPC collide.
        # A boss attack is identified the same way, by its number.
        version = build(
            scripts__DialogueDefinitions={
                "Woodsman": [
                    line("addLine_None"),
                    line(
                        "addLine_ItemsAndSpaceRequired",
                        ItemTypeReq=["OakTree"],
                        ItemNumReq=[3],
                        ConsumeItems=True,
                        InventorySpacesNeeded=1,
                        NoSpaceIndex=3,
                        Rewards=["COIN", 100],
                        QuestName="Woodsman1",
                    ),
                ]
            },
            scripts__DialogueDefinitions2={},
            SceneNPCquestInfo=[],
            SceneNPCquestOrder=[],
            QuestsToRECLAIM=[],
            RANDOlist=[],
        )
        npc = NpcRepo.load(version).require("Woodsman")
        assert [q.index for q in npc.quests] == [1]
        assert npc.quests[0].internal_name == "Woodsman1"
        assert npc.quests[0].name == ""

    def test_the_whole_script_is_kept_alongside_the_quests(
        self, build: BuildVersion
    ) -> None:
        version = build(
            scripts__DialogueDefinitions={
                "Sprout": [line("addLine_None"), line("addLine_None", NextIndex=2)]
            },
            scripts__DialogueDefinitions2={},
            SceneNPCquestInfo=[],
            SceneNPCquestOrder=[],
            QuestsToRECLAIM=[],
            RANDOlist=[],
        )
        npc = NpcRepo.load(version).require("Sprout")
        assert (len(npc.dialogue), len(npc.quests)) == (2, 0)
        assert npc.dialogue[1].next_index == 2

    def test_a_title_does_not_make_a_line_a_quest(self, build: BuildVersion) -> None:
        # Two lines that are not quests carry a title in SceneNPCquestInfo --
        # Scripticus's `Git Gud` and Desert Davey's task-board introduction.
        version = build(
            scripts__DialogueDefinitions={"Scripticus": [line("addLine_None")]},
            scripts__DialogueDefinitions2={},
            SceneNPCquestInfo=[["Git_Gud", "Scripticus", "1", "0"]],
            SceneNPCquestOrder=["Scripticus1"],
            QuestsToRECLAIM=[],
            RANDOlist=[],
        )
        npc = NpcRepo.load(version).require("Scripticus")
        assert str(npc.dialogue[0].name) == "Git Gud"
        assert not npc.quests

    def test_a_custom_condition_of_the_wrong_width_is_reported(
        self, build: BuildVersion
    ) -> None:
        version = build(
            scripts__DialogueDefinitions={
                "Sprout": [
                    line(
                        "addLine_Custom",
                        CustomType="Sprout1",
                        CustomArray=[["Kills:", "30", "GreaterEqual"]],
                        ConsumeItems=False,
                        InventorySpacesNeeded=0,
                        NoSpaceIndex=0,
                        Rewards=[],
                        QuestName="Sprout1",
                    )
                ]
            },
            scripts__DialogueDefinitions2={},
            SceneNPCquestInfo=[],
            SceneNPCquestOrder=[],
            QuestsToRECLAIM=[],
            RANDOlist=[],
        )
        npc = NpcRepo.load(version).require("Sprout")
        assert not npc.quests[0].custom_requirements
        assert any("a condition is 4" in p for p in version.warnings)


class TestNpcHeads:
    def test_the_joke_is_rolled_from_the_name_and_is_stable(
        self, build: BuildVersion
    ) -> None:
        # Rolled once with an unseeded generator, values survive only in
        # whatever was published from them. An NPC with no entry
        # gets one seeded on its own name, so every run agrees.
        version = build(RANDOlist=[])
        first = NpcHeadRepo.load(version)
        second = NpcHeadRepo.load(build(RANDOlist=[]))
        names = set(first.by_key) & set(second.by_key)
        assert names
        for name in list(names)[:20]:
            assert first.require(name).star_sign == second.require(name).star_sign

    def test_a_recorded_joke_field_is_carried_and_a_missing_one_rolled(
        self, build: BuildVersion
    ) -> None:
        # The joke fields are the wiki's: the table records the values its
        # pages carry, and an NPC with none recorded has them rolled.
        version = build(RANDOlist=[])
        heads = NpcHeadRepo.load(version)
        entries = {one["name"]: one for one in load("npc_heads").get("npc", [])}
        bellows = heads.require("Bellows")
        assert (bellows.star_sign, bellows.mothers_maiden_name) == ("Leo", "Lawless")
        assert bellows.birth_weight == entries["Bellows"]["birth_weight"]
        for head in heads.as_list:
            assert head.star_sign
            assert head.mothers_maiden_name
            assert head.birth_weight

    def test_an_npc_nothing_records_still_has_the_joke(
        self, build: BuildVersion
    ) -> None:
        heads = NpcHeadRepo.load(build(RANDOlist=[]))
        stranger = heads.for_npc("Nobody Recorded This One")
        assert stranger.star_sign and stranger.mothers_maiden_name and stranger.birth_weight
        assert stranger == heads.for_npc("Nobody Recorded This One")


def test_the_quest_order_names_the_same_quests_the_dialogue_does(
    extracted: Callable[..., Version],
) -> None:
    # `SceneNPCquestOrder` is 349 long, the same as the quest-info table, and its
    # nth entry is the internal name of the quest the nth row describes. That is
    # the string `NpcRepo` already carries, so the join is exact rather than
    # positional -- and it is exact in both directions on 1.20a.
    #
    # The two extras are the two dialogue lines that carry a quest title without
    # being quests: Scripticus's `Git Gud` and Desert Davey's task-board
    # introduction. A title does not make a line a quest.
    built = extracted("1.20a")
    titled = {q.internal_name for q in QuestNameRepo.load(built).as_list}
    asked = {q.internal_name for n in NpcRepo.load(built).as_list for q in n.quests}

    assert asked <= titled, sorted(asked - titled)
    assert titled - asked == {"Scripticus1", "Desert_Davey1"}


def test_a_quest_carries_the_level_its_npc_asks_for(extracted: Callable[[str], Version]) -> None:
    # The gate leads to the quest directly (Omar) or through a line that asks nothing (Hamish).
    npcs = {str(one.name): one for one in NpcRepo.load(extracted("1.22")).as_list}
    omar = [(quest.level_requirement, quest.level_type) for quest in npcs["Omar Da Ogar"].quests]
    assert omar[:3] == [(None, None), (35, 4), (40, 4)]
    hamish = [(quest.level_requirement, quest.level_type) for quest in npcs["Hamish"].quests]
    assert hamish[2] == (7, 3)
