"""The line the Research screen writes under a shape, and the shapes table that
draws it.

The reader is checked on a snippet written the way the minified bundle writes
it; the repository and the data page on build 1.22.
"""

from __future__ import annotations

import json
from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.world7.research_shape_text import RESEARCH_SHAPE_TEXT
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.world7.research_shape_repo import (
    ResearchShapeRepo,
    multiplier_info,
)
from idleonwikibot.subjects.research import Research

BONUS = 'c.asNumber(a.engine.getGameAttribute("CustomLists").h.Research[5][0|c.asNumber(this._GenINFO[6])])'


def line(divisor: str) -> bytes:
    return (
        'function f(){this._DT1="Multiplies_Grid_Bonuses_by_"+y.replace(""+k._customBlock_NotateNumber('
        f'1+{BONUS}/{divisor},"MultiplierInfo"),"#","")+"x"}}'
    ).encode()


def test_the_line_is_read() -> None:
    source = line("100")
    assert RESEARCH_SHAPE_TEXT.read(parse(source).root_node, source) == {
        "head": "Multiplies Grid Bonuses by ", "tail": "x", "per": 100.0}


def test_another_line_is_refused() -> None:
    source = b'function f(){this._DT1="Multiplies_Grid_Bonuses_by_"+this._DN1}'
    with pytest.raises(FactNotFound):
        RESEARCH_SHAPE_TEXT.read(parse(source).root_node, source)


@pytest.mark.parametrize(("value", "written"), [(1.25, "1.25"), (1.5, "1.50"), (2, "2.00"), (1.005, "1.00")])
def test_multiplier_info_writes_two_decimals(value: float, written: str) -> None:
    assert multiplier_info(value) == written


def test_build_122_screen_lines(extracted: Callable[[str], Version]) -> None:
    version = extracted("1.22")
    lines = [str(one.screen_text) for one in ResearchShapeRepo.load(version).as_list]
    assert len(lines) == 10
    assert lines[0] == "Multiplies Grid Bonuses by 1.25x"
    assert lines[2] == "Multiplies Grid Bonuses by 1.50x"
    rows = json.loads(Research(Source.for_version(version), "1.22").page().text)["_tables"]["shapes"]["rows"]
    assert all("description" not in row for row in rows)
    assert rows[0]["screen_text"] == "Multiplies Grid Bonuses by 1.25x"
