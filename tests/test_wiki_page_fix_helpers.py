"""What the page fixes read from the repositories: invariants on the newest build."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.general.random_events.random_event_reward_repo import (
    RandomEventRewardRepo,
)
from idleonwikibot.repos.world_7.legend_talents.legend_talent_repo import LegendTalentRepo
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_unlock_repo import (
    MenagerieUnlockRepo,
)


def test_the_multiplier_reaches_no_primary_stat(newest: Callable[[], Version]) -> None:
    stats = Source.for_version(newest()).repo(MenagerieUnlockRepo).multiplied_obol_stats()
    assert {"Weapon Power", "Defence"} <= set(stats)
    assert not {"Strength", "Agility", "Wisdom", "Luck"} & set(stats)


def test_an_obols_text_bonuses_are_named_by_their_words(newest: Callable[[], Version]) -> None:
    bonuses = Source.for_version(newest()).repo(MenagerieUnlockRepo).unmultiplied_obol_bonuses()
    assert "% Drop Rate" in bonuses
    assert all(one and one == one.strip() and not one[0].isdigit() for one in bonuses)


def test_a_boss_drops_credits_and_flurbos_by_chance(newest: Callable[[], Version]) -> None:
    source = Source.for_version(newest())
    held = [one for one in source.repo(RandomEventRewardRepo).as_list if one.credit_chance is not None]
    assert held
    assert all(0 < float(one.credit_chance or 0) <= 1 and float(one.credit_quantity or 0) >= 1 for one in held)


def test_a_talent_gains_levels_only_from_what_raises_it(newest: Callable[[], Version]) -> None:
    source = Source.for_version(newest())
    talents = source.repo(LegendTalentRepo)
    gains = [talents.raised_levels(str(one.name)) for one in talents.as_list]
    assert min(gains) == 0
    assert max(gains) > 0
    assert talents.raised_levels("no such talent") == 0
