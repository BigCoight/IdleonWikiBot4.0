"""The companions the arcade bonus rule reads, and the gold ball shop with them, cut from a build before the
Omega level's companion and one with it."""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.bonuses.text_effect import lost_on_upgrade
from idleonwikibot.facts.world_2.arcade.arcade_bonus_rule import (
    COMPANION,
    OMEGA_COMPANION,
)
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_2.arcade.arcade_companions import ArcadeCompanionRepo
from idleonwikibot.repos.world_2.arcade.arcade_shop import ArcadeShop

BEFORE, WITH = 0, 1
Cut = Callable[[int], Version]


def _arcade_problems(build: Version) -> list[str]:
    """The problems of the repositories these tests read, not of the cut's other Arcade repositories."""
    ours = ("ArcadeCompanion", "ArcadeShop")
    return [message for name, held in build.problems_by_repository().items() if name.startswith(ours) for message in held]


def test_a_build_whose_rule_reads_no_omega_companion_has_no_row_for_it(cut: Cut) -> None:
    build = cut(BEFORE)
    companions = ArcadeCompanionRepo.load(build)
    assert [key for key, _row in companions.items()] == [COMPANION]
    for row in ArcadeShop.load(build).as_list:
        assert row.top_bonus is not None
        assert all(step.with_omega_companion is None and step.with_both is None for step in row.steps or [])
    assert _arcade_problems(build) == []


def test_the_omega_companion_raises_the_omega_multiplier_by_its_value(cut: Cut) -> None:
    build = cut(WITH)
    companions = ArcadeCompanionRepo.load(build)
    doubler, omega = companions.require(COMPANION), companions.require(OMEGA_COMPANION)
    assert (doubler.name, doubler.bonus, doubler.upgraded) == ("Spirit Reindeer", 1, 1.5)
    assert (omega.name, omega.bonus, omega.upgraded) == ("Guppy", 1, 2)
    # The doubler's test is `== 1`: upgraded (1.5) it applies nothing, though its text says 2.50x.
    assert (doubler.applied, doubler.applied_upgraded) == (2, 1)
    assert omega.applied == pytest.approx(7 / 6) and omega.applied_upgraded == pytest.approx(8 / 6)
    assert [one.key for one in lost_on_upgrade(doubler)] == ["Spirit Reindeer"] and lost_on_upgrade(omega) == []
    for row in ArcadeShop.load(build).as_list:
        omega_step = (row.steps or [])[-1]
        assert omega_step.value and omega_step.with_omega_companion == pytest.approx(omega_step.value * 7 / 6)
        assert omega_step.with_both == pytest.approx(omega_step.value * 7 / 6 * 2)
        assert row.top_bonus == pytest.approx(omega_step.value * 2)
        assert all(step.with_omega_companion == step.value for step in (row.steps or [])[:-1])
    assert _arcade_problems(build) == []
