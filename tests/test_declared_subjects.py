"""Every subject declared as a class, published from the newest build.

A declared column with nothing in any row draws an empty column on the wiki:
it names the wrong field, or one the build never fills. Each declared subject
is found by discovery, so a new one is checked here without being listed.
A subject built on request reads other builds, and is checked in its own
tests.
"""

from __future__ import annotations

import json
import re
import tomllib
from collections.abc import Callable
from pathlib import Path
from typing import cast

import pytest

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject
from idleonwikibot.repos._core.overrides import filler_item_names
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.items.item_detail_repo import ItemDetailRepo

#: The subjects every run builds.
BUILT = [one for one in data_pages.declared() if not one.on_request]


def named(subject: type[Subject]) -> str:
    """A subject's test id: its class name."""
    return subject.__name__


#: The items each subject reads by the item table's filler name (`filler_item_cases.toml`); each count only falls.
def _filler_read() -> dict[str, int]:
    parsed: object = tomllib.loads((Path(__file__).parent / "filler_item_cases.toml").read_text(encoding="utf-8"))
    return cast(dict[str, int], parsed)


FILLER_READ = _filler_read()


@pytest.mark.parametrize("subject", BUILT, ids=named)
def test_a_published_page_is_whole(subject: type[Subject], newest: Callable[[], Version]) -> None:
    """Built once, checked three ways: every declared column has a value, every declared table has
    rows, and no item is read by the item table's filler name (its id in the page, its name a filler)."""
    source = Source.for_version(build := newest())
    published = subject(source, build.version)
    text = published.page().text
    assert published.empty_columns() == []
    payload = json.loads(text)
    # A subject whose module draws everything itself declares no table. A table
    # holding only values (one structure its module reads whole) has no rows.
    empty = [name for name, table in payload.get("_tables", {}).items()
             if not table["rows"] and not table.get("values")]
    assert empty == []
    read = [one for one in source.filler_items() if re.search(rf"(?<![A-Za-z0-9]){one}(?![0-9])", text)]
    assert len(read) <= FILLER_READ.get(subject.__name__, 0), read


def test_a_filler_name_is_shared_by_several_items(newest: Callable[[], Version]) -> None:
    named: dict[str, list[str]] = {}
    for internal, detail in Source.for_version(newest()).repo(ItemDetailRepo).items():
        named.setdefault(str(detail.display_name or "").strip().lower(), []).append(str(internal))
    for name, real in filler_item_names().items():
        assert len(named.get(name, [])) > 1, name
        assert real <= set(named[name]), name
