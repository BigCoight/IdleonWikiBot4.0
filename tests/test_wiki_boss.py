"""``Module:Bosses/data.json``: the boss fights, world-boss spawns and showdowns, on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.enemies.bosses.boss_entry_repo import (
    BossEntryRepo,
    ShowdownsRepo,
)
from idleonwikibot.subjects.enemies.boss import Bosses, BossShown, ShowdownsShown


@pytest.fixture(scope="module")
def data(cut: Callable[..., Version]) -> dict[str, Any]:
    page = Bosses(Source.for_version(build := cut()), build.version).page()
    return dict(json.loads(page.text)["_tables"])


def boss(data: dict[str, Any], page: str) -> dict[str, Any]:
    return next(one for one in data["bosses"]["rows"] if one["page"] == page)


def test_draws_six_bosses_and_four_world_bosses(data: dict[str, Any]) -> None:
    assert [one["page"] for one in data["bosses"]["rows"]] == [
        "Amarok", "Efaunt", "Chizoar", "Massive Troll", "Kattlekruk", "Emperor"]
    assert sorted(one["name"] for one in data["worldBosses"]["rows"]) == [
        "Demented Spiritlord", "Dilapidated Slush", "Domeo Magmus", "Mutated Mush"]


def test_amarok_s_normal_difficulty_is_the_fight_s(data: dict[str, Any]) -> None:
    normal = boss(data, "Amarok")["difficulties"][0]
    assert (normal["health"], normal["defence"], normal["exp"], normal["keys"]) == (60000, 5, 15000, 1)
    assert [one["damage"] for one in normal["attacks"]] == [50, 70, 50, 35, 100, 150, 90]
    # The game ships no attack names; the wiki's are notes on Data:Boss Notes.
    assert all("name" not in attack for attack in normal["attacks"])
    assert "attackNames" not in boss(data, "Amarok")
    assert boss(data, "Amarok")["keyItem"] == {"item": "Key1", "name": "Forest Villa Key"}


def test_kattlekruk_s_health_is_the_row_times_the_multiplier(data: dict[str, Any]) -> None:
    kattlekruk = boss(data, "Kattlekruk")
    assert [one["health"] for one in kattlekruk["difficulties"]] == [1e11, 2.5e12, 1e15]
    assert kattlekruk["hit"]["kind"] == "minions" and kattlekruk["hit"]["damage"] == 25000
    assert all(not one["attacks"] for one in kattlekruk["difficulties"])


def test_the_emperor_has_one_difficulty_and_no_defence_exp_or_keys(data: dict[str, Any]) -> None:
    emperor = boss(data, "Emperor")
    assert [one["id"] for one in emperor["difficulties"]] == ["Boss6A"]
    only = emperor["difficulties"][0]
    assert (only["health"], only["defence"], only["exp"], only["keys"]) == (135e12, None, None, None)
    assert emperor["hit"] == {"kind": "share", "share": 0.1, "cap": 9999999, "heal": 0.02}
    assert emperor["keyItem"] is None


def test_the_troll_s_hit_ends_the_round(data: dict[str, Any]) -> None:
    assert boss(data, "Massive Troll")["hit"] == {"kind": "round"}


def test_the_slush_schedule_matches_the_wiki_s_typed_days(data: dict[str, Any]) -> None:
    slush = next(one for one in data["worldBosses"]["rows"] if one["id"] == "mini3a")
    assert [one["days"] for one in slush["schedule"]] == [4, 7, 11, 16, 22, 29, 38, 47, 58, 69]


def test_the_showdowns_cover_two_reward_cycles(data: dict[str, Any]) -> None:
    showdowns = data["values"]["values"]["showdowns"]
    assert (showdowns["cycle"], len(showdowns["rows"])) == (48, 96)
    first, second = showdowns["rows"][:2]
    assert (first["health"], first["reward"]) == (135e12, "1.30x Ninja Stealth")
    assert second["health"] == pytest.approx(135e12 * 1.52)
    assert showdowns["rows"][48]["reward"] == first["reward"]
    # Each reward once, by times awarded: every showdown of a cycle awards one.
    bonuses = showdowns["bonuses"]
    assert sum(one["perCycle"] for one in bonuses) == 48
    assert bonuses[0] == {
        "text": "}x Ninja Stealth", "perCycle": 9, "curve": {"kind": "add", "per": 30, "counter": "award"}}


def test_labels_and_rewards_are_the_game_s_words(cut: Callable[..., Version]) -> None:
    source = Source.for_version(cut())
    troll, emperor = (source.repo(BossEntryRepo).get(prefix) for prefix in ("Boss4", "Boss6"))
    assert troll is not None and emperor is not None
    # Labelled with what the game's names add to the boss's; the first is the wiki's.
    assert [one.label for one in BossShown.of(troll, source).difficulties] == ["Normal", "Chaotic", "Blitzkrieg"]
    assert [one.label for one in BossShown.of(emperor, source).difficulties] == ["Normal"]
    # A reward is filled as the game's screen fills it: ``}`` the multiplier, ``$`` and ``{`` the value.
    showdowns = source.repo(ShowdownsRepo).get("showdowns")
    assert showdowns is not None
    rewards = set(ShowdownsShown.of(showdowns, source).rewards)
    assert {"1.30x Ninja Stealth", "20% cheaper Farming Upgrades", "+1 Opals"} <= rewards
