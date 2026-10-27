"""The Gold Ball Shop's marks, and its earlier wordings read from the stored changes, cut from a build."""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot import paths
from idleonwikibot.core.diff.data import ExportDiff, FieldChange, RepoDiff, RowChange
from idleonwikibot.core.wiki import changelog_store
from idleonwikibot.core.wiki.changelog_store import Stored
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.text_marks import Unit, leading_mark
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.world_2.arcade.arcade import Arcade


def test_a_leading_mark_gives_what_the_bonus_does_and_its_unit() -> None:
    assert leading_mark("+{ Base Damage") == ("Base Damage", Unit.FLAT)
    assert leading_mark("+{% Fishing EXP gain") == ("Fishing EXP gain", Unit.PERCENT)
    assert leading_mark("}x Trapping Critters") == ("Trapping Critters", Unit.MULTIPLIER)
    for odd in ("}% Trapping Critters", "+{x Worship Souls", "Base Damage", "+{"):
        with pytest.raises(ValueError):
            leading_mark(odd)


def _reworded_trapping(old: str, new: str) -> Stored:
    change = RowChange("Bonus 23", (FieldChange("effect", "+{% Trapping Critters", "}x Trapping Critters"),))
    return Stored(old=old, new=new, mode="", code="", rows_before={},
                  diff=ExportDiff(old, new, [RepoDiff("ArcadeBonusRepo", changed=[change])]))


def test_an_earlier_wording_comes_from_the_stored_change(
        cut: Callable[..., Version], monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(changelog_store, "load", lambda _root, old, new: _reworded_trapping(old, new))
    source = Source.for_version(cut(1))
    rows = Arcade(source, "").rows_of(Arcade.bonuses)
    # The six rows the game fills with `who knows` have no name or picture yet.
    assert len(rows) == 74
    assert not any("who knows" in row["effect"] for row in rows)
    assert not any(mark in row["bonus"] for row in rows for mark in "{}")
    trapping = rows[23]
    assert trapping["unit"] == "multiplier" and trapping["maxBonus"] == 15
    assert trapping["history"] == [{"through": 73, "effect": "+{% Trapping Critters", "unit": "percent"}]
    # A bonus the build did not touch keeps no history.
    assert "history" not in rows[0]


def test_a_bonus_history_holds_only_earlier_wordings(newest: Callable[[], Version]) -> None:
    if not changelog_store.root_of(paths.EXPORTED_ROOT).is_dir():
        pytest.skip("no stored changes in this checkout")
    rows = Arcade(Source.for_version(newest()), "").rows_of(Arcade.bonuses)
    assert rows
    for row in rows:
        for before in row.get("history", []):
            # An earlier build's wording, shown through a rotation the build had.
            assert before["through"] < 1000
            assert before["effect"] != row["effect"]
