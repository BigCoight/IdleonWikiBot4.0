"""The caps the game puts on its bonuses, read from its code, how much of each bonus counts, and the note a table writes."""

from __future__ import annotations

import math

import pytest

from idleonwikibot.core.bonuses.caps import CappedExpression, amount_at
from idleonwikibot.core.extract.facts import Record
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.upgrade_caps import cap_fields, cap_lines
from idleonwikibot.facts.plumbing.rules.bonus_caps import BONUS_CAPS
from idleonwikibot.facts.shapes.values import rows, table
from idleonwikibot.views.upgrade_cap_parts import Part, shaped
from idleonwikibot.views.upgrade_caps import Cap

G = "a.engine.getGameAttribute"


def _listed(block: str, alias: str, upgrades: str, levels: str, held: int) -> str:
    one = f'c.asNumber({G}("CustomLists").h.{upgrades}[0|t][3])*c.asNumber({levels}[0|t])'
    return (f'{alias}._customBlock_{block}=function(e,t,i){{if("UpgradeQTY"==e)return '
            f'D.contains({G}("Spelunk")[{held}],Math.round(t))?2*{one}:{one};return 0}};')


def code() -> bytes:
    stars = f'c.asNumber({G}("Spelunk")[49][r])'
    return "".join((
        _listed("Minehead", "m", "MineheadUPG", f'{G}("Research")[8]', 51),
        _listed("SushiStuff", "m", "SushiUPG", f'{G}("Sushi")[2]', 52),
        _listed("JellyOperation", "q", "JellyUPG", f'{G}("Research")[17]', 53),
        'm._customBlock_GamingStatType=function(e,t,i){if("PaletteBonus"==e){for(var s=0;37>s;){var r=s++;'
        f'x=Math.max(1,1+({stars}+Math.floor({stars}/2)))}}return 0}}if("CanWeDoubleBlackstar"==e)return 1;return 0}};',
        'm._customBlock_FarmingStuffs=function(e,t,i){if("ExoticBonusQTY"==e){for(var s=0;80>s;){var i=s++;'
        f'39==i&&({G}("DNSM").h.ExoticFarmBon[i]=Math.min(50,c.asNumber({G}("DNSM").h.ExoticFarmBon[i])))}}'
        'return 0}return 0};',
        f'function g(){{1=={G}("Spelunk")[49][0|c.asNumber(this._GenINFO[204])]&&'
        '1==m._customBlock_GamingStatType("CanWeDoubleBlackstar",0,0)&&'
        f'({G}("Spelunk")[49][0|c.asNumber(this._GenINFO[204])]=2)}}',
        'function h(){return Math.min(.1,.06666666666666667*(1+m._customBlock_Minehead("UpgradeQTY",15,0)/100))}',
        'function k(){return Math.max(.1,1-m._customBlock_FarmingStuffs("ExoticBonusQTY",34,0)/100)}',
        'function n(){return Math.min(.75,(m._customBlock_GamingStatType("ImportItemBonus",5,0)+'
        'm._customBlock_GamingStatType("PaletteBonus",9,0))/100)}',
        'function p(){return 2e9<m._customBlock_Holes("CosmoBonusQTY",2,1)*20?2e9:m._customBlock_Holes("CosmoBonusQTY",2,1)*20}',
        'function u(){return Math.min(90+5*q._customBlock_MainframeBonus(108),k._customBlock_GetTalentNumber(1,458))}',
    )).encode()


def read(raw: bytes) -> Record:
    return BONUS_CAPS.read(parse(raw).root_node, raw)


def test_each_cap_is_read_whichever_way_the_code_writes_it() -> None:
    record = read(code())
    caps = {(str(one["bound"]), one.get("cap")): table(one["rule"])["expression"] for one in rows(record, "caps")}
    assert set(caps) == {("min", 0.1), ("max", 0.1), ("min", 0.75), ("min", 2e9), ("min", None), ("max", 1)}
    assert caps[("min", 2e9)] == 'm._customBlock_Holes("CosmoBonusQTY",2,1)*20'
    raised = next(one for one in rows(record, "caps") if "raised" in one)
    assert table(raised["raised"])["expression"] == "90+5*q._customBlock_MainframeBonus(108)"
    assert rows(record, "own") == [{"block": "FarmingStuffs", "key": "ExoticBonusQTY", "number": 39, "cap": 50.0}]


def _counted(bound: str, cap: float, expression: str) -> dict[str, float | None]:
    held = CappedExpression(expression, (), bound, cap)
    return {str(one.term): held.counted(one) for one in held.reads}


