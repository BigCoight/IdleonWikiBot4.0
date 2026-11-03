"""The picture ``Module:Item/data.json`` names for an item: the index's file where it is not ``<name>.png``."""

from __future__ import annotations

import json
from collections.abc import Callable, Mapping

import pytest

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.items.specific_item_repo import SpecificItemRepo
from idleonwikibot.subjects.items.item import Item
from idleonwikibot.views.picture_index import RowPictureFile, RowPictures


def _rows(build: Version) -> list[dict[str, Json]]:
    """The page's items."""
    rows: list[dict[str, Json]] = json.loads(Item(Source.for_version(build), build.version).page().text)["items"]
    return rows


def _pictured(monkeypatch: pytest.MonkeyPatch, files: Mapping[str, str]) -> None:
    """Every item's picture is ``files``' for its id, and none for any other."""
    held = {f"{SpecificItemRepo.__name__}|{item}": RowPictureFile(file=file) for item, file in files.items()}
    monkeypatch.setattr(RowPictures, "get", lambda self, key: held.get(key))


def test_picture_is_published_only_where_it_differs_from_the_name(
    newest: Callable[[], Version], monkeypatch: pytest.MonkeyPatch,
) -> None:
    build = newest()
    rows = _rows(build)
    plain, odd = next(row for row in rows if "picture" not in row), next(row for row in rows if "picture" in row)
    _pictured(monkeypatch, {str(plain["internalName"]): f"{plain['name']}.png", str(odd["internalName"]): "Another Name.png"})
    by_id = {row["internalName"]: row for row in _rows(build)}
    assert "picture" not in by_id[plain["internalName"]]
    assert by_id[odd["internalName"]]["picture"] == "Another Name.png"
    assert all("picture" not in row for key, row in by_id.items() if key != odd["internalName"])


def test_placeholders_carry_no_picture(newest: Callable[[], Version], monkeypatch: pytest.MonkeyPatch) -> None:
    build = newest()
    rows = _rows(build)
    shared = next(row for row in rows if sum(r["name"] == row["name"] for r in rows) > 1)
    unnamed = next(row for row in rows if row["name"] == row["internalName"])
    _pictured(monkeypatch, {str(row["internalName"]): "Another Name.png" for row in (shared, unnamed)})
    assert not [row for row in _rows(build) if "picture" in row]
