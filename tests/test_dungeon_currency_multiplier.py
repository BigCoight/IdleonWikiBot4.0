"""A picked-up dungeon credit and flurbo: the rule each is multiplied by, written as formula text."""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.wiki.cost_formula import notation
from idleonwikibot.core.wiki.fact_missing import FactMissing
from idleonwikibot.core.wiki.rule_notation import written_rule
from idleonwikibot.core.wiki.rule_pricing import named_formula
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.world_1.dungeons.dungeon_credit_rules import DUNGEON_CREDIT_RULES
from idleonwikibot.repos._core.declared import RuleReader
from idleonwikibot.repos._core.rule_runs import environment
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_1.dungeons.dungeon_currency_multiplier_repo import (
    DungeonCurrencyMultiplierRepo,
)


def test_each_currency_is_picked_up_at_its_own_rule(cut: Callable[[], Version]) -> None:
    rows = Source.for_version(cut()).repo(DungeonCurrencyMultiplierRepo).as_list
    assert [(str(one.item), one.rule, one.arguments) for one in rows] == [
        ("DungCredits1", "DungeonCredit_Bonus", [1]), ("DungCredits2", "DungeonCredit_Bonus2", [1])]


def test_the_rules_are_written_over_the_players_terms_and_the_servers_values(cut: Callable[[], Version]) -> None:
    source = Source.for_version(cut())
    reader = source.repo(RuleReader)
    written: list[str] = []
    for one in source.repo(DungeonCurrencyMultiplierRepo).as_list:
        rule = reader.rule(DUNGEON_CREDIT_RULES, one.rule)
        assert rule is not None
        written.append(notation(named_formula(rule, one.arguments, environment(reader))))
    credit, flurbo = written
    assert credit == ("max(1, (1 + (25 * FractalIslandBonus + CardBonus65 + DungeonGenINFO109 * (TraitBonus24 + TraitBonus25"
                      " + TraitBonus26 + TraitBonus27)) / 100) * (1 + floor(DungeonGenINFO12 / 5)) * 3.2"
                      " * DungeonPassesUsedAtOnce * max(1, NONdummies42) * (1 + VotingBonusz14 / 100))")
    assert flurbo == ("max(1, (1 + (25 * FractalIslandBonus + CardBonus67) / 100 + floor(DungeonGenINFO12 / 10)) * 1.25"
                      " * DungeonPassesUsedAtOnce * max(1, NONdummies42) * (1 + VotingBonusz14 / 100)"
                      " * (1 + GambitBonuses2 * PartySize / 100))")


def test_a_term_with_no_words_refuses_the_written_rule(cut: Callable[[], Version]) -> None:
    source = Source.for_version(cut())
    for one in source.repo(DungeonCurrencyMultiplierRepo).as_list:
        with pytest.raises(FactMissing, match="NONdummies42"):
            written_rule(one, source)
