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
from idleonwikibot.core.wiki.subjects import research
from idleonwikibot.facts.world7.posty_notes import read_posty_notes
from idleonwikibot.repos.version import Version

LEVEL = 'c.asNumber(a.engine.getGameAttribute("Lv0")[20])'


def test_the_rule_is_read() -> None:
    source = f'function f(e){{if("PostyNotesOwned"==e)return Math.min(14,Math.floor({LEVEL}/10));}}'.encode()
    assert read_posty_notes(parse(source).root_node, source) == {"levels_per_note": 10.0, "most": 14.0}


def test_another_rule_is_refused() -> None:
    source = f'function f(e){{if("PostyNotesOwned"==e)return Math.floor({LEVEL}/10);}}'.encode()
    with pytest.raises(FactNotFound):
        read_posty_notes(parse(source).root_node, source)


def test_build_122_places_and_levels(extracted: Callable[[str], Version]) -> None:
    page = json.loads(research.research_data(Source.for_version(extracted("1.22")), "1.22").text)
    assert page["observations"][0]["found"] == "Valley Of The Beans"
    assert [one["level"] for one in page["postyNotes"]][:3] == [10, 20, 30]
