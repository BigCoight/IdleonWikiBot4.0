"""Every subject declared as a class, published from the newest build.

A declared column with nothing in any row draws an empty column on the wiki:
it names the wrong field, or one the build never fills. Each declared subject
is found by discovery, so a new one is checked here without being listed.
A subject built on request reads other builds, and is checked in its own
tests.
"""

from __future__ import annotations

import json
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


@pytest.mark.parametrize("subject", BUILT, ids=named)
def test_every_declared_column_has_a_value(subject: type[Subject], newest: Callable[[], Version]) -> None:
    published = subject(Source.for_version(build := newest()), build.version)
    assert published.empty_columns() == []


@pytest.mark.parametrize("subject", BUILT, ids=named)
def test_every_declared_table_has_rows(subject: type[Subject], newest: Callable[[], Version]) -> None:
    payload = json.loads(subject(Source.for_version(build := newest()), build.version).page().text)
    # A subject whose module draws everything itself declares no table. A table
    # holding only values (one structure its module reads whole) has no rows.
    empty = [name for name, table in payload.get("_tables", {}).items()
             if not table["rows"] and not table.get("values")]
    assert empty == []


#: The items each subject reads by the item table's filler name (`filler_item_cases.toml`); each count only falls.
def _filler_read() -> dict[str, int]:
    parsed: object = tomllib.loads((Path(__file__).parent / "filler_item_cases.toml").read_text(encoding="utf-8"))
    return cast(dict[str, int], parsed)


FILLER_READ = _filler_read()


@pytest.mark.parametrize("subject", BUILT, ids=named)
def test_no_page_reads_an_item_by_its_filler_name(subject: type[Subject], newest: Callable[[], Version]) -> None:
    source = Source.for_version(build := newest())
    subject(source, build.version).page()
    assert len(source.filler_read) <= FILLER_READ.get(subject.__name__, 0), source.filler_read


def test_a_filler_name_is_shared_by_several_items(newest: Callable[[], Version]) -> None:
    named: dict[str, list[str]] = {}
    for internal, detail in Source.for_version(newest()).repo(ItemDetailRepo).items():
        named.setdefault(str(detail.display_name or "").strip().lower(), []).append(str(internal))
    for name, real in filler_item_names().items():
        assert len(named.get(name, [])) > 1, name
        assert real <= set(named[name]), name
