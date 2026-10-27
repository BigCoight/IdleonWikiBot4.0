"""What an Organic Label does to an Exotic Market upgrade: read from the game's code, on the newest build."""

from __future__ import annotations

import json
from collections.abc import Callable

import pytest

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.world6.organic_labels import ORGANIC_LABELS
from idleonwikibot.repos._core.published import published
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.world_6.farming.farming import Farming


def test_a_label_multiplies_the_bonus_and_the_levels_and_the_page_carries_both(newest: Callable[[], Version]) -> None:
    source = Source.for_version(newest())
    rule = source.repo(published(ORGANIC_LABELS)).row()
    if rule is None:
        pytest.skip("the newest build's facts were read before organic_labels")
    assert rule.bonus > 1 and rule.levels > 1
    page = json.loads(Farming(source, "newest").page().text)
    assert page["_tables"]["organic"]["values"] == {"bonus": rule.bonus, "levels": rule.levels}
