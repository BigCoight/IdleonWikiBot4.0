"""What the game's screens fill their marks with, and the curves read from them.

The Sushi Station's Bonus screen fills a sushi's knowledge label from the
game's own rule; its Upgrades screen, the bubble screen and the Wind Walker's
Compass fill ``$`` row by row. Each is read from the code and run, never
restated; these tests pin what that gives on 1.22.
"""

from __future__ import annotations

import math
from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.extract.facts import Fact, FactNotFound, Record, read_facts
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.shapes.values import dug, table
from idleonwikibot.facts.world_2.alchemy.alchemy_bubbles.alchemy_bubble_fills import (
    ALCHEMY_BUBBLE_FILLS,
)
from idleonwikibot.facts.world_7.sushi_station.sushi_upgrade_fills import (
    SUSHI_UPGRADE_FILLS,
)
from idleonwikibot.models._core.common.level_curve import LevelCurve, fit_level_curve
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_7.sushi_station.sushi_knowledge_bonus_repo import (
    SushiKnowledgeBonusRepo,
)
from idleonwikibot.repos.world_7.sushi_station.sushi_upgrade_fills_repo import (
    SushiUpgradeFillsRepo,
)
from idleonwikibot.subjects.world_7.sushi_station import sushi_station

ROW = 'a.engine.getGameAttribute("CustomLists").h.Research[32][Math.round(c.asNumber(this._GenINFO[145])+i)]'

#: The screen's shape, cut down: the description, a listed test, a single-row
#: test, and the end of the fills.
SCREEN = (
    f'this._DT1=""+h.string(a.engine.getGameAttribute("CustomLists").h.SushiUPG[0|c.asNumber({ROW})][5]),'
    'this._DT1=y.replace(this._DT1,"{","1"),'
    f'D.contains("2 3".split(" "),{ROW})&&(this._DT1=y.replace(this._DT1,"$",""+Math.round(100*(1+'
    f'c.asNumber(a.engine.getGameAttribute("Sushi")[2][0|c.asNumber({ROW})])/100))/100)),'
    f'6==c.asNumber({ROW})&&(this._DT1=y.replace(this._DT1,"$",""+Math.round(m._customBlock_SushiStuff("MaxCookTier",0,0)+1))),'
    "this._DL1=[]"
)


def read(fact: Fact[Any], code: str) -> Record:
    """``fact`` read from ``code``, as one function of a bundle."""
    raw = ("function screen(){" + code + ";}").encode()
    records, refused = read_facts(parse(raw), raw, (fact,))
    if fact.name in refused:
        raise FactNotFound(refused[fact.name])
    return records[fact.name]


class TestTheScreensFills:
    def test_every_filled_row_is_read_with_its_own_number(self) -> None:
        dollar = table(read(SUSHI_UPGRADE_FILLS, SCREEN), "dollar")
        assert list(dollar) == ["2", "3", "6"]
        # The row expression is written as the row's number, so a repository can
        # run it without knowing where on the screen the upgrade is listed.
        assert 'Sushi")[2][0|c.asNumber(3)]' in dug(dollar, str, "3")
        assert dollar["6"] == '""+Math.round(m._customBlock_SushiStuff("MaxCookTier",0,0)+1)'

    def test_a_screen_not_in_the_shape_is_refused(self) -> None:
        with pytest.raises(FactNotFound):
            read(SUSHI_UPGRADE_FILLS, SCREEN.replace("[5]", "[6]"))

    def test_a_renamed_build_reads_the_same(self) -> None:
        # The minifier renames every module receiver between builds; the
        # record is the bundle's text, so only the receivers in it move.
        renamed = SCREEN.replace("y.replace", "z.replace").replace("D.contains", "Q.contains")
        assert read(SUSHI_UPGRADE_FILLS, renamed) == read(SUSHI_UPGRADE_FILLS, SCREEN)


