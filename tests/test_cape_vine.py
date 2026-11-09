"""The Cape Vine: its rules read from the code and the capes it takes."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.items.stand_item_repo import STATS
from idleonwikibot.repos.world_4.cape_vine.cape_vine_cape_repo import CapeVineCapeRepo
from idleonwikibot.repos.world_4.cape_vine.cape_vine_rules_facts import CapeVineRulesFacts


def test_the_rules_are_read_from_the_code(cut: Callable[[], Version]) -> None:
    rules = Source.for_version(cut()).repo(CapeVineRulesFacts).require("cape_vine")
    assert (rules.unlock_map, rules.deposited, rules.companion, rules.per, rules.plain) == (100, 54, 105, 100, 0.25)
    assert (rules.golden_start, rules.bought_slot, rules.bundle_vines, rules.bundle) == (1, 669, 3, "ban_o")
    assert (rules.level_base, rules.level_step) == (1000, 500)
    assert (rules.kind, rules.uncraftable, rules.auto_skipped) == ("aCape", 69420, "EquipmentCape1")
    assert set(rules.stats) == set(STATS)
    assert (rules.total, rules.stat_start, rules.stats_add_up) == ("DNSM.h.CapeVineBonTOT", "DNSM.h.PremHatBonTOT", False)


def test_every_cape_is_taken_and_one_is_deposited_by_hand(cut: Callable[[], Version]) -> None:
    capes = Source.for_version(cut()).repo(CapeVineCapeRepo)
    assert len(capes.as_list) == 24
    assert [one.item for one in capes.as_list if not one.auto_deposit] == ["EquipmentCape1"]
    balloon = capes.require("EquipmentCape23")
    given = balloon.derived()
    assert (balloon.display_name, given["weapon_power"]) == ("Lovely Balloon", 20)
    assert (given["bonus1_value"], given["bonus1_words"], given["bonus2_value"]) == (250, "% Drop Rate", None)
    assert capes.require("EquipmentCape11").derived()["bonus2_words"] is not None
    assert [(one.words, one.value) for one in balloon.bonuses] == [("% Drop Rate", 250)]


def test_every_used_bonus_slot_is_in_the_list_the_bonus_index_reads(cut: Callable[[], Version]) -> None:
    for one in Source.for_version(cut()).repo(CapeVineCapeRepo).as_list:
        given = one.derived()
        slots = [(given[f"bonus{at}_words"], given[f"bonus{at}_value"]) for at in (1, 2) if given[f"bonus{at}_words"] is not None]
        assert [(bonus.words, bonus.value) for bonus in one.bonuses] == slots
