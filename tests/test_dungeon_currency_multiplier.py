"""A picked-up dungeon credit and flurbo: the rule each is multiplied by, written as formula text."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.wiki.rule_notation import written_rule
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_1.dungeons.dungeon_currency_multiplier_repo import (
    DungeonCurrencyMultiplierRepo,
)
from idleonwikibot.subjects.general.random_events.random_events import RandomEvents


def test_each_currency_is_picked_up_at_its_own_rule(cut: Callable[[], Version]) -> None:
    rows = Source.for_version(cut()).repo(DungeonCurrencyMultiplierRepo).as_list
    assert [(str(one.item), one.rule, one.arguments) for one in rows] == [
        ("DungCredits1", "DungeonCredit_Bonus", [1]), ("DungCredits2", "DungeonCredit_Bonus2", [1])]


def test_the_rules_are_written_over_the_players_terms_and_the_servers_values(cut: Callable[[], Version]) -> None:
    source = Source.for_version(cut())
    credit, flurbo = (written_rule(one, source) for one in source.repo(DungeonCurrencyMultiplierRepo).as_list)
    assert credit == ("max(1, (1 + (25 * FractalIslandBonus + CardBonus65 + DungeonGenINFO109 * (TraitBonus24 + TraitBonus25"
                      " + TraitBonus26 + TraitBonus27)) / 100) * (1 + floor(DungeonGenINFO12 / 5)) * 3.2"
                      " * DungeonPassesUsedAtOnce * max(1, NONdummies42) * (1 + VotingBonusz14 / 100))")
    assert flurbo == ("max(1, (1 + (25 * FractalIslandBonus + CardBonus67) / 100 + floor(DungeonGenINFO12 / 10)) * 1.25"
                      " * DungeonPassesUsedAtOnce * max(1, NONdummies42) * (1 + VotingBonusz14 / 100)"
                      " * (1 + GambitBonuses2 * PartySize / 100))")


def test_the_page_publishes_the_multipliers() -> None:
    assert list(RandomEvents.page_values()) == ["multipliers"]
