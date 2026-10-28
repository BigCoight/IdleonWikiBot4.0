"""Sneaking's facts read from the game's code: Sneak Mastery's loot and rescaling,
and the Jade Emporium's prices.

The readers are checked on snippets written the way the minified bundle writes
them; the repositories on build 1.22.
"""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound, block_body
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.facts.world_6.sneaking.jade_emporium.jade_emporium_prices import (
    JADE_EMPORIUM_PRICES,
)
from idleonwikibot.facts.world_6.sneaking.sneaking_mastery_loot import (
    SNEAKING_MASTERY_LOOT,
)
from idleonwikibot.facts.world_6.sneaking.sneaking_mastery_scaling import (
    SNEAKING_MASTERY_SCALING,
)
from idleonwikibot.facts.world_6.sneaking.sneaking_upgrade_gates import (
    SNEAKING_UPGRADE_GATES,
)
from idleonwikibot.facts.world_6.sneaking.sneaking_upgrade_open import (
    SNEAKING_UPGRADE_OPEN,
)
from idleonwikibot.models.world_6.sneaking.sneaking_mastery_scaling import (
    SneakingMasteryScaling,
)
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_6.sneaking.jade_emporium.jade_emporium_order_repo import (
    JadeEmporiumOrderRepo,
)
from idleonwikibot.repos.world_6.sneaking.sneaking_floor_repo import SneakingFloorRepo
from idleonwikibot.repos.world_6.sneaking.sneaking_mastery_loot_repo import (
    SneakingMasteryLootRepo,
)
from idleonwikibot.repos.world_6.sneaking.sneaking_mastery_scaling_facts import (
    SneakingMasteryScalingFacts,
)
from idleonwikibot.repos.world_6.sneaking.sneaking_upgrade_repo import SneakingUpgradeRepo

RANK = 'c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[231])'


def splice(entry: int, value: str) -> str:
    """One value spliced into a loot list, as the bundle writes it."""
    return f'e=x.h.NinjaInfo[{entry}],t=x.h.NinjaInfo[{entry}].length-2,e.splice(t,0,"{value}")'


def block(body: str) -> bytes:
    return f"w._customBlock_changemonsterDEF=function(){{{body}}};".encode()


def test_loot_is_read_with_its_rank_list_chance_and_class() -> None:
    source = block(
        f"1<={RANK}&&(14>x.h.NinjaInfo[13].length&&({splice(13, 'NjGem0')},{splice(13, '0.08')}),"
        f'0<m._customBlock_Thingies("hasClassTypeN",29,0)&&({splice(16, "NjGem6")},{splice(16, "0.08")})),'
        f"2<={RANK}&&({splice(14, 'NjTr20')},{splice(14, '0.15')})"
    )
    record = SNEAKING_MASTERY_LOOT.read(parse(source).root_node, source)
    assert record == {
        "rank_slot": 231,
        "loot": [
            {"rank": 1, "list": 13, "item": "NjGem0", "class_type": None, "chance": 0.08},
            {"rank": 1, "list": 16, "item": "NjGem6", "class_type": 29, "chance": 0.08},
            {"rank": 2, "list": 14, "item": "NjTr20", "class_type": None, "chance": 0.15},
        ],
    }


def test_an_item_with_no_chance_is_refused() -> None:
    source = block(
        f"1<={RANK}&&({splice(13, 'NjGem0')},{splice(13, 'NjGem1')},{splice(13, '0.08')})"
    )
    with pytest.raises(FactNotFound):
        SNEAKING_MASTERY_LOOT.read(parse(source).root_node, source)


def test_a_splice_under_no_rank_test_is_not_loot() -> None:
    source = block(f"{splice(13, 'NjGem0')},{splice(13, '0.08')}")
    with pytest.raises(FactNotFound):
        SNEAKING_MASTERY_LOOT.read(parse(source).root_node, source)


def loop(entry: int, factor: str, base: int) -> str:
    return (
        f"for(e=0,t=x.h.NinjaInfo[{entry}].length;e<t;){{var i=e++;x.h.NinjaInfo[{entry}][i]={factor}"
        f"*c.asNumber(x.h.NinjaInfo[{entry}][i])*Math.pow(c.asNumber(x.h.NinjaInfo[{entry}][{base}]),{RANK})}}"
    )


def test_the_rescaling_is_read_per_list_with_the_first_floor_literals() -> None:
    source = block(f"{loop(3, '.01', 10)}x.h.NinjaInfo[3][0]=1;{loop(11, '.1', 11)}")
    record = SNEAKING_MASTERY_SCALING.read(parse(source).root_node, source)
    assert record == {
        "rank_slot": 231,
        "lists": [
            {"list": 3, "factor": 0.01, "base": 10},
            {"list": 11, "factor": 0.1, "base": 11},
        ],
        "first_floor": [{"list": 3, "entry": 0, "value": 1}],
    }


def test_the_rule_rescales_in_place_so_later_floors_see_the_rescaled_base() -> None:
    rule = SneakingMasteryScaling(entry=3, factor=1, base=1)
    # Floor 0 reads the base as 2; floor 1 becomes 2 * 2 = 4; floor 2 reads 4.
    assert rule.rescaled([1.0, 2.0, 3.0], 1) == [2.0, 4.0, 12.0]


