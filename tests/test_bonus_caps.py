"""The caps the game puts on its bonuses, read from its code, how much of each bonus counts, and the note a table writes."""

from __future__ import annotations

import math
from collections.abc import Callable

import pytest

from idleonwikibot.core.bonuses.caps import CappedExpression, amount_at
from idleonwikibot.core.extract.facts import Record
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.upgrade_caps import (
    cap_fields,
    cap_lines,
    capped_note,
    hidden_cap_note,
)
from idleonwikibot.facts.plumbing.rules.bonus_caps import BONUS_CAPS
from idleonwikibot.facts.shapes.values import rows, table
from idleonwikibot.models.overrides.wiki.hidden_caps import HiddenCapsFile
from idleonwikibot.models.plumbing.bonus_index.bonus_cap import (
    BonusCap,
    CapHolds,
    CappedBonus,
)
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonusGrant
from idleonwikibot.overrides.constants.world_7.jelly_operation import NO_LIMIT
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.bonus_index.bonus_cap_repo import BonusCapRepo
from idleonwikibot.repos.plumbing.rules.bonus_caps_facts import BonusCapsFacts
from idleonwikibot.repos.world_7.luminous_menagerie.doublable_upgrades_repo import (
    DoublableUpgradesRepo,
)
from idleonwikibot.views.bonus_caps import Meets, MetCap, Reached
from idleonwikibot.views.plumbing.bonus_index.capped_bonuses import (
    CappedBonuses,
    CappedListing,
)
from idleonwikibot.views.plumbing.bonus_index.hidden_caps import (
    HiddenCap,
    HiddenCaps,
    Loaded,
)
from idleonwikibot.views.upgrade_cap_parts import Part, shaped
from idleonwikibot.views.upgrade_caps import (
    LEVELLED,
    OWNED,
    Cap,
    Doubling,
    doubling,
    row_tops,
    upgrade_caps,
)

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


def test_a_raised_limit_goes_as_far_as_its_own_limit_lets_it() -> None:
    raised = CappedExpression("Math.min(90+5*q._customBlock_MainframeBonus(108),98+Math.min("
                              f'c.asNumber({G}("DNSM").h.AlchBubbles.h.nonFoodACTIVE),1))', (), "min", 0)
    assert raised.most == 99
    assert [raised.reaches_most(read) for read in raised.reads] == [pytest.approx(1.8), pytest.approx(1)]
    unstopped = CappedExpression(f'100+160*c.asNumber({G}("GemItemsPurchased")[71])', (), "min", 0)
    assert unstopped.most is None and unstopped.reaches_most(unstopped.reads[0]) is None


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


def _met(*reached: tuple[float | None, float | None, float]) -> MetCap:
    """A cap whose bonuses each fill it at ``counted``, reach ``most`` and are doubled ``times``."""
    held = [Reached(CappedBonus(grant=StatBonusGrant(repository="R", key=str(at), name=str(at), term="t"), counted=counted),
                    most, Doubling("Prisma Bubble", times)) for at, (counted, most, times) in enumerate(reached)]
    return MetCap(BonusCap(bound="min", cap=1, code="x", holds=CapHolds.Sum, bonuses=[one.bonus for one in held]), tuple(held))


def test_a_cap_is_met_alone_together_only_doubled_or_not_at_all() -> None:
    assert _met((35, 40, 1)).meets is Meets.Met
    assert _met((90, 60, 1), (90, 40, 1)).meets is Meets.Met
    assert _met((50, 25, 2)).meets is Meets.Matched
    assert _met((50, 20, 2)).meets is Meets.Short
    assert _met((50, None, 2)).meets is Meets.Open
    assert _met((95, 40, 3)).needs_doubler
    assert not _met((35, 40, 3)).needs_doubler


def test_the_note_on_a_hidden_cap() -> None:
    assert hidden_cap_note([]) is None
    assert hidden_cap_note([HiddenCap(limit=35, unit="%", level=7)]) == "Stops at {{Numdisplay|35}}%, at level 7."
    assert hidden_cap_note([HiddenCap(limit=95, unit="%", doubled_by="Prisma Bubble")]) == (
        "Stops at {{Numdisplay|95}}%, which it reaches only as a Prisma Bubble.")
    assert hidden_cap_note([HiddenCap(limit=80, unit="%", about="Mastery", shared=list("abcdef"))]) == (
        "Mastery stops at {{Numdisplay|80}}%, counting 6 other bonuses.")
    assert hidden_cap_note([HiddenCap(limit=80, unit="%", shared=["ANGELPIN"])]) == "Shares a limit of {{Numdisplay|80}}% with Angelpin."


