"""The Gold Ball Shop's wording by rotation, and the marks in its texts, cut from two builds, and what every build's history holds."""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.world_2.arcade.arcade import _bonus_text, arcade_shop_rows


def test_a_bonus_text_is_split_into_what_it_does_and_its_unit() -> None:
    assert _bonus_text("+{ Base Damage") == ("Base Damage", "flat")
    assert _bonus_text("+{% Fishing EXP gain") == ("Fishing EXP gain", "percent")
    assert _bonus_text("}x Trapping Critters") == ("Trapping Critters", "multiplier")
    for odd in ("}% Trapping Critters", "+{x Worship Souls", "Base Damage", "+{"):
        with pytest.raises(ValueError):
            _bonus_text(odd)


def test_the_newer_build_keeps_the_wording_the_shop_had_before_it(cut: Callable[..., Version]) -> None:
    rows = arcade_shop_rows(Source.for_version(cut(1)))
    # The six rows the game fills with `who knows` have no name or picture yet.
    assert len(rows) == 74
    assert not any("who knows" in row["effect"] for row in rows)
    assert not any(mark in row["bonus"] for row in rows for mark in "{}")
    changed = [row for row in rows if "history" in row]
    assert len(changed) == 14
    trapping = rows[23]
    assert trapping["unit"] == "multiplier" and trapping["maxBonus"] == 15
    assert trapping["history"] == [{"through": 73, "effect": "+{% Trapping Critters", "unit": "percent", "isPercent": 1}]
    # A bonus the build did not touch keeps no history.
    assert "history" not in rows[0]


def test_a_bonus_history_holds_only_earlier_wordings(newest: Callable[[], Version]) -> None:
    rows = arcade_shop_rows(Source.for_version(newest()))
    assert rows
    for row in rows:
        for before in row.get("history", []):
            # An earlier build's wording, shown through a rotation the build had.
            assert before["through"] < len(rows)
            assert (before["effect"], before["unit"]) != (row["effect"], row["unit"])
