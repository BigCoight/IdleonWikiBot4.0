"""The Caverns' repositories: the `HolesInfo` lists the wiki's pages read.

Each repository is checked on the real 1.22 sections for its row count and for
one row the wiki's own table can be read against, and the rules that decide a
row's shape are checked on small literal sections.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.models._core.types import GameText, shipped
from idleonwikibot.overrides.constants.world_5.the_caverns import GAMBIT_CHOOSABLE_MARK
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_5.the_caverns.bolaia_studies.bolaia_study_repo import (
    BolaiaStudyRepo,
)
from idleonwikibot.repos.world_5.the_caverns.cove_upgrade_repo import CoveUpgradeRepo
from idleonwikibot.repos.world_5.the_caverns.gambit.gambit_bonus_repo import (
    GambitBonusRepo,
)
from idleonwikibot.repos.world_5.the_caverns.jar_collectibles.jar_collectible_repo import (
    JarCollectibleRepo,
)
from idleonwikibot.repos.world_5.the_caverns.jar_collectibles.jar_type_repo import (
    JarTypeRepo,
)
from idleonwikibot.repos.world_5.the_caverns.measurements.measurements import Measurement
from idleonwikibot.repos.world_5.the_caverns.monuments.bravery_script import (
    BraveryEnemyRepo,
    BraveryScriptRepo,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.justice_cases import (
    JusticeCaseRepo,
    JusticeCases,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.monument_reward_repo import (
    MonumentRewardRepo,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.monument_unlock_repo import (
    MonumentUnlockRepo,
)
from idleonwikibot.repos.world_5.the_caverns.schematics import SchematicRepo
from idleonwikibot.repos.world_5.the_caverns.the_bell.bell_method_repo import (
    BellMethodRepo,
)
from idleonwikibot.repos.world_5.the_caverns.the_den.den_amplifier_repo import (
    DenAmplifierRepo,
)
from idleonwikibot.repos.world_5.the_caverns.the_harp.harp_string_repo import (
    HarpStringRepo,
)
from idleonwikibot.repos.world_5.the_caverns.the_well.well_sediment_repo import (
    WellSedimentRepo,
)

BuildVersion = Callable[..., Version]


@pytest.fixture(scope="module")
def v122(cut: Callable[..., Version]) -> Version:
    return cut(0)


def raw(text: Any) -> str:
    """The game's own spelling of a text field, underscores and all."""
    assert isinstance(text, GameText)
    return text.raw


def holes(**at: list[Any]) -> list[list[Any]]:
    """A `HolesInfo` of empty entries, with the given ones filled in."""
    entries: list[list[Any]] = [[] for _ in range(77)]
    for index, values in at.items():
        entries[int(index.removeprefix("e"))] = values
    return entries