class TestTheCurveFit:
    def test_a_rounded_multiplier_is_one_plus_a_hundredth_per_level(self) -> None:
        found = fit_level_curve(lambda level: round(100 * (1 + level / 100)) / 100)
        assert found == LevelCurve(kind="add", base=1, per=0.01)

    def test_a_value_that_does_not_move_is_a_constant(self) -> None:
        assert fit_level_curve(lambda level: 1.5) == LevelCurve(kind="constant", base=1.5)

    def test_the_games_discount_is_read_through_its_rounding(self) -> None:
        found = fit_level_curve(lambda level: round(1e4 * (1 - 1 / (1 + 2 * level / 100))) / 100)
        assert found == LevelCurve(kind="cheaper", per=2)

    def test_a_step_is_read_where_the_small_levels_show_it(self) -> None:
        # ceil(level / 4) lies on a quarter a level at 100, 200 and 700; levels 1
        # to 3 show it is a step.
        found = fit_level_curve(lambda level: float(math.ceil(level / 4)))
        assert found == LevelCurve(kind="ceil", per=1, every=4)

    def test_a_doubling_is_read_at_the_interval_the_game_doubles_on(self) -> None:
        found = fit_level_curve(lambda level: 3.0 * level * 2 ** math.floor(level / 50))
        assert found == LevelCurve(kind="double", per=3, every=50)

    def test_a_value_on_no_curve_is_refused(self) -> None:
        # A square is neither linear nor the discount: no notation is guessed.
        assert fit_level_curve(lambda level: float(level * level)) is None


class TestOnTheLatestBuild:
    """Pinned to 1.22."""

    def test_a_sushis_bonus_per_level_grows_with_its_tier(self, cut_source: Source) -> None:
        bonus = {int(one.index): one for one in cut_source.repo(SushiKnowledgeBonusRepo).as_list}
        assert len(bonus) == 64
        # Fish Eggs, base 20, tier 1; Live Squid, base 10, tier 20: 10 * (1 + 19/30).
        assert bonus[0].per_level == 20
        assert bonus[19].per_level == pytest.approx(10 * (1 + 19 / 30))
        assert all(one.perfected_per_level == 2 * one.per_level for one in bonus.values())

    def test_each_upgrades_dollar_is_what_the_screen_computes(self, cut_source: Source) -> None:
        fills = {int(one.row): one.curve for one in cut_source.repo(SushiUpgradeFillsRepo).as_list}
        assert fills[2] == LevelCurve(kind="add", base=1, per=0.01)
        assert fills[6] == LevelCurve(kind="add", base=1, per=1)
        assert fills[36] == LevelCurve(kind="cheaper", per=1)
        assert fills[14] == LevelCurve(kind="constant", base=1.5)
        # Fuel figures, sparks and sushi found are the station's own state.
        assert {row for row, curve in fills.items() if curve is None} == {1, 8, 25, 28, 29}

    def test_the_data_page_carries_each_fill(self, cut_source: Source) -> None:
        upgrades = {row["row"]: row for row in sushi_station.sushi_upgrade_rows(cut_source)}
        assert upgrades[36]["dollarCurve"].published() == {"kind": "cheaper", "per": 1}
        assert upgrades[14]["dollarValue"] == 1.5
        assert upgrades[8]["dollarReadsSave"] is True
        assert "dollarCurve" not in upgrades[41]
        sushi = sushi_station.sushi_rows(cut_source)
        assert sushi[0]["knowledgeCurve"].published() == {"kind": "add", "per": 20}
        assert {row["perfectedTimes"] for row in sushi} == {2}


class TestTheBubbleScreensDollar:
    SCREEN = (
        'this._DummyList=a.engine.getGameAttribute("CustomLists").h.AlchemyDescription'
        "[this._DummyNumber][this._DummyNumber2],"
        '0==this._DummyNumber&&5==this._DummyNumber2?this._DummyText=y.replace(this._DummyText,"$",""+f(x)):'
        '0==this._DummyNumber&&7==this._DummyNumber2?(this._DummyText=y.replace(this._DummyText,"{",""+v),'
        'this._DummyText=y.replace(this._DummyText,"$","Pickaxes_and_Fishing_Rods.")):0,'
        "a.engine.gameAttributes.h.DummyText=this._DummyText"
    )

    def test_a_string_is_kept_and_an_expression_reads_the_player(self) -> None:
        assert read(ALCHEMY_BUBBLE_FILLS, self.SCREEN) == {
            "literals": {"0:7": "Pickaxes and Fishing Rods."}, "from_save": ["0:5"]}


