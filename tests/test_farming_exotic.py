"""The Exotic Market's rows in ``Module:Farming/data.json``, checked on build 1.22.

The expected figures are the game's `MarketExoticInfo` rows read by hand, and
the wiki's hand-written table (60 ``{{ExoticTableRow}}`` calls on Farming,
revid 100005) for the count and order.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.farming import farming_data
from idleonwikibot.repos.version import Version


@pytest.fixture(scope="module")
def exotic(extracted: Callable[..., Version]) -> list[dict[str, Any]]:
    page = json.loads(farming_data(Source.for_version(extracted("1.22")), "1.22").text)
    rows: list[dict[str, Any]] = page["exotic"]
    return rows


def test_the_placeholders_are_left_out(exotic: list[dict[str, Any]]) -> None:
    # 80 rows in the game; rows 60 to 79 are all named NAME_MAGNI.
    assert len(exotic) == 60
    assert [one["index"] for one in exotic] == list(range(60))
    assert all(one["name"] != "NAME MAGNI" for one in exotic)


def test_a_row_carries_its_crop_and_curve(exotic: list[dict[str, Any]]) -> None:
    first = exotic[0]
    assert first["name"] == "SPROUTLUCK I"
    assert first["text"] == "}x crop evolution chance"
    assert first["cropId"] == 3
    assert first["curve"] == {"kind": "decay", "x1": 500, "x2": 1000}


def test_the_game_text_keeps_its_second_line(exotic: list[dict[str, Any]]) -> None:
    # The wiki's table dropped the game's "(Not Farming Related)" line.
    assert exotic[55]["name"] == "PURPLE GRASS"
    assert exotic[55]["text"] == "+{% Arcane Cultist Tachyons @ (Not Farming Related)"


def test_the_order_is_the_games(exotic: list[dict[str, Any]]) -> None:
    assert exotic[50]["name"] == "INTELLEAF"
    assert exotic[59]["name"] == "POMMELION SEED"


def test_one_upgrade_adds_per_level(exotic: list[dict[str, Any]]) -> None:
    # Briar Patch is the one row with column 4 at 0: value * level.
    linear = [one["name"] for one in exotic if one["curve"]["kind"] != "decay"]
    assert linear == ["BRIAR PATCH"]
    assert exotic[41]["curve"] == {"kind": "add", "per": 1}
