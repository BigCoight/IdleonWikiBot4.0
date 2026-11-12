"""The caps the game puts on upgrade amounts, read from its code, and the note a table writes."""

from __future__ import annotations

from idleonwikibot.core.extract.facts import Record
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.upgrade_caps import cap_fields
from idleonwikibot.facts.plumbing.rules.upgrade_caps import UPGRADE_CAPS
from idleonwikibot.facts.shapes.values import rows, table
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
    )).encode()


def read(raw: bytes) -> Record:
    return UPGRADE_CAPS.read(parse(raw).root_node, raw)


def test_each_cap_is_read_with_the_upgrades_and_other_bonuses_it_reads() -> None:
    record = read(code())
    caps = {(str(one["bound"]), one["cap"]): one for one in rows(record, "caps")}
    assert set(caps) == {("min", 0.1), ("max", 0.1), ("min", 0.75)}
    assert caps[("min", 0.1)]["calls"] == [{"block": "Minehead", "key": "UpgradeQTY", "number": 15}]
    assert caps[("max", 0.1)]["others"] == []
    assert caps[("min", 0.75)]["others"] == [{"block": "GamingStatType", "key": "ImportItemBonus", "number": 5}]
    assert rows(record, "own") == [{"block": "FarmingStuffs", "key": "ExoticBonusQTY", "number": 39, "cap": 50.0}]


def test_each_doubler_is_read_and_two_black_stars_give_four_times() -> None:
    assert table(read(code()), "doublers") == {
        "GamingStatType.PaletteBonus": {"list": 49, "times": 4.0},
        "Minehead.UpgradeQTY": {"list": 51, "times": 2.0},
        "SushiStuff.UpgradeQTY": {"list": 52, "times": 2.0},
        "JellyOperation.UpgradeQTY": {"list": 53, "times": 2.0},
    }


def test_the_note_names_the_doubler_and_the_bonuses_a_cap_is_shared_with() -> None:
    assert cap_fields(()) == {"caps": None, "capNote": None}
    note = cap_fields((Cap(50, doubled_by="Organic Labels"), Cap(75, shared=("Shakin' It",), others=2)))["capNote"]
    assert note == ("Capped at {{Numdisplay|50}}, reached only with Organic Labels; at {{Numdisplay|75}}, "
                    "counted together with Shakin' It and 2 other bonuses.")


def test_a_shared_name_the_game_writes_in_capitals_is_shown_as_a_table_shows_it() -> None:
    note = cap_fields((Cap(100, shared=("BUD COURIER",)),))["capNote"]
    assert note == "Capped at {{Numdisplay|100}}, counted together with Bud Courier."
