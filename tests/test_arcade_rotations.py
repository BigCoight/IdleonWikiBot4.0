"""The Gold Ball Shop's marks, and its earlier wordings read from the stored changes, cut from a build."""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

import pytest

from idleonwikibot import paths
from idleonwikibot.core.diff.data import ExportDiff, FieldChange, RepoDiff, RowChange
from idleonwikibot.core.diff.stored_change import (
    Stored,
    file_name,
    root_of,
    stored_before,
)
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.text_marks import Unit, leading_mark
from idleonwikibot.models.overrides.wiki.arcade_rotations import ArcadeRotationsFile
from idleonwikibot.repos._core import field_history
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.places import folder_of
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_2.arcade.arcade_shop import ArcadeEffectHistory
from idleonwikibot.subjects.world_2.arcade import Arcade


def test_a_leading_mark_gives_what_the_bonus_does_and_its_unit() -> None:
    assert leading_mark("+{ Base Damage") == ("Base Damage", Unit.FLAT)
    assert leading_mark("+{% Fishing EXP gain") == ("Fishing EXP gain", Unit.PERCENT)
    assert leading_mark("}x Trapping Critters") == ("Trapping Critters", Unit.MULTIPLIER)
    for odd in ("}% Trapping Critters", "+{x Worship Souls", "Base Damage", "+{"):
        with pytest.raises(ValueError):
            leading_mark(odd)



def _bonuses(source: Source) -> list[dict[str, Json]]:
    """The Arcade page's bonus rows, as the page carries them."""
    arcade = Arcade(source, "")
    table = arcade.declare("bonuses", arcade.tables()["bonuses"])
    assert isinstance(table, dict) and isinstance(table["rows"], list)
    return [one for one in table["rows"] if isinstance(one, dict)]

def _reworded_trapping(old: str, new: str) -> Stored:
    change = RowChange("Bonus 23", (FieldChange("effect", "+{% Trapping Critters", "}x Trapping Critters"),))
    return Stored(old=old, new=new, mode="", code="", rows_before={},
                  diff=ExportDiff(old, new, [RepoDiff("ArcadeBonusRepo", changed=[change])]))


def _one_build_before(_root: Path, label: str) -> str | None:
    return None if label == "earlier" else "earlier"


def _stored_trapping(_root: Path, old: str, new: str) -> Stored:
    return _reworded_trapping(old, new)


def test_an_earlier_wording_comes_from_the_stored_change(
        cut: Callable[..., Version], monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setattr(field_history, "stored_before", _one_build_before)
    monkeypatch.setattr(field_history, "load", _stored_trapping)
    version: Version = cut(1)
    rows = _bonuses(Source.for_version(version))
    # The six rows the game fills with `who knows` have no name or picture yet.
    assert len(rows) == 74
    assert not any("who knows" in str(row["effect"]) for row in rows)
    assert not any(mark in str(row["bonus"]) for row in rows for mark in "{}")
    trapping = rows[23]
    assert trapping["unit"] == "multiplier" and trapping["maxBonus"] == 15
    # The rotations file dates the build where it names it; an undated wording has no rotation.
    through = override_file(ArcadeRotationsFile).through(version.version)
    dated = {} if through is None else {"through": through}
    assert trapping["history"] == [{"effect": "+{% Trapping Critters", "unit": "percent", "build": version.version} | dated]
    # A bonus the build did not touch keeps no history.
    assert "history" not in rows[0]
    # A history continues the one the build before exported, reading one stored change.
    _continues_the_history_the_build_before_exported(version, monkeypatch, tmp_path)


def _before_earlier(_root: Path, label: str) -> str:
    return "earlier" if label != "earlier" else "older"


def _continues_the_history_the_build_before_exported(
        version: Version, monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    held = tmp_path / "earlier" / "repo" / folder_of(ArcadeEffectHistory) / "ArcadeEffectHistory.json"
    held.parent.mkdir(parents=True)
    exported: dict[str, dict[str, str]] = {"Bonus 30 old": {"key": "Bonus 30", "build": "old",
                                                             "before": "+{% Breed Pet DMG", "after": "+{% Breed Mob DMG"}}
    held.write_text(json.dumps(exported), encoding="utf-8")
    read: list[tuple[str, str]] = []

    def stored(_root: Path, old: str, new: str) -> Stored:
        read.append((old, new))
        return _reworded_trapping(old, new)

    monkeypatch.setattr(paths, "EXPORTED_ROOT", tmp_path)
    monkeypatch.setattr(field_history, "stored_before", _before_earlier)
    monkeypatch.setattr(field_history, "load", stored)
    history = ArcadeEffectHistory(version)
    history.build()
    assert read == [("earlier", version.version)]
    assert [(one.key, one.build) for one in history.as_list] == [("Bonus 30", "old"), ("Bonus 23", version.version)]


def test_a_dated_build_shows_through_the_rotation_before_its_first() -> None:
    rotations = override_file(ArcadeRotationsFile)
    for one in rotations.build:
        assert rotations.through(one.build) == one.first_rotation - 1
    assert rotations.through("a build no entry names") is None


def test_a_bonus_history_holds_only_earlier_wordings(newest: Callable[[], Version]) -> None:
    if not root_of(paths.EXPORTED_ROOT).is_dir():
        pytest.skip("no stored changes in this checkout")
    rows = _bonuses(Source.for_version(newest()))
    assert rows
    for row in rows:
        history = row.get("history", [])
        assert isinstance(history, list)
        for before in history:
            # An earlier build's wording, with the build that reworded it and, where dated, a rotation.
            assert isinstance(before, dict) and isinstance(before["build"], str)
            through = before.get("through", 0)
            assert isinstance(through, int) and through < 1000
            assert before["effect"] != row["effect"]


def test_the_build_before_is_the_one_whose_stored_change_ends_here(tmp_path: Path) -> None:
    for old, new in (("1.22", "1.23"), ("1.23", "1.23a")):
        (tmp_path / file_name(old, new)).write_text("{}", encoding="utf-8")
    assert stored_before(tmp_path, "1.23a") == "1.23"
    assert stored_before(tmp_path, "1.23") == "1.22"
    assert stored_before(tmp_path, "1.22") is None
