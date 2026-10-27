"""The picture ``Module:Item/data.json`` names for an item: the index's file where it is not ``<name>.png``."""

from __future__ import annotations

import json
from collections.abc import Callable

import pytest

from idleonwikibot.core.wiki.picture_index import PictureIndex
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.items.specific_item_repo import SpecificItemRepo
from idleonwikibot.subjects.items.item import item_data


def test_picture_is_published_only_where_it_differs_from_the_name(
    newest: Callable[[], Version], monkeypatch: pytest.MonkeyPatch,
) -> None:
    build = newest()
    source = Source.for_version(build)
    rows = json.loads(item_data(source, build.version).text)["items"]
    plain, odd = rows[0], rows[1]
    index = PictureIndex({SpecificItemRepo.__name__: {
        plain["internalName"]: {"file": f"{plain['name']}.png"},
        odd["internalName"]: {"file": "Another Name.png"},
    }})
    monkeypatch.setattr(PictureIndex, "for_version", classmethod(lambda cls, version: index))
    rows = {row["internalName"]: row for row in json.loads(item_data(source, build.version).text)["items"]}
    assert "picture" not in rows[plain["internalName"]]
    assert rows[odd["internalName"]]["picture"] == "Another Name.png"
    assert all("picture" not in row for key, row in rows.items() if key != odd["internalName"])


def test_placeholders_carry_no_picture(newest: Callable[[], Version], monkeypatch: pytest.MonkeyPatch) -> None:
    build = newest()
    source = Source.for_version(build)
    rows = json.loads(item_data(source, build.version).text)["items"]
    shared = next(row for row in rows if sum(r["name"] == row["name"] for r in rows) > 1)
    unnamed = next(row for row in rows if row["name"] == row["internalName"])
    index = PictureIndex({SpecificItemRepo.__name__: {
        row["internalName"]: {"file": "Another Name.png"} for row in (shared, unnamed)}})
    monkeypatch.setattr(PictureIndex, "for_version", classmethod(lambda cls, version: index))
    got = json.loads(item_data(source, build.version).text)["items"]
    assert not [row for row in got if "picture" in row]
