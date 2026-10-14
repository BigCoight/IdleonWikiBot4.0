"""Toilet Paper Postage's highest level and the Liquid Shop book's levels, read from the code.

The readers are checked on snippets written the way the minified bundle writes them; the rows on
build 1.22.
"""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.misc.talent_cap_bubble import TALENT_CAP_BUBBLE
from idleonwikibot.facts.world2.liquid_shop_book_levels import LIQUID_SHOP_BOOK_LEVELS
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects.talent import talent_rows

CAP = 'a.engine.getGameAttribute("SkillLevelsMAX")'


def test_the_cap_is_a_bubble_plus_a_meal() -> None:
    source = (f'function f(){{0<c.asNumber({CAP}[625])&&({CAP}[625]=Math.floor(Math.max(1,c.asNumber('
              'a.engine.getGameAttribute("CauldronInfo")[3][5])+q._customBlock_MealBonus("TPpete"))))}').encode()
    record = TALENT_CAP_BUBBLE.read(parse(source).root_node, source)
    assert record == {"talent": 625, "least": 1, "cauldron": 3, "bubble": 5, "meal": "TPpete"}


def test_the_book_climbs_after_a_dream() -> None:
    source = (b'function f(){"4"==this._TRIGGERtext&&(this._GenINFO[98]=4*c.randomInt(1,26),'
              b'-1==c.asNumber(a.engine.getGameAttribute("WeeklyBoss").h.d_8)&&25>c.randomInt(1,100)&&'
              b'(this._GenINFO[98]=c.randomInt(101,150),25>c.randomInt(1,100)&&(this._GenINFO[98]=c.randomInt(151,204))),'
              b'this._DTreward=""+k._customBlock_GiveItem("TalentBook1",Math.round(c.asNumber("3621"+'
              b'h.string(this._GenINFO[98])))))}')
    record = LIQUID_SHOP_BOOK_LEVELS.read(parse(source).root_node, source)
    assert record == {"step": 4, "rolls": 26, "dream": 8, "climb_chance": 25, "climb_low": 101, "climb_high": 150,
                      "top_chance": 25, "top_low": 151, "top_high": 204}


def test_the_talent_rows_on_1_22(extracted: Callable[[str], Version]) -> None:
    rows = {row["id"]: row for row in talent_rows(Source.for_version(extracted("1.22")))}
    assert rows[625]["capFrom"] == {"least": 1, "bubble": "STAMP TRAMP", "meal": "Buncha Banana"}
    shop = [(one["low"], one["high"], one.get("chance"), one.get("dream")) for one in rows[621]["books"]]
    assert shop == [(4, 104, None, None), (101, 150, 0.1875, 9), (151, 204, 0.0625, 9)]
    assert rows[621]["maxLevel"] == 204


def test_bounds_buffs_and_casts_on_1_22(extracted: Callable[[str], Version]) -> None:
    rows = {row["id"]: row for row in talent_rows(Source.for_version(extracted("1.22")))}
    assert rows[483]["bounds"] == [{"bonus": 2, "most": 4}]
    assert rows[59]["bounds"] == [{"bonus": 1, "most": 1.2}]
    assert rows[318]["buff"] == {"seconds": 360}
    assert rows[302]["buff"] == {"seconds": 30, "raisedBy": "Some Commandments", "raisedBonus": 1}
    assert rows[499]["casts"] == [{"talent": "Mini Fireball", "chance": 0.45}, {"talent": "Floor Is Lava", "chance": 0.33},
                                  {"talent": "Tornado", "chance": 0.22}]


def test_a_bound_on_a_bonus_read_bare_elsewhere_is_not_kept() -> None:
    from idleonwikibot.facts.misc.talent_bonus_rules import read_talent_bonus_rules

    source = (b"function f(){a=Math.min(4,k._customBlock_GetTalentNumber(2,483));b=k._customBlock_GetTalentNumber(1,9);"
              b"c=Math.max(1,k._customBlock_GetTalentNumber(1,9));if(0<k._customBlock_GetTalentNumber(2,483))d=1;"
              b"x._customBlock_AddBuffType(318,360);if(499==e).45>c.randomFloat()?Ye._customBlock_CastAttackofID1(451):"
              b"Ye._customBlock_CastAttackofID1(467)}")
    record = read_talent_bonus_rules(parse(source).root_node, source)
    assert record["bounds"] == {"483": [{"bonus": 2, "most": 4.0}]}
    assert record["partial"] == ["9:1"]
    assert record["buffs"] == {"318": {"seconds": 360.0}}
    assert record["casts"] == {"499": [{"talent": 451, "chance": 0.45}, {"talent": 467, "chance": 0.55}]}


def test_the_screen_totals_on_1_22(extracted: Callable[[str], Version]) -> None:
    rows = {row["id"]: row for row in talent_rows(Source.for_version(extracted("1.22")))}
    assert rows[86]["screenTotal"] == {"scale": "log10"}
    assert rows[101]["screenTotal"] == {"scale": "log10"}
    assert rows[530]["screenTotal"] == {"scale": "steps", "per": 10}
    assert sum("screenTotal" in row for row in rows.values()) >= 54


def test_crystal_countdown_and_polytheism_on_1_22(extracted: Callable[[str], Version]) -> None:
    rows = {row["id"]: row for row in talent_rows(Source.for_version(extracted("1.22")))}
    assert rows[41]["skills"] == ["Mining", "Smithing", "Chopping", "Fishing", "Alchemy", "Catching", "Trapping",
                                  "Construction", "Worship"]
    assert rows[505]["godByLevelModulo"] == 10