class TestOnTheGame:
    def test_sediments(self, v122: Version) -> None:
        sediments = WellSedimentRepo.load(v122).as_list
        assert len(sediments) == 10
        # The wiki: Goldust, "Clear 50 Rock Layer".
        assert sediments[1].rocks_to_clear == 50

    def test_amplifiers(self, v122: Version) -> None:
        amplifiers = DenAmplifierRepo.load(v122).as_list
        assert len(amplifiers) == 8
        assert raw(amplifiers[0].name) == "BIGGER_BITE"

    def test_monument_unlocks_are_eight_per_monument(self, v122: Version) -> None:
        unlocks = MonumentUnlockRepo.load(v122)
        justice = unlocks.require("1:0")
        # The wiki's Justice table: "1 || Start with X coins".
        assert (justice.monument_name, justice.hours_required) == ("Justice", 1)
        assert raw(justice.description) == "Start_with_$_coins"

    def test_a_monument_reward_keeps_the_games_line_break(self, v122: Version) -> None:
        # The wiki's page draws `|` as a line break; the readable form drops it,
        # so the page reads `.raw`.
        reward = MonumentRewardRepo.load(v122).require("1:2")
        assert raw(reward.description) == "}x_Artifact|Find_Chance"
        assert reward.value == 500

    def test_bravery_has_one_more_line_than_names(self, v122: Version) -> None:
        enemies = BraveryEnemyRepo.load(v122).as_list
        assert len(enemies) == 25
        assert enemies[-1].name is None
        script = BraveryScriptRepo.load(v122).require("bravery")
        assert (len(script.defeat), len(script.fled)) == (10, 20)
        assert str(script.fled[0]).startswith("Maybe when I was younger")

    def test_harp_strings(self, v122: Version) -> None:
        strings = HarpStringRepo.load(v122).as_list
        assert len(strings) == 7
        assert raw(strings[0].strum_effect) == "Creates_{_of_the_note_you're_tuned_to!"
        assert raw(strings[0].level_bonus) == "+}%_Harp_Note_Gain"
        assert strings[0].level_bonus_per_level == 10

    def test_measurements(self, v122: Version) -> None:
        first = Measurement.load(v122).as_list[0]
        # The wiki: "+% Villager EXP Gain || Tome Score || Mythril".
        assert (str(first.stat), first.cost_resource) == ("TOME SCORE", 3)
        assert (first.base_bonus, first.approaches_cap) == (45, True)

    def test_bell_methods(self, v122: Version) -> None:
        methods = BellMethodRepo.load(v122).as_list
        # `HolesInfo[42]` holds twelve costs; `BellCosts` reads the first six.
        assert len(methods) == 6
        assert raw(methods[1].description) == "+{%_Bell_Clean/hr"

    def test_justice_cases(self, v122: Version) -> None:
        cases = JusticeCases.load(v122).as_list
        assert len(cases) == 90
        assert str(cases[0].npc) == "Little Timmy"
        assert (cases[0].approve_effects, cases[0].approve_check) == ("c-1.h2", "coincheck")

    def test_jars(self, v122: Version) -> None:
        jars = JarTypeRepo.load(v122).as_list
        assert len(jars) == 10
        assert jars[1].bar_image == 3
        collectibles = JarCollectibleRepo.load(v122).as_list
        assert len(collectibles) == 40
        assert (raw(collectibles[0].name), collectibles[0].bonus_per_level) == (
            "ABNORMAL_RUPIE",
            20,
        )

    def test_bolaia_studies_only_the_made_caverns(self, v122: Version) -> None:
        studies = BolaiaStudyRepo.load(v122)
        assert len(studies.as_list) == len(studies.by_key) == 18
        assert all(one.description is not None for one in studies.as_list)
    def test_gambit_bonuses(self, v122: Version) -> None:
        bonuses = GambitBonusRepo.load(v122).as_list
        assert len(bonuses) == 19
        assert bonuses[2].value == 20
        assert bonuses[-1].note is None

    def test_cove_upgrades(self, v122: Version) -> None:
        upgrades = CoveUpgradeRepo.load(v122).as_list
        assert len(upgrades) == 24
        assert (raw(upgrades[0].name), upgrades[0].cost_base) == ("Opal_Find", 7.5)
        assert upgrades[12].page == 1

    def test_a_schematic_is_placed_where_the_order_names_its_row(
        self, v122: Version
    ) -> None:
        # `Cavern_'Porting` is row 2 and `HolesInfo[40]` names row 2 at 4.
        porting = next(one for one in SchematicRepo.load(v122).as_list if str(one.name) == "Cavern 'Porting")
        assert porting.position == 4
        assert (porting.flat_cost_applies, porting.flat_cost) == (True, 60)


