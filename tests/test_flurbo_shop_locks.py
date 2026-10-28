"""The Flurbo shop's line for an item it will not sell yet, read from the shop screen's chain.

The reader is checked on a snippet written the way the minified bundle writes
it; the published rows on build 1.22.
"""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.facts.world_1.dungeons.flurbo_shop.flurbo_shop_locks import (
    FLURBO_SHOP_LOCKS,
)
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.world_1.dungeons.dungeons import Dungeons

ROW = "c.asNumber(this._GenINFO[84])"
CHAIN = (f'4>{ROW}?this._DT="Honestly":9>{ROW}?this._DT="Max_Lv_"+Math.round(60+10*({ROW}-4))+"+_first":'
         f'14>{ROW}?this._DT="You_must_purchase_the_previous_Pendant_before_you_can_buy_this_one.":this._DT="Ring"')


def read(chain: str) -> dict[str, Json]:
    # An item the row may buy shows its own line; one it may not, the chain's.
    own = f'this._DT=""+h.string(a.engine.getGameAttribute("CustomLists").h.DungFlurboShop[0|{ROW}][4])'
    source = f'function f(e){{1==this._DummyNumber?(g(),{own}):{chain}}}'.encode()
    return table(FLURBO_SHOP_LOCKS.read(parse(source).root_node, source))


def test_each_arm_is_its_threshold_and_line_a_level_read_as_its_rule() -> None:
    assert read(CHAIN) == {"arms": [
        {"below": 4, "text": "Honestly", "level": None, "after": None},
        {"below": 9, "text": "Max_Lv_", "level": {"base": 60, "step": 10, "from": 4}, "after": "+_first"},
        {"below": 14, "text": "You_must_purchase_the_previous_Pendant_before_you_can_buy_this_one.", "level": None,
         "after": None},
        {"below": None, "text": "Ring", "level": None, "after": None},
    ]}


def test_a_line_built_another_way_is_refused() -> None:
    with pytest.raises(FactNotFound, match="none of words, level"):
        read(CHAIN.replace('Math.round(60+10*(' + ROW + '-4))', "g()"))


def test_an_item_after_another_says_what_it_needs(cut: Callable[..., Version]) -> None:
    subject = Dungeons(Source.for_version(build := cut()), build.version)
    talents = {row["name"]: row["unlock"] for row in subject.talents_rows()}
    assert talents["Supersource Talent"] is None
    assert talents["Dungeonic Damage Talent"] == (
        "You must get (and use) the previous Star Talent to Max Lv 70+ before you can purchase this!")
    assert talents["Mega Crit Talent"].endswith("Max Lv 100+ before you can purchase this!")
    gear = {row["name"]: row["unlock"] for row in subject.gear_rows()}
    assert gear["Rex Ring"] == "You must purchase the previous Ring before you can buy this one."
