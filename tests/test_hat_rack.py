"""The Hat Rack: its rules read from the code, the hats it takes, and its page's join."""

from __future__ import annotations

import json
from collections.abc import Callable

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.items.stand_item_repo import STATS
from idleonwikibot.repos.world_3.hat_rack.hat_rack_hat_repo import HatRackHatRepo
from idleonwikibot.repos.world_3.hat_rack.hat_rack_page_views import HatRackRulesView
from idleonwikibot.repos.world_3.hat_rack.hat_rack_rules_facts import HatRackRulesFacts
from idleonwikibot.subjects.hat_rack import HatRack, HatRackMultiplierWords


def test_the_rules_are_read_from_the_code(cut: Callable[[], Version]) -> None:
    rules = Source.for_version(cut()).repo(HatRackRulesFacts).require("hat_rack")
    assert (rules.unlock_map, rules.deposited, rules.companion, rules.per) == (50, 46, 31, 100)
    assert (rules.event_upgrade, rules.event_times, rules.opponent, rules.sushi) == (30, 10, 21, 36)
    assert (rules.item_type, rules.kind, rules.uncraftable) == ("Premium Helmet", "aHelmetMTX", 69420)
    assert set(rules.stats) == set(STATS)


def test_every_hat_is_taken_with_its_bonus_slots_both_ways(cut: Callable[[], Version]) -> None:
    hats = Source.for_version(cut()).repo(HatRackHatRepo)
    assert len(hats.as_list) == 93
    assert all(one.auto_deposit for one in hats.as_list)
    assert hats.get("EquipmentHats136") is None
    for one in hats.as_list:
        slots = [(slot.value, slot.words) for slot in one.bonuses]
        given = one.derived()
        both = [(given["bonus1_value"], given["bonus1_words"]), (given["bonus2_value"], given["bonus2_words"])]
        assert slots == [pair for pair in both if pair[0] is not None]


def test_the_rules_join_the_unlock_map_and_the_count_s_terms(cut: Callable[[], Version]) -> None:
    rules = Source.for_version(cut()).repo(HatRackRulesView).as_list
    assert [(one.companion_name, one.companion_bonus, one.companion_levelled) for one in rules] == [("Wild Boar", 15, 25)]
    assert [(one.event_upgrade_name, one.opponent_name, one.opponent_bonus, one.sushi_name, one.sushi_bonus)
            for one in rules] == [("King of the Rack", "Raspberryhead", 2, "Abalone Sashimi", 1)]


def test_the_multiplier_is_written_in_the_game_s_names(cut: Callable[[], Version]) -> None:
    source = Source.for_version(cut())
    (rules,) = source.repo(HatRackRulesView).as_list
    assert HatRackMultiplierWords.of(rules, source).multiplier_words == (
        "1 + (Hats deposited + Wild Boar + 10 * King of the Rack + Raspberryhead + Abalone Sashimi) / 100")


def test_the_page_publishes_the_hats_and_the_rules() -> None:
    assert list(HatRack.tables()) == ["hats"]
    assert list(HatRack.page_values()) == ["rules"]


def test_a_hat_is_published_by_the_wiki_s_name_for_it(cut: Callable[[], Version]) -> None:
    source = Source.for_version(build := cut())
    page = json.dumps(HatRack(source, build.version).payload())
    renamed = source.repo(HatRackHatRepo).require("EquipmentHats145")
    assert source.item_name("EquipmentHats145") != renamed.display_name
    assert f'"item": {json.dumps(source.item_name("EquipmentHats145"))}' in page
