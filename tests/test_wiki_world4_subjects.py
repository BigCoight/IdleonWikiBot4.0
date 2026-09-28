"""World 4's data pages (batch 6 of W6): each built from its repositories on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import cooking, laboratory
from idleonwikibot.repos.version import Version

BUILDERS = [
    cooking.cooking_data,
    laboratory.laboratory_data,
]


@pytest.mark.parametrize("builder", BUILDERS, ids=lambda b: b.__name__)
def test_each_page_is_listed_once(builder: Callable[..., Any]) -> None:
    assert data_pages.BUILDERS.count(builder) == 1


def _page(builder: Callable[..., Any], version: Version) -> dict[str, Any]:
    payload: dict[str, Any] = json.loads(
        builder(Source.for_version(version), "1.22").text
    )
    return payload


def test_cooking_on_build_122(extracted: Callable[[str], Version]) -> None:
    meals = _page(cooking.cooking_data, extracted("1.22"))["meals"]
    assert len(meals) == 74
    assert (meals[0]["name"], meals[0]["perLevel"]) == ("Turkey of Thank", 2.0)


def test_laboratory_on_build_122(extracted: Callable[[str], Version]) -> None:
    nodes = _page(laboratory.laboratory_data, extracted("1.22"))["nodes"]
    assert len(nodes) == 18
    assert nodes[0]["name"] == "Animal Farm"
