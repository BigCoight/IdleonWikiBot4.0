"""``Module:MasterclassDrops/data.json`` on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.enemies.masterclass_drops import MasterclassDrops


@pytest.fixture(scope="module")
def drops(cut: Callable[..., Version]) -> dict[str, Any]:
    page = json.loads(MasterclassDrops(Source.for_version(build := cut()), build.version).page().text)
    values: dict[str, Any] = page["_tables"]["drops"]["values"]
    return values


def monster(drops: dict[str, Any], kind: str, name: str) -> dict[str, Any]:
    everyone = [one for world in drops[kind]["worlds"] for one in world["monsters"]] + drops[kind]["unplaced"]
    return next(one for one in everyone if one["name"] == name)


def test_each_class_rolls_as_the_game_rolls(drops: dict[str, Any]) -> None:
    for kind in ("Death Bringer", "Arcane Cultist"):
        assert (drops[kind]["chance"], drops[kind]["most"]) == (0.25, 2)
    frog = monster(drops, "Death Bringer", "Frog")
    assert (frog["area"], frog["coins"], frog["item"]["name"]) == ("Froggy Fields", 35, "Femur")
    assert frog["quantity"] == pytest.approx(24.528, abs=1e-3)
    frog = monster(drops, "Arcane Cultist", "Frog")
    assert (frog["item"]["name"], frog["quantity"]) == ("Singulon", pytest.approx(13.144, abs=1e-3))


def test_a_class_s_exclusions_leave_a_monster_out(drops: dict[str, Any]) -> None:
    # A miniboss drops bones, never tachyons.
    assert monster(drops, "Death Bringer", "Baba Yaga")["area"] is None
    with pytest.raises(StopIteration):
        monster(drops, "Arcane Cultist", "Baba Yaga")
    assert [one["world"] for one in drops["Death Bringer"]["worlds"]][-1] == "Shimmerfin Deep"
