"""Tests for four repositories that read two sections side by side.

The second section is never more of the same: it is a different table describing
the same things from another angle -- where the interface draws a star sign,
how many artifacts an island holds, the order the tome lists its lines in. So
the interesting question in each port is *how the two are joined*, and every
test below pins one join.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

import pytest

from idleonwikibot.repos.dungeons.dungeon_passive_repo import DungeonPassiveRepo
from idleonwikibot.repos.misc.star_sign_repo import StarSignRepo
from idleonwikibot.repos.misc.tome_line_repo import TomeLineRepo
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.world5.sailing_island_repo import SailingIslandRepo

BuildVersion = Callable[..., Version]


@pytest.fixture
def build(tmp_path: Path) -> BuildVersion:
    def make(**sections: object) -> Version:
        directory = tmp_path / "1.00"
        directory.mkdir(parents=True, exist_ok=True)
        for name, payload in sections.items():
            directory.joinpath(f"{name}.json").write_text(
                json.dumps(payload), encoding="utf-8"
            )
        return Version("1.00", tmp_path)

    return make


def island(distance: str = "25", clouds: str = "1.2") -> list[str]:
    return ["Sahara", distance, "0", "-1", "-1", "10", clouds, "0,0", "2"]


class TestDungeonPassives:
    def test_the_section_is_the_source_and_the_key(self, build: BuildVersion) -> None:
        # Two sections of identical shape. Which source a passive comes from is
        # the section it sits in and nothing else, so it is the key rather than
        # a column repeated on every row.
        row = ["Max@HP", "50", "80", "decay", "_", "HP"]
        version = build(DungPassiveStats=[row], DungPassiveStats2=[row])
        sets = DungeonPassiveRepo.load(version)
        assert set(sets.by_key) == {"Dungeon", "Flurbo"}

    def test_the_games_line_break_is_not_part_of_the_name(
        self, build: BuildVersion
    ) -> None:
        # `Max@HP` is one bonus shown on two lines, not two words joined by a
        # symbol.
        version = build(
            DungPassiveStats=[["Max@HP", "50", "80", "decay", "_", "HP"]],
            DungPassiveStats2=[],
        )
        passives = DungeonPassiveRepo.load(version).require("Dungeon").passives
        assert str(passives[0].effect) == "Max HP"


class TestIslands:
    def test_the_two_sections_are_joined_by_position(
        self, build: BuildVersion
    ) -> None:
        version = build(
            IslandInfo=[island(), island("100")],
            IslandInfobox=[[144, 65, 4, 239], [1, 2, 9, 3]],
            SailingMapPaths=[[[195, 111], [202, 199]], [[195, 111], [188, 290]]],
        )
        islands = SailingIslandRepo.load(version)
        assert islands.require("Safari Island").artifacts == 4
        assert islands.require("Beachy Coast").artifacts == 9

    def test_the_first_column_is_not_read(self, build: BuildVersion) -> None:
        # All 17 rows carry the same literal `Sahara`, so the column identifies
        # nothing; repeating it on every row would look like data. A row past the
        # end of the name list is numbered rather than taking that label.
        version = build(IslandInfo=[island()] * 18, IslandInfobox=[[0, 0, 0]] * 18,
            SailingMapPaths=[[[195, 111]]] * 18,
        )
        islands = SailingIslandRepo.load(version)
        assert "Sahara" not in islands.by_key
        assert "The Maw" in islands.by_key
        assert "Island 17" in islands.by_key

    def test_the_column_that_is_not_a_number_keeps_its_text(
        self, build: BuildVersion
    ) -> None:
        # Two of the 17 rows read `4.6.3` and `9.11`, so a numeric type
        # swallows both.
        version = build(IslandInfo=[island(clouds="4.6.3")],
            IslandInfobox=[[0, 0, 0]],
            SailingMapPaths=[[[195, 111]]],
        )
        assert SailingIslandRepo.load(version).require("Safari Island").clouds_revealed == "4.6.3"


    def test_the_map_centre_and_the_dock_come_from_the_other_two_sections(
        self, build: BuildVersion
    ) -> None:
        # `IslandInfo` column 7 looks like a position and is not one: it is
        # `0,0` for the first island and one copied pair for the last three. The
        # screen tests the mouse against `IslandInfobox` columns 3-4, and a boat
        # docks at the last point of its route.
        version = build(
            IslandInfo=[island()],
            IslandInfobox=[[144, 65, 4, 239, 232, 0, 0]],
            SailingMapPaths=[[[195, 111], [202, 199]]],
        )
        safari = SailingIslandRepo.load(version).require("Safari Island")
        assert (safari.map_x, safari.map_y) == (239, 232)
        assert (safari.dock_x, safari.dock_y) == (202, 199)
        assert safari.position == "0,0"

    def test_a_row_short_of_the_centre_has_none_rather_than_zero(
        self, build: BuildVersion
    ) -> None:
        # Zero is a place on the map; a missing column is not.
        version = build(
            IslandInfo=[island()], IslandInfobox=[[0, 0, 4]], SailingMapPaths=[[]]
        )
        safari = SailingIslandRepo.load(version).require("Safari Island")
        assert safari.map_x is None and safari.dock_x is None


class TestStarSigns:
    def test_the_join_is_on_the_index_the_game_writes(
        self, build: BuildVersion
    ) -> None:
        # `SSignInfoUI` names the sign it describes in its first column, so the
        # join uses that rather than assuming the two sections are in step.
        version = build(
            StarSigns=[["The_Buff_Guy", "+1%_Total_Damage", "_", "_"], ["Second", "x", "_", "_"]],
            SSignInfoUI=[["1", "10", "20", "0", "5"], ["0", "48", "82", "0", "0"]],
        )
        signs = StarSignRepo.load(version)
        assert (signs.require("The Buff Guy").x, signs.require("The Buff Guy").y) == (48, 82)
        assert signs.require("Second").cost == 5
        # The row is where the chart draws the sign, and not its index.
        assert signs.require("The Buff Guy").interface_row == 1
        assert signs.require("Second").interface_row == 0

    def test_a_sign_with_no_interface_row_is_reported_not_raised(
        self, build: BuildVersion
    ) -> None:
        # A `next(filter(...))` over the second section raises StopIteration
        # and takes the whole build down.
        version = build(
            StarSigns=[["Lonely", "+1%_Damage", "_", "_"]], SSignInfoUI=[]
        )
        signs = StarSignRepo.load(version)
        assert signs.require("Lonely").bonuses == ["+1% Damage"]
        assert any("no SSignInfoUI row" in problem for problem in version.warnings)

    def test_the_bonus_lines_stay_a_list(self, build: BuildVersion) -> None:
        # Joined with spaces they are one string that cannot be split again.
        # The game's blank `_` pads the unused slots and is left out.
        version = build(
            StarSigns=[["Two", "+1%_Damage", "+3_STR", "_"]],
            SSignInfoUI=[["0", "1", "2", "3", "4"]],
        )
        assert StarSignRepo.load(version).require("Two").bonuses == [
            "+1% Damage",
            "+3 STR",
        ]


class TestTome:
    def test_the_interface_order_comes_from_the_second_section(
        self, build: BuildVersion
    ) -> None:
        version = build(
            Tome=[
                ["First", "10", "0", "1000", "filler", "desc"],
                ["Second", "20", "2", "2000", "filler", "desc"],
            ],
            NinjaInfo=[[]] * 32 + [["1", "0"]],
        )
        tome = TomeLineRepo.load(version)
        assert tome.require("First").ui_position == 1
        assert tome.require("Second").ui_position == 0

    def test_a_line_the_interface_does_not_list_goes_after_the_listed_ones(
        self, build: BuildVersion
    ) -> None:
        # Not at zero, which would collide with the first listed line.
        version = build(
            Tome=[["Only", "10", "0", "1000", "filler", "desc"]],
            NinjaInfo=[[]] * 32 + [[]],
        )
        assert TomeLineRepo.load(version).require("Only").ui_position == 0

    def test_a_scaling_number_nobody_knows_is_reported_but_kept(
        self, build: BuildVersion
    ) -> None:
        # The shape is not named, because naming one this does not know would
        # say how the score is computed on no evidence. The line itself stays:
        # its name, quantity and total are the game's either way, and dropping
        # it takes a metric off the page altogether -- which is the one thing
        # a reader would not notice.
        version = build(
            Tome=[["Odd", "10", "9", "1000", "filler", "desc"]],
            NinjaInfo=[[]] * 32 + [[]],
        )
        tome = TomeLineRepo.load(version)
        line = tome.require("Odd")
        assert str(line.scaling) == ""
        assert line.scaling_id == 9
        assert line.key_quantity == 10
        assert any("scaling type" in problem for problem in version.warnings)

    def test_the_tooltip_glyph_is_taken_out_of_a_name(
        self, build: BuildVersion
    ) -> None:
        # An icon the interface draws, not a word anybody reads.
        version = build(
            Tome=[["Button_Presses_膛", "10", "0", "1000", "filler", "d"]],
            NinjaInfo=[[]] * 32 + [[]],
        )
        assert TomeLineRepo.load(version).require("Button Presses").name == "Button Presses"

    def test_a_line_explains_itself_unless_its_text_is_filler(self, build: BuildVersion) -> None:
        version = build(
            Tome=[
                ["Score", "10", "0", "1000", "filler", "Your_Tome_Score_of_#_PTS"],
                ["Told", "10", "0", "1000", "filler", "Counts_every_one."],
                ["Silent", "10", "0", "1000", "filler", "filler"],
            ],
            NinjaInfo=[[]] * 32 + [[]],
        )
        tome = TomeLineRepo.load(version)
        assert str(tome.require("Told").explanation) == "Counts every one."
        assert str(tome.require("Silent").explanation) == ""

    def test_the_first_line_s_text_is_the_score_banner_not_an_explanation(self, build: BuildVersion) -> None:
        # The screen fills its # and $ from the player's own score.
        version = build(
            Tome=[["Score", "10", "0", "1000", "filler", "Your_Tome_Score_of_#_PTS"]],
            NinjaInfo=[[]] * 32 + [[]],
        )
        assert str(TomeLineRepo.load(version).require("Score").explanation) == ""
