"""Every subject declared as a class, published from build 1.22.

A declared column with nothing in any row draws an empty column on the wiki:
it names the wrong field, or one the build never fills. Each declared subject
is found by discovery, so a new one is checked here without being listed.
A subject built on request reads builds besides 1.22, and is checked in its
own tests.
"""

from __future__ import annotations

import json
from collections.abc import Callable

import pytest

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject
from idleonwikibot.repos.version import Version

#: The subjects every run builds from 1.22.
BUILT = [one for one in data_pages.declared() if not one.on_request]


@pytest.mark.parametrize("subject", BUILT, ids=lambda one: one.__name__)
def test_every_declared_column_has_a_value(subject: type[Subject], extracted: Callable[[str], Version]) -> None:
    published = subject(Source.for_version(extracted("1.22")), "1.22")
    assert published.empty_columns() == []


@pytest.mark.parametrize("subject", BUILT, ids=lambda one: one.__name__)
def test_every_declared_table_has_rows(subject: type[Subject], extracted: Callable[[str], Version]) -> None:
    payload = json.loads(subject(Source.for_version(extracted("1.22")), "1.22").page().text)
    # A subject whose module draws everything itself declares no table. A table
    # holding only values (one structure its module reads whole) has no rows.
    empty = [name for name, table in payload.get("_tables", {}).items()
             if not table["rows"] and not table.get("values")]
    assert empty == []