def test_gives_every_compass_upgrade_its_curve(cut: Callable[..., Version]) -> None:
    from idleonwikibot.repos.world_6.compass.compass_upgrade_fill_repo import (
        CompassUpgradeFillRepo,
    )

    fills = {one.index: one for one in Source.for_version(cut()).repo(CompassUpgradeFillRepo).as_list}
    assert len(fills) == 173 and all(one.bonus is not None for one in fills.values())
    # Moon of Sneak doubles every 50 levels; Knockoff Compass's $ is its bonus
    # as the game's discount; a drop chance's $ reads the player.
    assert fills[45].bonus == LevelCurve(kind="double", per=1, every=50)
    assert fills[36].dollar == LevelCurve(kind="cheaper", per=1)
    assert fills[4].dollar is None and fills[4].dollar_reads_save


def test_reads_each_minehead_dollar(cut: Callable[..., Version]) -> None:
    from idleonwikibot.repos.world_7.minehead.minehead_upgrade_fill_repo import (
        MineheadUpgradeFillRepo,
    )

    fills = {one.row: one for one in Source.for_version(cut()).repo(MineheadUpgradeFillRepo).as_list}
    # A list picked by level is read as the list; a multiplier keeps the x the
    # screen writes after it; the discount is the game's.
    assert fills[12].words is not None and fills[12].words[:3] == ["1.0", "1.2", "1.4"] and fills[12].unit == "x"
    assert fills[14].curve == LevelCurve(kind="add", base=1.5, per=0.01) and fills[14].unit == "x"
    assert fills[26].curve == LevelCurve(kind="cheaper", per=1)
    # 1 in ceil(100 / (1 + level / 100)) lies on no curve the notation writes.
    assert not fills[23].readable
    # Numbahs shows the next level's number: what each level gives, 1 to 19.
    assert fills[1].words is not None and fills[1].words[:3] == ["1", "2", "3"] and fills[1].words[-1] == "19"
    # The grid sentence is the game's up to the player's own figures; its sizes are Research[9].
    assert fills[2].sentence == "Expands your grid to $ tiles"
    assert fills[2].words is not None and fills[2].words[1] == "4x3" and fills[2].words[-1] == "12x6"
    assert fills[28].sentence == "+{% Mine Currency per POW 10 of your best ever hit" and fills[28].words is None


def test_a_written_unit_and_a_level_list_are_read_apart() -> None:
    from idleonwikibot.repos._core.screen_fill import level_list, number_and_unit

    multiplier = 'y.replace(""+k._customBlock_NotateNumber(m._customBlock_Minehead("BluecrownMulti",0,0),"MultiplierInfo"),"#","")+"x"'
    assert number_and_unit(multiplier) == ('m._customBlock_Minehead("BluecrownMulti",0,0)', "x")
    assert level_list('"0 10 20".split(" ")[0|m._customBlock_Minehead("UpgradeQTY",17,0)]+"%"') == (["0", "10", "20"], "%", 17)


def test_fits_the_fountains_own_share(cut: Callable[..., Version]) -> None:
    from idleonwikibot.repos.world_5.the_caverns.fountain.fountain_upgrade_fill_repo import (
        FountainUpgradeFillRepo,
    )

    fills = {(one.water, one.index): one.curve for one in Source.for_version(cut()).repo(FountainUpgradeFillRepo).as_list}
    # Currency kept at capacity: 10 + 50 x bonus / (100 + bonus), a decay over a base.
    assert fills[(0, 8)] is not None and fills[(0, 8)].kind == "decay" and fills[(0, 8)].base == 10
    # 1 + min(4, 4 x bonus) + bonus / 100 jumps when the first level is bought.
    assert fills[(0, 12)] == LevelCurve(kind="add", base=5, per=0.1)
    # min(16, 1 + bonus) is capped past the levels it is run at: no curve.
    assert fills[(0, 10)] is None


def test_the_guild_screen_reads_its_marks_and_second_lines() -> None:
    from idleonwikibot.core.extract.locate import parse
    from idleonwikibot.facts.account.guild_bonuses.guild_bonus_screen import (
        GUILD_BONUS_SCREEN,
    )

    code = (
        # The screen is found by its bonus row, `_DummyList3`, as on 1.22.
        b'function f(){x=this._DummyList3;'
        b'y.replace(this._DummyText,"}",""+w._customBlock_FormatBonuses(100-x._customBlock_ArbitraryCode5Inputs(a,b,c)),'
        b'this._DummyText=y.replace(this._DummyText,"]",""+Math.round(c.asNumber(this._GenINFO[59][0|c.asNumber(this._GenINFO[64])])+10)),'
        b'0==this._GenINFO[64]?0<w._customBlock_SinTime(.6)&&(this._DummyText="...Storage_Chest_every_week._Next_in_"+w.t()):'
        b'9==this._GenINFO[64]?0<w._customBlock_SinTime(.5)&&(this._DummyText="...Upgrading_this_DECREASES_the_bonus_%@GP,_but_raises_the_Cap"):0}'
    )
    # A line running into a readout (a timer) ends at its last sentence.
    assert GUILD_BONUS_SCREEN.read(parse(code).root_node, code) == {"inverseOf": 100, "membersFrom": 10, "continued": {
        "0": "...Storage Chest every week.",
        "9": "...Upgrading this DECREASES the bonus % GP, but raises the Cap"}}



