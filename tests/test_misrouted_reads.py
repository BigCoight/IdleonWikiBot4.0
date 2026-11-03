"""Royal Armory upgrades the code reads only through another list, past that list's end."""

from __future__ import annotations

from collections.abc import Callable

from tree_sitter import Node

from idleonwikibot.core.bonuses.text_effect import MISROUTED, armory_reads
from idleonwikibot.core.extract.facts import WHOLE_FILE, pointed, remembering
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.effect_notes import mismatch_note
from idleonwikibot.facts.world_6.royal_armory.royal_armory_reads import ROYAL_ARMORY_READS
from idleonwikibot.facts.world_7.spelunking.spelunking_shop.spelunking_shop_reads import (
    SPELUNKING_SHOP_READS,
)
from idleonwikibot.models._core.tiered_upgrade import ArmoryUpgrade
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_6.royal_armory.armory_upgrade_repo import ArmoryUpgradeRepo

ROYAL = 'a.engine.getGameAttribute("RoyalG")'
CODE = (
    "m._customBlock_RoyalG=function(e,t){"
    'if("RatResp"==e)return m._customBlock_RoyalG("ArmoryUpgBonus",3,0);'
    f'if("Rate"==e)return {ROYAL}[2][5]*(1+m._customBlock_Spelunk("ShopUpgBonus",7,0)/100)'
    "};"
    'w._customBlock_Dig=function(){return m._customBlock_Spelunk("ShopUpgBonus",8,0)+'
    'm._customBlock_Spelunk("ShopUpgBonus",1,0)+m._customBlock_RoyalG("ArmoryUpgBonus",t,0)};'
)


def _whole(code: str) -> tuple[Node, bytes]:
    raw = code.encode()
    return pointed(parse(raw), raw, WHOLE_FILE, None), raw


def test_the_armory_reads_are_its_written_bonus_and_level_reads_with_their_places() -> None:
    with remembering():
        record = ROYAL_ARMORY_READS.read(*_whole(CODE))
    assert record == {"read": [3, 5], "places": ["_customBlock_Dig", "_customBlock_RoyalG"]}


def test_the_shop_reads_name_each_upgrade_s_places() -> None:
    with remembering():
        record = SPELUNKING_SHOP_READS.read(*_whole(CODE))
    assert record == {"reads": {"1": ["_customBlock_Dig"], "7": ["_customBlock_RoyalG"], "8": ["_customBlock_Dig"]}}


def _upgrade(read: bool | None, shop_read: int | None) -> ArmoryUpgrade:
    row = ArmoryUpgrade.from_row(["Up", "8", "1.025", "0", "500", "1", "0", "0", "0", "Boost {", "_"])
    row.read, row.shop_read = read, shop_read
    return row


def test_an_unread_upgrade_whose_index_the_armory_s_code_reads_past_the_shop_s_end_is_misrouted() -> None:
    upgrades = {
        3: _upgrade(True, 8),  # read by the Armory
        7: _upgrade(False, 8),  # inside the shop's list
        8: _upgrade(False, None),  # its shop read is outside the Armory's code
        9: _upgrade(False, 8),
        10: _upgrade(None, None),  # a build without the reads
    }
    found = armory_reads(upgrades)
    assert [(one.kind, one.key, one.values) for one in found] == [(MISROUTED, "9", (9, 8))]
    assert "Spelunking shop's upgrade 9" in mismatch_note(found[0]) and "only 8" in mismatch_note(found[0])


def test_every_misrouted_armory_upgrade_is_unread_and_past_the_shop_s_end(newest: Callable[[], Version]) -> None:
    rows = ArmoryUpgradeRepo(newest()).as_list
    upgrades = {at: one for at, one in enumerate(rows) if isinstance(one, ArmoryUpgrade)}
    for found in armory_reads(upgrades):
        one = upgrades[int(found.key)]
        assert one.read is False and one.shop_read is not None and int(found.key) >= one.shop_read
