"""The Research levels the Posty Notes arrive at, and where observations are found.

The reader is checked on a snippet written the way the minified bundle writes
it; the data page on build 1.22.
"""

from __future__ import annotations

import json
from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.world_7.research.posty_notes import POSTY_NOTES
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.world_7.research.research import Research

LEVEL = 'c.asNumber(a.engine.getGameAttribute("Lv0")[20])'


def test_the_rule_is_read() -> None:
    source = f'function f(e){{if("PostyNotesOwned"==e)return Math.min(14,Math.floor({LEVEL}/10));}}'.encode()
    assert POSTY_NOTES.read(parse(source).root_node, source) == {"levels_per_note": 10.0, "most": 14.0}


def test_another_rule_is_refused() -> None:
    source = f'function f(e){{if("PostyNotesOwned"==e)return Math.floor({LEVEL}/10);}}'.encode()
    with pytest.raises(FactNotFound):
        POSTY_NOTES.read(parse(source).root_node, source)


def test_places_and_levels(cut: Callable[..., Version]) -> None:
    tables = json.loads(Research(Source.for_version(build := cut()), build.version).page().text)["_tables"]
    assert tables["observations"]["rows"][0]["found_on"] == "Valley Of The Beans"
    assert [one["research_level"] for one in tables["postyNotes"]["rows"]][:3] == [10, 20, 30]
