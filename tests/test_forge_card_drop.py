"""What taking bars out of the forge rolls for a card, read from the game's code.

The reader is checked on snippets written the way the minified bundle writes
them; the chances against values worked by hand; the repository on build 1.22.
"""

from __future__ import annotations

import json
from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.facts.world_1.forge.forge_card_drop import FORGE_CARD_DROP
from idleonwikibot.models.world_1.forge.forge_card_drop import ForgeCardDrop, ForgeCardTab
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_1.forge.forge_card_drop_repo import ForgeCardDropRepo
from idleonwikibot.subjects.world_1.forge import forging

GA = "a.engine.getGameAttribute"
SLOT = "Math.floor((this._ItemDragID-2)/3)"

DETAILS = (
    'x._customBlock_ForgeEtcDetails=function(e,t){if("BarsMade"==e){return 1}'
    'return"CardChance"==e?4>t?100:8>t?400:12>t||16>t?1e5:400:'
    '"CardChanceBONUS"==e?1+x._customBlock_ForgeStats(5)/100:0};'
)
STATS = (
    f'x._customBlock_ForgeStats=function(e){{return 0=={"e"}?{GA}("FurnaceLevels")[0]:'
    f'5==e?2*c.asNumber({GA}("FurnaceLevels")[5]):1}};'
)
SCREEN = (
    'z["scripts.ActorEvents_29"]=C,C.__name__="scripts.ActorEvents_29",C.prototype=E(ta.prototype,'
    f'{{g:function(){{d({GA}("ForgeIntervalProgress")[t+4*{GA}("MenuType2TabSelected")|0]),'
    f'Math.round(c.asNumber({GA}("FurnaceLevels")[i+3*this._MenuType2TabPage|0]))>='
    f'c.asNumber({GA}("CustomLists").h.RANDOlist[42][i+3*this._MenuType2TabPage|0])&&f()}}}});'
)


def inventory(roll: str) -> str:
    return (
        'z["scripts.ActorEvents_38"]=ul,ul.__name__="scripts.ActorEvents_38",ul.prototype=E(ta.prototype,'
        f'{{f:function(){{if("InventoryToForge"==this._TRIGGERtext)g();'
        f'else if("ForgeToInventory"==this._TRIGGERtext&&(this._dummynumber3=0,{roll}))'
        f"{{i=this._DummyText2=4>{SLOT}?\"CardsC16\":\"CardsD16\"}}}}}});"
    )


ROLL = (
    "1==this._dummynumber3&&3<this._dummynumber2&&"
    'Math.ceil(x._customBlock_ForgeEtcDetails("CardChanceBONUS",0))*Math.pow(Math.max(0,this._dummynumber2),.6)'
    f'>c.randomInt(1,0|x._customBlock_ForgeEtcDetails("CardChance",{SLOT}))'
)


def read(code: str) -> dict[str, Json]:
    source = code.encode()
    return table(FORGE_CARD_DROP.read(parse(source).root_node, source))


def test_the_rule_is_read() -> None:
    record = read(DETAILS + STATS + inventory(ROLL) + SCREEN)
    assert record == {
        "slots_per_tab": 4,
        "rolls": [
            {"below_slot": 4, "roll": 100},
            {"below_slot": 8, "roll": 400},
            {"below_slot": 16, "roll": 100000},
            {"below_slot": None, "roll": 400},
        ],
        "cards": [{"below_slot": 4, "card": "CardsC16"}, {"below_slot": None, "card": "CardsD16"}],
        "more_than_bars": 3,
        "exponent": 0.6,
        "bonus_rounded_up": True,
        "bonus_divisor": 100.0,
        "bonus_per_level": 2.0,
        "bonus_upgrade": 5,
        "max_levels_list": 42,
    }


def test_a_bonus_that_is_not_rounded_is_read_as_such() -> None:
    # The rounding is what makes the multiplier whole; reading it as always
    # present would publish x2 for a build that gives x1.02.
    record = read(DETAILS + STATS + inventory(ROLL.replace("Math.ceil(", "(")) + SCREEN)
    assert record["bonus_rounded_up"] is False


