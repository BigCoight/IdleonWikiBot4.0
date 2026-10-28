"""The Clamworks' class EXP multiplier, read from the game's code.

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
from idleonwikibot.facts.world_7.the_clamworks.clamworks_class_exp import (
    CLAMWORKS_CLASS_EXP,
)
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.world_7.the_clamworks.clamworks import Clamworks

WON = 'c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[464])'


def code(shown_per: str) -> bytes:
    # The rule is found by the class EXP total's own string, the screen by its
    # "NEXT_LV": each is read in the function holding it.
    return (
        f'function f(){{x="classxp";i=i*(1+Math.max(0,5*({WON}-8))/100)}}'
        f'function g(){{x="NEXT_LV";e.drawString(y.replace(""+h.string(a.engine.getGameAttribute("CustomLists").h.Spelunky[30][i]),'
        f'"}}",""+Math.round(100*(1+{shown_per}*({WON}-8)/100))/100),1,2)}}'
    ).encode()


def test_the_rule_is_read() -> None:
    source = code("5")
    assert CLAMWORKS_CLASS_EXP.read(parse(source).root_node, source) == {"per": 5.0, "above": 8.0}


def test_a_screen_showing_another_rule_is_refused() -> None:
    source = code("4")
    with pytest.raises(FactNotFound):
        CLAMWORKS_CLASS_EXP.read(parse(source).root_node, source)


def test_carries_the_rule(cut: Callable[..., Version]) -> None:
    page = json.loads(Clamworks(Source.for_version(build := cut()), build.version).page().text)
    rows = page["_tables"]["promotions"]["rows"]
    # The game's ninth row is the class EXP multiplier: 1 + 5% per promotion past 8,
    # and the table goes on to promotion 15.
    assert rows[8]["text"] == "}x Class EXP multi"
    assert [(one["level"], one["class_exp"]) for one in rows[8::6]] == [(9, "1.05"), (15, "1.35")]
