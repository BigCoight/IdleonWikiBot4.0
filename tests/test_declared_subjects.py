"""Every subject declared as a class, published from the newest build.

A declared column with nothing in any row draws an empty column on the wiki:
it names the wrong field, or one the build never fills. Each declared subject
is found by discovery, so a new one is checked here without being listed.
A subject built on request reads other builds, and is checked in its own
tests.
"""

from __future__ import annotations

import json
from collections.abc import Callable

import pytest

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject
from idleonwikibot.repos._core.version import Version

#: The subjects every run builds.
BUILT = [one for one in data_pages.declared() if not one.on_request]


@pytest.mark.parametrize("subject", BUILT, ids=lambda one: one.__name__)
def test_every_declared_column_has_a_value(subject: type[Subject], newest: Callable[[], Version]) -> None:
    published = subject(Source.for_version(build := newest()), build.version)
    assert published.empty_columns() == []


@pytest.mark.parametrize("subject", BUILT, ids=lambda one: one.__name__)
def test_every_declared_table_has_rows(subject: type[Subject], newest: Callable[[], Version]) -> None:
    payload = json.loads(subject(Source.for_version(build := newest()), build.version).page().text)
    # A subject whose module draws everything itself declares no table. A table
    # holding only values (one structure its module reads whole) has no rows.
    empty = [name for name, table in payload.get("_tables", {}).items()
             if not table["rows"] and not table.get("values")]
    assert empty == []
