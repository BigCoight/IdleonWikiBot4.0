"""Stored changes: a build pair compared once, every page drawn from what was stored."""

from __future__ import annotations

import json
from pathlib import Path
from types import SimpleNamespace
from typing import Any, cast

import pytest

from idleonwikibot.core.diff import data as data_diff
from idleonwikibot.core.diff import stored_change
from idleonwikibot.core.diff.data import diff_keyed
from idleonwikibot.core.store.entry import Artefact
from idleonwikibot.core.store.report import Changelog
from idleonwikibot.core.wiki import changelog_store as store
from idleonwikibot.models._core.exported_data import ExportedData

CARDS = "Cards/CardRepo"
OLD = {CARDS: {"A0": {"displayName": "Green Mushroom Card", "perTier": 1}, "A1": {"displayName": "Frog Card"}}}
NEW = {
    CARDS: {
        "A0": {"displayName": "Green Mushroom Card", "perTier": 2, "tier": 4},
        "A2": {"displayName": "Bored Bean Card", "perTier": 3},
    }
}


class _Names:
    """Names that say which build answered, so a replay can be told from a lookup."""

    def item_name(self, internal: str) -> str:
        return f"item {internal}"

    def card_name(self, internal: str) -> str:
        return f"card {internal}"

    def recipe_at(self, tab: int, position: int) -> str:
        return f"recipe {tab} {position}"

    def talent_at(self, index: int) -> str:
        return f"talent {index}"


def _version(label: str, rows: dict[str, Any], tmp_path: Path) -> Any:
    return SimpleNamespace(
        label=label, directory=tmp_path / label, data=lambda: ExportedData(values=rows), has_bundle=False, archive=None
    )


def _report(tmp_path: Path) -> Changelog:
    diff = diff_keyed(OLD, NEW, "1.22", "1.23")
    comparison = SimpleNamespace(artefact=Artefact.DATA, made=True, result=diff)
    return cast(
        Changelog,
        SimpleNamespace(
            old=_version("1.22", OLD, tmp_path),
            new=_version("1.23", NEW, tmp_path),
            mode="rederived",
            result=lambda artefact: diff if artefact is Artefact.DATA else None,
            comparisons=[comparison],
        ),
    )


def test_a_stored_change_draws_the_page_the_comparison_drew(tmp_path: Path) -> None:
    stored = store.store(_report(tmp_path), _Names())
    assert stored.diff.repos and {one.name for one in stored.diff.repos} == {"CardRepo"}
    path = store.save(tmp_path / "changes", stored)
    assert path.name == "1.22__1.23.json"
    back = stored_change.load(tmp_path / "changes", "1.22", "1.23")
    assert back is not None
    assert store.draw(back).page == store.draw(stored).page
    assert store.draw(stored).tables == 1


def test_drawing_twice_gives_identical_pages(tmp_path: Path) -> None:
    stored = store.store(_report(tmp_path), _Names())
    assert json.dumps(store.draw(stored).page) == json.dumps(store.draw(stored).page)


def test_drawing_never_compares(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    stored = store.store(_report(tmp_path), _Names())

    def refuse(*_args: Any, **_kwargs: Any) -> Any:
        raise AssertionError("a redraw compared two builds")

    monkeypatch.setattr(data_diff, "diff_keyed", refuse)
    monkeypatch.setattr(data_diff, "aligned", refuse)
    assert store.draw(stored).tables == 1


def test_an_absent_field_survives_the_file(tmp_path: Path) -> None:
    stored = store.store(_report(tmp_path), _Names())
    changed = next(row for row in stored.diff.repos[0].changed)
    absent = [one for one in changed.fields if one.shape_only]
    payload = json.loads(json.dumps(store.to_json(stored)))
    again = stored_change.from_json(payload).diff.repos[0].changed[0]
    assert [one.shape_only for one in again.fields] == [one.shape_only for one in changed.fields]
    assert absent and len(absent) == sum(one.shape_only for one in again.fields)


def test_only_touched_rows_are_stored(tmp_path: Path) -> None:
    stored = store.store(_report(tmp_path), _Names())
    (repo,) = stored.diff.repos
    assert set(repo.rows) == {"A0", "A1", "A2"}
    assert set(repo.order) <= set(repo.rows)


def test_a_change_compared_by_other_code_still_stands(tmp_path: Path) -> None:
    stored = store.store(_report(tmp_path), _Names())
    assert store.stale(stored) is None
    stored.code = "0" * 64
    assert store.stale(stored) is None and store.compared_by_other_code(stored)
    assert store.stale(None) == "no stored change"