class TestRules:
    def test_a_foe_past_the_names_has_no_name(self, tmp_build: BuildVersion) -> None:
        # The game computes that foe's name (`;]_BORED_GAMER_` and a number).
        # Publishing the last name again would give two waves one foe.
        version = tmp_build(HolesInfo=holes(e33=["A"], e34=["a", "b"]))
        enemies = BraveryEnemyRepo.load(version).as_list
        assert [raw(one.name) if one.name else None for one in enemies] == ["A", None]

    def test_a_gambit_note_of_no_is_no_note(self, tmp_build: BuildVersion) -> None:
        version = tmp_build(HolesInfo=holes(e71=["1|0|no|Text", "2|1|A_note|Text"]))
        bonuses = GambitBonusRepo.load(version).as_list
        assert bonuses[0].note is None
        assert raw(bonuses[1].note) == "A_note"
        assert bonuses[1].grows_with_points is True

    def test_a_harp_string_without_its_label_is_refused(
        self, tmp_build: BuildVersion
    ) -> None:
        # Split anywhere else, part of the strum's effect lands in the level bonus.
        version = tmp_build(HolesInfo=holes(e45=["No_label_here"], e47=["1"]))
        assert len(HarpStringRepo.load(version)) == 0
        assert any("LV_bonus" in problem for problem in version.warnings)

    def test_a_justice_case_of_the_wrong_width_is_refused(
        self, tmp_build: BuildVersion
    ) -> None:
        # Fields are read by position: a missing one moves every later field.
        version = tmp_build(HolesInfo=holes(e62=["0|text|c1|h1|c"], e63=["Timmy"]))
        assert len(JusticeCaseRepo.load(version)) == 0
        assert any("5 fields" in problem for problem in version.warnings)

    def test_a_short_holes_info_is_refused(self, tmp_build: BuildVersion) -> None:
        # Reading whatever sits at the index now would publish another table.
        version = tmp_build(HolesInfo=[[] for _ in range(20)])
        assert len(WellSedimentRepo.load(version)) == 0
        assert any("stops short of" in problem for problem in version.warnings)

    def test_monument_blocks_are_eight_and_ten(self, tmp_build: BuildVersion) -> None:
        version = tmp_build(
            HolesInfo=holes(
                e30=["1", "80"],
                e31=[f"u{n}" for n in range(10)],
                e32=[f"r{n}" for n in range(11)],
                e37=[str(n) for n in range(11)],
                e41=["Bravery", "Justice"],
            )
        )
        unlocks = MonumentUnlockRepo.load(version)
        assert raw(unlocks.require("1:1").description) == "u9"
        assert unlocks.require("1:1").hours_required == 80
        assert unlocks.require("0:2").hours_required is None
        rewards = MonumentRewardRepo.load(version)
        assert raw(rewards.require("1:0").description) == "r10"
        assert rewards.require("1:0").monument_name == "Justice"


def test_each_gambit_bonus_is_its_rule_at_the_pages_points(cut: Callable[..., Version]) -> None:
    from idleonwikibot.core.wiki.cost_formula import at
    from idleonwikibot.core.wiki.source import Source
    from idleonwikibot.subjects.world_5.caverns import Caverns

    build = cut(0)
    subject = Caverns(Source.for_version(build), build.version)
    published = subject.declare("gambit", subject.tables()["gambit"])
    assert isinstance(published, dict) and isinstance(published["rows"], list)
    rows = [one for one in published["rows"] if isinstance(one, dict)]
    needs = [float(str(one["points"])) for one in rows]
    assert needs == sorted(needs) and len(set(needs)) == len(needs)
    for one, need in zip(rows, needs, strict=True):
        below, reached, far = (at(str(one["atPoints"]), 0, {"gambitPoints": points}) for points in (need - 1, need, need * 100))
        assert below == 0 and reached > 0
        assert (far > reached) if one.get("growsWithPoints") or one["value"] == 0 else (far == reached)


def test_a_gambit_bonus_keeps_its_choosable_flag_out_of_its_words(newest: Callable[[], Version]) -> None:
    bonuses = GambitBonusRepo.load(newest()).as_list
    assert any(one.choosable for one in bonuses)
    assert not any(GAMBIT_CHOOSABLE_MARK in shipped(one.description) for one in bonuses)