def test_the_justice_endings_are_the_judges_two_lines() -> None:
    from idleonwikibot.core.extract.locate import parse
    from idleonwikibot.facts.world_5.the_caverns.monuments.justice_endings import (
        JUSTICE_ENDINGS,
    )

    code = (b'function f(){Object.prototype.hasOwnProperty.call(e._GenINFO[143].h,"NoRewards!")'
            b'?e._GenINFO[75]="So_uh..._next_time...":e._GenINFO[75]="Well_that_was_stressful!"}')
    assert JUSTICE_ENDINGS.read(parse(code).root_node, code) == {
        "none": "So_uh..._next_time...", "chests": "Well_that_was_stressful!"}


def test_basic_cogs_reach_one_more_body_per_tier(cut: Callable[..., Version]) -> None:
    from idleonwikibot.repos.world_3.construction.basic_cog_repo import (
        BasicCogBodyFacts,
        BasicCogTierRepo,
    )

    cut_source = Source.for_version(cut())
    tiers = cut_source.repo(BasicCogTierRepo).as_list
    # Nooby from the start; Decent at 15, Superb at 40, Ulti at 70; one more body each.
    assert [(one.name, one.from_level, one.most) for one in tiers] == [
        ("Nooby", None, 1), ("Decent", 15, 2), ("Superb", 40, 3), ("Ulti", 70, 4)]
    bodies = cut_source.repo(BasicCogBodyFacts).as_list
    assert [one.code for one in bodies][:2] == ["A00", "A0"]
    assert {one.code: one.name for one in bodies}["B4"] == "Penta"


def test_the_jar_collectibles_first_page_holds_the_rolls_shorter_list() -> None:
    from idleonwikibot.core.extract.locate import parse
    from idleonwikibot.facts.world_5.the_caverns.jar_collectibles.jar_collectible_pages import (
        JAR_COLLECTIBLE_PAGES,
    )

    loop = 's=i++,0==a.engine.getGameAttribute("Holes")[24][s]&&this._DL1.push(s)'
    code = (f'function f(){{if(this._DL1=[],1==k._customBlock_Holes("JarExtraUI",2,0))for(i=0;40>i;){loop};'
            f'else for(i=0;16>i;){loop}}}').encode()
    assert JAR_COLLECTIBLE_PAGES.read(parse(code).root_node, code) == {"first": 16, "all": 40}


def test_the_lamps_curved_wish_costs_are_read_with_their_limit() -> None:
    from idleonwikibot.core.extract.locate import parse
    from idleonwikibot.facts.world_5.the_caverns.the_lamp.lamp_wish_costs import (
        LAMP_WISH_COSTS,
    )

    level = 'c.asNumber(a.engine.getGameAttribute("Holes")[21][0|t])'
    code = (f'function f(e,t){{if("LampWishCost"==e)return 0==t?11>{level}?Math.floor(1+(2*{level}+Math.pow({level},2))):999999'
            f':2==t?Math.floor(1+(2*{level}+Math.pow({level},1.7))):0}}').encode()
    assert LAMP_WISH_COSTS.read(parse(code).root_node, code) == {
        "0": {"base": 1.0, "per": 2.0, "power": 2.0, "below": 11},
        "2": {"base": 1.0, "per": 2.0, "power": 1.7},
    }


