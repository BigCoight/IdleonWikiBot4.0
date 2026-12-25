"""A Royal Statue's enchant chance by level, as the page's calculator writes it, against the game's rule."""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.wiki.cost_formula import at, one_over
from idleonwikibot.core.wiki.royal_words import enchant_tries
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.world_6.royal_guardian_rules import ROYAL_GUARDIAN_RULES
from idleonwikibot.repos._core.rule_runs import environment
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_6.royal_statues.royal_listing_repo import RoyalStatueShop

LEVELS = (1, 2, 5, 17, 60, 400)


def test_an_enchants_tries_follow_the_statues_level(cut: Callable[[], Version]) -> None:
    source = Source.for_version(cut())
    held = source.repo(RoyalStatueShop)
    rule = held.rule(ROYAL_GUARDIAN_RULES, "StatueUpgOdds")
    assert rule is not None
    built = environment(held)
    assert held.as_list
    for one in held.as_list:
        tries = enchant_tries(one.odds, source)
        assert tries is not None
        for level in LEVELS:
            assert at(tries, level) == pytest.approx(1 / rule.at(built, one.index, L=level))
        # Level 0 is the restore, whose chance no enchant level changes.
        assert rule.at(built, one.index, L=0) == pytest.approx(one.restore_chance)


def test_a_chance_is_written_as_its_tries_without_dividing_twice() -> None:
    assert one_over("1 / (10 * L)") == "10 * L"
    assert at(one_over("0.5 * L"), 4) == 0.5