def test_mastery_loot_and_scaling(cut: Callable[..., Version]) -> None:
    version = cut()
    loot = SneakingMasteryLootRepo.load(version)
    assert len(loot.as_list) == 13
    emerald = loot.get("NjGem6")
    assert emerald is not None
    assert (emerald.rank, emerald.floor + 1, emerald.chance, str(emerald.class_name)) == (
        1,
        5,
        0.08,
        "WIND WALKER",
    )
    rules = {one.figure: one for one in SneakingMasteryScalingFacts.load(version).as_list}
    assert set(rules) == {"door_hp", "detection", "coins", "exp"}
    floors = SneakingFloorRepo.load(version).as_list
    doors = rules["door_hp"].rescaled([one.door_hp for one in floors], 1)
    # Floor 2 at rank I: 0.01 * 150 * floor 11's 4e10.
    assert doors[1] == pytest.approx(6e10)
    # Floor 12 is raised to floor 11's rescaled door, not its shipped one.
    assert doors[11] == pytest.approx(0.01 * 45e12 * doors[10])


NINJA = (
    "w._customBlock_Ninja=function(e,t,i){"
    'if("EmporiumCost"==e)return(300+500*t+Math.pow(t,3))*Math.pow(2.52,t)'
    "*Math.pow(3.07,Math.max(0,t-28))*Math.pow(160,Math.max(0,t-38));"
    'if("AvailableEmporiumPurchases"==e)return 3;return 0};'
)


def test_the_emporium_price_is_run_for_every_place() -> None:
    source = NINJA.encode()
    tree = parse(source)
    body = block_body(tree, source, "Ninja")
    assert body is not None
    record = table(JADE_EMPORIUM_PRICES.read(body, source))
    assert record["prices"] == pytest.approx([300, 801 * 2.52, 1308 * 2.52**2])


def test_a_price_reading_the_save_is_refused() -> None:
    source = NINJA.replace("300+500*t", 'G("Ninja")[102][1]+500*t').encode()
    tree = parse(source)
    body = block_body(tree, source, "Ninja")
    assert body is not None
    with pytest.raises(FactNotFound):
        JADE_EMPORIUM_PRICES.read(body, source)


def test_prices_each_emporium_place(
    cut: Callable[..., Version],
) -> None:
    slots = JadeEmporiumOrderRepo.load(cut()).as_list
    assert [slot.price for slot in slots[:3]] == pytest.approx([300, 2018.52, 8306.3232])
    # 47 places are priced; the three placeholders past them are not.
    assert [slot.position for slot in slots if slot.price is None] == [47, 48, 49]


SLOT = 'c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[232])'
UPG = 'a.engine.getGameAttribute("CustomLists").h.NinjaUpg'


def test_a_rank_rewrites_the_prerequisites_it_opens() -> None:
    source = (
        f"w.f=function(){{1<={SLOT}&&({UPG}[6][9]=10,{UPG}[3][9]=5),3<={SLOT}&&({UPG}[1][9]=4),"
        f"5<={SLOT}&&({UPG}[0][9]=1)}};"
    ).encode()
    record = SNEAKING_UPGRADE_GATES.read(parse(source).root_node, source)
    assert record == {
        "rank_slot": 232,
        "gates": [
            {"rank": 1, "row": 6, "needs": 10},
            {"rank": 1, "row": 3, "needs": 5},
            {"rank": 3, "row": 1, "needs": 4},
            {"rank": 5, "row": 0, "needs": 1},
        ],
    }


def test_a_prerequisite_rewrite_under_no_rank_test_is_no_gate() -> None:
    source = f"w.f=function(){{{UPG}[6][9]=10}};".encode()
    with pytest.raises(FactNotFound):
        SNEAKING_UPGRADE_GATES.read(parse(source).root_node, source)


def test_the_open_row_is_read_from_the_screens_test() -> None:
    test = f'13==r||1<=c.asNumber(a.engine.getGameAttribute("Ninja")[103][0|c.asNumber({UPG}[r][9])])'
    source = f"w.f=function(){{return {test}}};w.g=function(){{return {test}}};".encode()
    assert SNEAKING_UPGRADE_OPEN.read(parse(source).root_node, source) == {
        "open_row": 13,
        "prerequisite_level": 1,
    }


def test_screen_tests_that_disagree_on_the_open_row_are_refused() -> None:
    first = f'13==r||1<=c.asNumber(a.engine.getGameAttribute("Ninja")[103][0|c.asNumber({UPG}[r][9])])'
    second = first.replace("13==r", "12==r")
    source = f"w.f=function(){{return {first}}};w.g=function(){{return {second}}};".encode()
    with pytest.raises(FactNotFound):
        SNEAKING_UPGRADE_OPEN.read(parse(source).root_node, source)


def test_upgrades_carry_their_prerequisite_and_gate(
    cut: Callable[..., Version],
) -> None:
    upgrades = SneakingUpgradeRepo.load(cut())
    by_name = {str(key): one for key, one in upgrades.items()}
    # The game's unfinished row 9 is left out, and the rows after it keep their place.
    assert (by_name["Glove Ingenuity"].position, by_name["Strange Symbols"].position) == (10, 17)
    assert by_name["Way of Stealth"].needs is None
    assert str(by_name["Nunchaku Grip"].needs) == "Way of Stealth"
    gated = {name: (str(one.needs), one.mastery_rank) for name, one in by_name.items() if one.mastery_rank}
    assert gated == {
        "Gemstone Pilfer": ("Glove Ingenuity", 1),
        "Mastery Loot": ("Mahjong Boosters", 1),
        "Way of Bargain": ("Way of Haste", 3),
        "Centurion Lineage": ("Way of Bargain", 5),
    }
    assert by_name["Jadevalanche"].coral_level_required == 12
    assert by_name["Jadevalanche"].needs is None