def test_a_roll_of_another_shape_is_refused() -> None:
    with pytest.raises(FactNotFound):
        read(DETAILS + STATS + inventory(ROLL.replace("Math.pow(", "Math.min(")) + SCREEN)


def test_a_roll_with_no_bar_bound_is_refused() -> None:
    # Without the bound the table would promise a card from one bar.
    with pytest.raises(FactNotFound, match="holes not found: moved, more_than_bars"):
        read(DETAILS + STATS + inventory(ROLL.replace("3<this._dummynumber2&&", "")) + SCREEN)


RULE = ForgeCardDrop(
    tabs=[ForgeCardTab(tab=1, first_slot=1, last_slot=4, card="CardsC16", roll=100)],
    more_than_bars=3,
    exponent=0.6,
    bonus_rounded_up=True,
    bonus_per_level=2,
    bonus_divisor=100,
    bonus_upgrade=5,
    bonus_max_level=60,
)


def test_the_bonus_is_a_whole_multiplier() -> None:
    assert [RULE.multiplier(level) for level in (0, 1, 50, 51, 60)] == [1, 2, 2, 3, 3]
    assert RULE.multiplier_steps() == [(0, 0, 1), (1, 50, 2), (51, 60, 3)]


def test_the_chance_counts_the_draws_below_the_product() -> None:
    # 4 ** 0.6 = 2.297..., so draws 1 and 2 of 100 drop the card.
    assert RULE.chance(4, 0, 100) == 0.02
    # 100 ** 0.6 = 15.85...: draws 1 to 15.
    assert RULE.chance(100, 0, 400) == 15 / 400
    # Three bars roll nothing, whatever the bonus.
    assert RULE.chance(3, 60, 100) == 0


def test_the_bars_for_a_certain_card() -> None:
    # (100 / 1) ** (1 / 0.6) = 2154.4, so 2155 bars; at x3, (100 / 3) ** (5 / 3) = 345.4.
    assert RULE.bars_for_certain(0, 100) == 2155
    assert RULE.bars_for_certain(60, 100) == 346
    assert RULE.bars_for_certain(60, 100000) == 34524806


def test_drops_a_card_on_every_tab(cut: Callable[..., Version]) -> None:
    rule = ForgeCardDropRepo.load(cut()).require("forge")
    assert [(one.tab, one.first_slot, one.last_slot, one.card, one.roll) for one in rule.tabs] == [
        (1, 1, 4, "CardsC16", 100),
        (2, 5, 8, "CardsD16", 400),
        (3, 9, 12, "CardsD16", 100000),
        (4, 13, 16, "CardsD16", 100000),
    ]
    assert rule.bonus_max_level == 60


def test_page_works_each_tab_s_chances(cut: Callable[..., Version]) -> None:
    page = forging.Forging(Source.for_version(build := cut()), build.version)._rule()
    assert page is not None
    assert [one["card"] for one in page["tabs"]] == [
        "Fire Forge Card",
        "Cinder Forge Card",
        "Cinder Forge Card",
        "Cinder Forge Card",
    ]
    # Tabs 3 and 4 roll the same size, so they are one column.
    assert [one["tabs"] for one in page["rolls"]] == [[1], [2], [3, 4]]
    fewest = page["examples"][0]
    assert fewest["bars"] == 4
    assert [one["chance"] for one in fewest["chances"]][:2] == [0.02, 0.06]


def test_declares_the_three_tables_one_call_draws(cut: Callable[..., Version]) -> None:
    page = json.loads(forging.Forging(Source.for_version(build := cut()), build.version).page().text)
    # The rule's numbers a sentence writes are the cards table's values, for Module:Forging's value.
    assert page["_tables"]["cards"]["values"]["fewestBars"] == 4
    certain = page["_tables"]["chances"]["rows"][-1]
    assert (certain["row_kind"], certain["cells"][0]["kind"]) == ("certain", "bars")