def test_a_bravery_foe_past_the_list_is_named_by_the_games_text() -> None:
    from idleonwikibot.core.extract.locate import parse
    from idleonwikibot.facts.world_5.the_caverns.monuments.bravery_overflow_name import (
        BRAVERY_OVERFLOW_NAME,
    )

    counter = 'c.asNumber(n.__cast(a.engine.getGameAttribute("PixelHelperActor")[25].behaviors.getBehavior("ActorEvents_670"),Ea)._GenINFO[76])'
    holes = 'a.engine.getGameAttribute("CustomLists").h.HolesInfo[33]'
    code = (f'function f(e){{if("Bravery_EnemyName"==e)return {counter}<{holes}.length?'
            f'{holes}[0|{counter}]:";]_BORED_GAMER_"+Math.round({counter}+1-{holes}.length)}}').encode()
    assert BRAVERY_OVERFLOW_NAME.read(parse(code).root_node, code) == {"prefix": ";]_BORED_GAMER_", "list": 33}


def test_a_monument_reward_first_appears_where_the_highest_roll_reaches_it() -> None:
    from idleonwikibot.core.extract.locate import parse
    from idleonwikibot.facts.world_5.the_caverns.monuments.monument_reward_waves import (
        MONUMENT_REWARD_WAVES,
    )

    w = "c.asNumber(this._GenINFO[{}])"
    def roll(slot: int, counter: int, body: str) -> str:
        return (f"this._DN1=c.randomInt(0,0|Math.min(9,{body.format(c=w.format(counter))}));"
                f"this._GenINFO[{slot}][s]=this._DN1;")
    def screen(slot: int, offset: str) -> str:
        return (f'this._DN2=c.asNumber(this._GenINFO[{slot}][i]),this._DT1=10==this._DN2?"+1_Opal":'
                f'"+"+h.string(a.engine.getGameAttribute("CustomLists").h.HolesInfo[32][{offset}]);')
    bravery = "2+(Math.min(1,{c}/2)+(Math.min(3,{c}/4)+Math.min(3,Math.floor(Math.pow(c.randomFloat(),2)*{c}/15))))"
    justice = "2+(Math.min(1,{c}/11)+(Math.min(3,{c}/16)+Math.min(3,Math.floor(Math.pow(c.randomFloat(),2)*{c}/25))))"
    wisdom = ("Math.max(2,2+(Math.min(1,{c}/4)+(Math.min(3,({c}+2)/4)+"
              "Math.min(3,Math.floor(Math.pow(c.randomFloat(),2)*({c}+2)/3)))))")
    code = ("function f(){" + roll(91, 76, bravery) + roll(138, 131, justice) + roll(207, 196, wisdom)
            + screen(91, "0|this._DN2") + screen(138, "this._DN2+10|0") + screen(207, "this._DN2+20|0") + "}").encode()
    assert MONUMENT_REWARD_WAVES.read(parse(code).root_node, code) == {
        "0": [1, 1, 1, 3, 5, 9, 13, 17, 32, 47],
        "1": [1, 1, 1, 8, 17, 27, 33, 49, 52, 77],
        "2": [1, 1, 1, 2, 3, 4, 6, 7, 9, 11],
    }


def test_caverns_data_carries_the_wishes_waves_and_foes(cut: Callable[..., Version]) -> None:
    from idleonwikibot.subjects.world_5.the_caverns.buff_caverns import lamp_rows
    from idleonwikibot.subjects.world_5.the_caverns.monuments import (
        bravery_lines,
        monument_rows,
    )

    cut_source = Source.for_version(cut())
    wishes = {one["name"]: one for one in lamp_rows(cut_source)}
    assert wishes["More Wishes"]["costCurve"] == {"base": 1, "per": 2, "power": 2, "below": 11}
    assert wishes["World 4 Stuff"]["costFill"].published() == {"kind": "intervalAdd", "x1": 1, "x2": 5, "counter": "wish"}
    assert wishes["World 4 Stuff"]["fills"]["{"].published() == {"kind": "add", "per": 25, "counter": "wish"}
    assert "costFill" not in wishes["Another Try"] and wishes["Another Try"]["base"] == 6
    assert [one["wave"] for one in monument_rows(cut_source)[1]["rewards"]] == [1, 1, 1, 8, 17, 27, 33, 49, 52, 77]
    assert bravery_lines(cut_source)["foes"][-1]["foe"] == ";] BORED GAMER 1"


