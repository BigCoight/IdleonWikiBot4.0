"""``Module:Stamps/data.json``: every stamp by category, with its bonus by level."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.stamps import CATEGORIES, stamps_data
from idleonwikibot.repos.version import Version


@pytest.fixture(scope="module")
def page(extracted: Callable[..., Version]) -> dict[str, Any]:
    loaded: dict[str, Any] = json.loads(stamps_data(Source.for_version(extracted("1.22")), "1.22").text)
    return loaded


def test_every_stamp_is_listed_in_the_games_order(page: dict[str, Any]) -> None:
    stamps = page["stamps"]
    assert list(stamps) == list(CATEGORIES)
    assert stamps["Combat Stamp"][0]["internal"] == "StampA1"
    assert sum(len(one) for one in stamps.values()) == 128


def test_a_stamps_bonus_is_its_own_scaling_by_level(page: dict[str, Any]) -> None:
    sword = page["stamps"]["Combat Stamp"][0]
    assert sword["text"] == "+{ Base Damage" and sword["curve"] == {"kind": "add", "per": 1}
    assert all("curve" in one for kind in page["stamps"].values() for one in kind)
