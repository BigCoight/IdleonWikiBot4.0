"""Sneak Mastery's loot and rescaling, read from the game's code.

The readers are checked on snippets written the way the minified bundle writes
them; the repositories on build 1.22.
"""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.sneaking_mastery_loot import read_mastery_loot
from idleonwikibot.core.extract.sneaking_mastery_scaling import read_mastery_scaling
from idleonwikibot.models.world6.sneaking_mastery_scaling import SneakingMasteryScaling
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.world6.sneaking_floor_repo import SneakingFloorRepo
from idleonwikibot.repos.world6.sneaking_mastery_loot_repo import SneakingMasteryLootRepo
from idleonwikibot.repos.world6.sneaking_mastery_scaling_repo import (
    SneakingMasteryScalingRepo,
)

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
    record = read_mastery_loot(parse(source).root_node, source)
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
        read_mastery_loot(parse(source).root_node, source)


def test_a_splice_under_no_rank_test_is_not_loot() -> None:
    source = block(f"{splice(13, 'NjGem0')},{splice(13, '0.08')}")
    with pytest.raises(FactNotFound):
        read_mastery_loot(parse(source).root_node, source)


def loop(entry: int, factor: str, base: int) -> str:
    return (
        f"for(e=0,t=x.h.NinjaInfo[{entry}].length;e<t;){{var i=e++;x.h.NinjaInfo[{entry}][i]={factor}"
        f"*c.asNumber(x.h.NinjaInfo[{entry}][i])*Math.pow(c.asNumber(x.h.NinjaInfo[{entry}][{base}]),{RANK})}}"
    )


def test_the_rescaling_is_read_per_list_with_the_first_floor_literals() -> None:
    source = block(f"{loop(3, '.01', 10)}x.h.NinjaInfo[3][0]=1;{loop(11, '.1', 11)}")
    record = read_mastery_scaling(parse(source).root_node, source)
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


def test_build_122_mastery_loot_and_scaling(extracted: Callable[[str], Version]) -> None:
    version = extracted("1.22")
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
    rules = {one.figure: one for one in SneakingMasteryScalingRepo.load(version).as_list}
    assert set(rules) == {"door_hp", "detection", "coins", "exp"}
    floors = SneakingFloorRepo.load(version).as_list
    doors = rules["door_hp"].rescaled([one.door_hp for one in floors], 1)
    # Floor 2 at rank I: 0.01 * 150 * floor 11's 4e10.
    assert doors[1] == pytest.approx(6e10)
    # Floor 12 is raised to floor 11's rescaled door, not its shipped one.
    assert doors[11] == pytest.approx(0.01 * 45e12 * doors[10])