def test_a_joined_text_is_cut_into_its_pieces_and_a_level_entry_is_read() -> None:
    from idleonwikibot.repos._core.screen_fill import list_entry, pieces

    entry = ('y.replace(""+h.string(a.engine.getGameAttribute("CustomLists").h.Research[9]'
             '[c.asNumber(a.engine.getGameAttribute("Research")[8][2])+1|0]),",","x")')
    assert pieces('"Expands_your_grid_to_"+' + entry + '+"_tiles"') == ['"Expands_your_grid_to_"', entry, '"_tiles"']
    assert pieces('"a+b"+f(1+2)') == ['"a+b"', "f(1+2)"]
    assert list_entry(entry) == {"section": "Research", "index": 9, "row": 2, "next": True, "replace": (",", "x")}
    assert list_entry('"x"') is None


def test_the_amplifiers_effects_are_formulas_of_their_level() -> None:
    from idleonwikibot.core.extract.code_literals import branch_value, function_body
    from idleonwikibot.core.extract.locate import parse
    from idleonwikibot.facts.world_5.the_caverns.the_den.amp_debuffs import AMP_DEBUFFS

    level = 'c.asNumber(a.engine.getGameAttribute("Holes")[12][{}])'
    code = ('q._customBlock_Holes=function(e,t){if("AmpDebuff"==e)return 0==t?(5e3+800*' + level.format(0)
            + ')*Math.pow(1.25,' + level.format(0) + '):1==t?5*' + level.format(1) + ':' + level.format(2)
            + '/10;return 0};').encode()
    branch = branch_value(function_body(parse(code).root_node, code, "Holes"), code, "AmpDebuff")
    assert AMP_DEBUFFS.read(branch, code) == {"0": "(5000 + 800 * L) * pow(1.25, L)", "1": "5 * L", "2": "L / 10"}


def test_amplifiers_fill_from_the_game(cut: Callable[..., Version]) -> None:
    from idleonwikibot.subjects.world_5.the_caverns.monuments import amplifier_rows

    rows = amplifier_rows(Source.for_version(cut()))
    assert rows[0]["formula"] == "(5000 + 800 * L) * pow(1.25, L)"
    assert rows[2]["curve"].published() == {"kind": "add", "per": 5} and rows[7]["curve"].published() == {"kind": "add", "per": 0.1}
    assert rows[5]["curve"].published() == {"kind": "add", "per": 1, "base": 1}


def test_jewels_a_tesseract_upgrade_unlocks_name_it(cut: Callable[..., Version]) -> None:
    from idleonwikibot.subjects.world_4.laboratory.laboratory import _jewels

    jewels = {one["name"]: one for one in _jewels(Source.for_version(cut()))}
    assert jewels["North Winds Jewel"]["unlockedBy"] == "Jewel of the North Winds"
    assert jewels["Deadly Wrath Jewel"]["unlockedBy"] == "Jewel of Deadly Wrath"
    assert "unlockedBy" not in jewels["Pure Opal Rhombol"]


#: Orion's screen as 1.03c writes it, cut to the upgrade's three fills.
ORION = (
    'this._DT1=""+h.string(a.engine.getGameAttribute("CustomLists").h.Owlz[i][5]),'
    'this._DT1=C.replace(this._DT1,"{",""+k._customBlock_NotateNumber(Math.pow(Math.round(3+2*'
    'm._customBlock_Summoning("OwlMegafeather",6,0)),c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[258])'
    '+1),"Big")),this._DT1=C.replace(this._DT1,"}",""+k._customBlock_NotateNumber(c.asNumber("1 0 5 10 0 5 1 20 0"'
    '.split(" ")[i])*c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[254+i]),"Big")),'
    'this._DT1=C.replace(this._DT1,"@",""+Math.floor(1e4*(1-1/(1+10*c.asNumber(a.engine.getGameAttribute('
    '"OptionsListAccount")[254+i])/100)))/100)'
)


def test_orions_fills_read_whatever_the_upgrade_index_is_named() -> None:
    from idleonwikibot.facts.world_1.orion.orion_fills import ORION_FILLS

    # 1.04 to 1.20b name the index `s` and the receiver `B`; a reader of the
    # text refused those 35 builds.
    renamed = ORION.replace("[i]", "[s]").replace("+i]", "+s]").replace("C.replace", "B.replace")
    expected = {"per_level": [1.0, 0.0, 5.0, 10.0, 0.0, 5.0, 1.0, 20.0, 0.0],
                "discount_per_level": 10.0, "restart_base": 3.0}  # fmt: skip
    assert read(ORION_FILLS, ORION) == expected
    assert read(ORION_FILLS, renamed) == expected