def test_a_row_holds_the_caps_named_for_it_with_the_games_figures(cut_build: Version) -> None:
    held = Loader.for_version(cut_build).get(HiddenCaps)
    said = {name: hidden_cap_note(held.of_row(repository, name)) for repository, name in (
        ("AlchemyBubbleRepo", "GIFTS ABOUND"), ("AlchemyBubbleRepo", "ANVILNOMICS"),
        ("AlchemyBubbleRepo", "VENISON MALT"), ("ItemRepo", "Ball Timer Stamp"), ("MenagerieBoostRepo", "7"),
        ("CompanionRepo", "Cool Bird"), ("SailingArtifactRepo", "Ender Pearl"), ("CompassUpgrade", "Fire Weapon Drops"))}
    assert said == {
        "GIFTS ABOUND": "Stops at {{Numdisplay|35}}%.",
        "ANVILNOMICS": "Stops at {{Numdisplay|90}}%, which it reaches only as a Prisma Bubble.",
        "VENISON MALT": "Shares a limit of {{Numdisplay|90}}% with Blue Flav.",
        "Ball Timer Stamp": "Stops at {{Numdisplay|10}} hours, at level 150.",
        "7": "Stops at {{Numdisplay|50}}x, at level 49.",
        # An upgraded pet's 6x, held to the 1 and at most 4 more.
        "Cool Bird": "Stops at {{Numdisplay|5}}x.",
        # Values the code reads by their own name, not through a stat's row.
        "Ender Pearl": "Stops at {{Numdisplay|6}}%.",
        "Fire Weapon Drops": "The Weapon Power it adds stops at {{Numdisplay|240}}%. The Speed it adds stops at {{Numdisplay|180}}%.",
    }
    meal, = held.of_row("TalentRepo", "Free Meal")
    assert (meal.limit, meal.raised_to, len(meal.shared)) == (90, 99, 5)
    assert held.of_row("TalentRepo", "No Such Talent") == []


def test_every_cap_the_file_names_is_one_the_newest_build_holds(newest: Callable[[], Version]) -> None:
    version = newest()
    loader = Loader.for_version(version)
    if not loader.get(BonusCapRepo).as_list:
        pytest.skip("the newest build's facts were read before `bonus_caps` was one: extract --facts-only")
    held = {key for key, _ in loader.get(HiddenCaps).items()}
    assert held == {f"{one.repository}|{one.key}" for one in override_file(HiddenCapsFile).noted}
    assert "HiddenCaps" not in version.problems_by_repository()


def test_an_upgrades_capped_places_are_lines_and_another_rows_caps_a_sentence() -> None:
    held = CappedListing(repository="AlchemyBubbleRepo", key="Kazam Cauldron: GIFTS ABOUND", hidden_caps=[HiddenCap(limit=35, unit="%")])
    assert capped_note(held) == "Stops at {{Numdisplay|35}}%."
    spent = CappedListing(repository="ExoticMarketUpgradeRepo", key="FREEXOTIC", hidden_caps=[], upgrade_caps=(Cap(50, "Organic Labels"),))
    assert capped_note(spent) == "Stops at {{Numdisplay|50}}, which it reaches only with Organic Labels."


def test_every_capped_row_is_listed_once_with_a_name_words_and_its_page(newest: Callable[[], Version]) -> None:
    loader = Loader.for_version(newest())
    if not loader.get(BonusCapRepo).as_list:
        pytest.skip("the newest build's facts were read before `bonus_caps` was one: extract --facts-only")
    listed = loader.get(CappedBonuses)
    assert {key for key, _ in loader.get(HiddenCaps).items()} <= {key for key, _ in listed.items()}
    names = [one.listed_name for one in listed.as_list]
    assert len(set(names)) == len(names)
    for one in listed.as_list:
        assert one.listed_name and one.words and one.system and one.page and capped_note(one), one.key


def test_an_upgrade_no_doubler_can_be_put_on_is_never_doubled(newest: Callable[[], Version]) -> None:
    source = Loaded(newest())
    if source.repo(BonusCapsFacts).row() is None:
        pytest.skip("the newest build's facts were read before `bonus_caps` was one: extract --facts-only")
    for (block, key), repository in LEVELLED.items():
        listed = set(source.repo(DoublableUpgradesRepo).by_key[OWNED[(block, key)]].rows)
        rows = range(len(source.repo(repository).as_list))
        assert listed < set(rows)
        assert {row for row in rows if doubling(source, block, key, row)} == listed
        tops = row_tops(source, block, key, NO_LIMIT)
        caps = upgrade_caps(source, block, key, tops)
        for row in set(rows) - listed:
            most = tops[row]
            assert most is None or all(one.shared or one.others or one.cap < most for one in caps.of(row))


def test_a_shared_cap_its_upgrades_never_pass_is_no_note(newest: Callable[[], Version]) -> None:
    source = Loaded(newest())
    if source.repo(BonusCapsFacts).row() is None:
        pytest.skip("the newest build's facts were read before `bonus_caps` was one: extract --facts-only")
    for block, key in LEVELLED:
        tops = row_tops(source, block, key, NO_LIMIT)
        names = {str(one.name): row for row, one in enumerate(source.repo(LEVELLED[(block, key)]).as_list)}
        for row, held in upgrade_caps(source, block, key, tops).by_number.items():
            for cap in held:
                if cap.shared and not cap.others and all(name in names for name in cap.shared):
                    counted = [tops[one] for one in (row, *(names[name] for name in cap.shared))]
                    assert None in counted or sum(2 * (most or 0) for most in counted) > cap.cap
