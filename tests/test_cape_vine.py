"""The Cape Vine: its rules read from the code and the capes it takes."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.world_4.cape_vine.cape_vine_cape import CapeVineBonus
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_4.cape_vine.cape_vine_cape_repo import (
    STATS,
    CapeVineCapeRepo,
)
from idleonwikibot.repos.world_4.cape_vine.cape_vine_rules_facts import CapeVineRulesFacts


def test_the_rules_are_read_from_the_code(cut: Callable[[], Version]) -> None:
    rules = Source.for_version(cut()).repo(CapeVineRulesFacts).require("cape_vine")
    assert (rules.unlock_map, rules.deposited, rules.companion, rules.per, rules.plain) == (100, 54, 105, 100, 0.25)
    assert (rules.golden_start, rules.bought_slot, rules.bundle_vines, rules.bundle) == (1, 669, 3, "ban_o")
    assert (rules.level_base, rules.level_step) == (1000, 500)
    assert (rules.kind, rules.uncraftable, rules.auto_skipped) == ("aCape", 69420, "EquipmentCape1")
    assert set(rules.stats) == set(STATS)


def test_every_cape_is_taken_and_one_is_deposited_by_hand(cut: Callable[[], Version]) -> None:
    capes = Source.for_version(cut()).repo(CapeVineCapeRepo)
    assert len(capes.as_list) == 24
    assert [one.item for one in capes.as_list if not one.auto_deposit] == ["EquipmentCape1"]
    balloon = capes.require("EquipmentCape23")
    assert (balloon.display_name, balloon.weapon_power) == ("Lovely Balloon", 20)
    assert balloon.bonuses == [CapeVineBonus(value=250, words="% Drop Rate")]
    assert len(capes.require("EquipmentCape11").bonuses) == 2