def test_how_much_of_each_bonus_counts() -> None:
    bubbles = f'c.asNumber({G}("DNSM").h.AlchBubbles.h.'
    assert _counted("min", .35, f"{bubbles}Y4)/100") == {"DNSM.AlchBubbles['Y4']": pytest.approx(35)}
    shared = f'1-(c.asNumber({G}("DNSM").h.AlchVials.h.AlchBubbleCost)+{bubbles}BubbleCost))/100'
    assert list(_counted("max", .05, shared).values()) == [pytest.approx(95), pytest.approx(95)]
    kept_off_a_floor = "1+m._customBlock_Companions(45)"
    assert _counted("max", 1, kept_off_a_floor) == {"Companions(45)": None}


def test_a_bonus_that_only_multiplies_is_no_part_of_a_sum() -> None:
    held = CappedExpression("m._customBlock_Companions(1)*m._customBlock_Companions(2)", (), "min", 100)
    first, second = held.reads
    assert held.counted(first) is None
    assert held.counted(first, others=1) == pytest.approx(100)
    assert not held.adds(first, second)


def test_each_doubler_is_read_and_two_black_stars_give_four_times() -> None:
    assert table(read(code()), "doublers") == {
        "GamingStatType.PaletteBonus": {"list": 49, "times": 4.0},
        "Minehead.UpgradeQTY": {"list": 51, "times": 2.0},
        "SushiStuff.UpgradeQTY": {"list": 52, "times": 2.0},
        "JellyOperation.UpgradeQTY": {"list": 53, "times": 2.0},
    }


def test_the_note_says_each_cap_plainly() -> None:
    assert cap_fields(()) == {"caps": None, "capNote": None, "capLines": None}
    note = cap_fields((Cap(50, doubled_by="Organic Labels"), Cap(75, shared=("Shakin' It",), others=2),
                       Cap(1, spends="Sushi Doublers")))["capNote"]
    assert note == ("Stops at {{Numdisplay|50}}, which it reaches only with Organic Labels. "
                    "Shares a limit of {{Numdisplay|75}} with Shakin' It and 2 other bonuses. "
                    "Stops at {{Numdisplay|1}}, so Sushi Doublers add nothing to it.")


def test_a_shared_name_the_game_writes_in_capitals_is_shown_as_a_table_shows_it() -> None:
    note = cap_fields((Cap(100, shared=("BUD COURIER",)),))["capNote"]
    assert note == "Shares a limit of {{Numdisplay|100}} with Bud Courier."


def test_a_capped_place_is_fitted_to_a_line_or_a_growth_toward_a_top_and_a_step_to_neither() -> None:
    line = shaped(lambda amount: amount / 150, "min", 12, 1800)
    assert line.per == pytest.approx(1 / 150)
    assert line.most is None
    growth = shaped(lambda amount: amount / (amount + 1500) * .5, "min", .5, None)
    assert growth.most == pytest.approx(.5)
    assert growth.half == pytest.approx(1500)
    step = shaped(lambda amount: float(math.floor(amount / 9)), "min", 1, None)
    assert (step.per, step.most) == (None, None)


def test_a_step_is_no_cap() -> None:
    assert amount_at(lambda amount: float(math.floor(amount / 9)), "min", 1) is None
    assert amount_at(lambda amount: float(math.floor(amount / 100)), "min", 1, drawn=True) == pytest.approx(100)
    assert amount_at(lambda amount: float(math.floor(amount / 100)), "min", 3) == pytest.approx(300)
    assert amount_at(lambda amount: amount / 150, "min", 12) == pytest.approx(1800)


def test_each_capped_place_is_a_line_in_the_wiki_words_with_its_per_level_formula() -> None:
    start, flat = Part("min", 12, 1800, 0, per=1 / 150), Part("min", .06, 120, 0, per=1 / 2000)
    parts = (start, flat, Part("min", .5, None, 0, most=.5, half=1500))
    assert cap_lines("Bettah Numbahs", parts, 10) == [
        "Starting tile number: +{0.06667 per level}, up to +{{Numdisplay|12}} at level 180.",
        "Chance for a tile number to go up: +{0.5 per level}%, up to +{{Numdisplay|6}}% at level 12.",
        "More chance for a tile number to go up: +{50 × level ÷ (150 + level)}%, never reaching its {{Numdisplay|50}}% limit.",
    ]
    assert cap_lines("Numbahs", (), 1) is None
    with pytest.raises(ValueError, match="name its place capped at 7"):
        cap_lines("Bettah Numbahs", (*parts, Part("min", 7, 70, 0, per=.1)), 10)
    with pytest.raises(ValueError, match="caps no place"):
        cap_lines("Bettah Numbahs", (start, flat), 10)
