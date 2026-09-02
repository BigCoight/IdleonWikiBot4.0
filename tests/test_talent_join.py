"""A talent is one row, joined from three tables that key it three ways.

The join is by name against the attack-move table and by id against the
enhancement table, and neither shares a key with the talent table. What these
defend is that the join is exact: a name join that silently matches a seventh of
what is there looks like a correct join over a game that ships less than it does.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

import pytest

from idleonwikibot.repos.talent.active_talent_repo import ActiveTalentRepo, move_key
from idleonwikibot.repos.talent.talent_repo import TalentRepo
from idleonwikibot.repos.version import Version

BuildVersion = Callable[..., Version]

#: One move, as `scripts.CustomMaps` ships it: every field the repository reads.
MOVE = {
    "K": 1.1,
    "D": 1.3,
    "s": 1,
    "inputReq": 0,
    "cooldown": 5,
    "castTime": 0.45,
    "manaCost": 5,
    "AFKrange": 125,
    "AFKtype": "projectile",
    "AFKactivity": 0,
}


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


def talents(build: BuildVersion, **extra: object) -> TalentRepo:
    version = build(
        TalentIconNames=["FIST_OF_RAGE", "LUCKY_CLOVER"],
        TalentDescriptions=[[["hits things"], [], ["+{ damage"]], [[], [], []]],
        **{"scripts.CustomMaps": {}, "TalentEnhDisp": {}, **extra},
    )
    repo: TalentRepo = TalentRepo.load(version)
    return repo


def test_a_move_is_joined_to_its_talent_by_name(build: BuildVersion) -> None:
    repo = talents(build, **{"scripts.CustomMaps": {"FIST_OF_RAGE": MOVE}})
    assert repo.require("0").active is not None
    assert repo.require("0").active.cooldown == 5  # type: ignore[union-attr]


def test_the_join_survives_the_underscores_both_tables_write(
    build: BuildVersion,
) -> None:
    # Two spellings break this join and both are silent. `TalentIconNames` says
    # `FIST_OF_RAGE`, the move table says the same, and the move is keyed with
    # spaces -- joining on the raw name matches 13 of the game's 93 instead of
    # 92. And a talent's name reaches the join title-cased for display, so case
    # has to level too.
    assert move_key("FIST_OF_RAGE") == "FIST OF RAGE"
    assert move_key("Fist Of Rage") == "FIST OF RAGE"
    repo = talents(build, **{"scripts.CustomMaps": {"FIST_OF_RAGE": MOVE}})
    assert repo.require("0").active is not None


def test_a_talent_with_no_move_says_so_rather_than_carrying_an_empty_one(
    build: BuildVersion,
) -> None:
    # Most talents are passive. An empty move block would read as a move whose
    # cooldown is zero.
    repo = talents(build, **{"scripts.CustomMaps": {"FIST_OF_RAGE": MOVE}})
    assert repo.require("1").active is None


def test_a_move_no_talent_is_named_after_is_reported(build: BuildVersion) -> None:
    # The reason `ActiveTalentRepo` still writes a file of its own: on 1.20d one
    # of its 93 rows matches no talent, and a merge that loses a row is not a
    # merge. Counting these silently would let a patch detach a dozen moves and
    # still look joined.
    version = build(
        TalentIconNames=["FIST_OF_RAGE"],
        TalentDescriptions=[[[], [], []]],
        TalentEnhDisp={},
        **{"scripts.CustomMaps": {"FROM_DOWNTOWN": MOVE}},
    )
    TalentRepo.load(version)
    assert any("FROM DOWNTOWN" in one for one in version.warnings)


def test_an_enhancement_is_joined_to_its_talent_by_id(build: BuildVersion) -> None:
    repo = talents(build, TalentEnhDisp={"1": "also gives skill exp"})
    assert repo.require("1").enhancement == "also gives skill exp"
    assert repo.require("0").enhancement == ""


def test_the_three_tables_it_joins_are_still_published_themselves() -> None:
    # The parent is added, never substituted. Each of the three answers a
    # question of its own -- the attack moves keyed by move name are what a
    # reader with a move in hand has -- and a consumer importing one by name
    # keeps working.
    from idleonwikibot.repos.talent.talent_detail_repo import TalentDetailRepo
    from idleonwikibot.repos.talent.talent_enhancement_repo import (
        TalentEnhancementRepo,
    )

    joined = set(TalentRepo.dependencies().values())
    assert {TalentDetailRepo, ActiveTalentRepo, TalentEnhancementRepo} <= joined
