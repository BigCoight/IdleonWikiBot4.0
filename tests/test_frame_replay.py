"""Animations whose frames the game's code picks: the rules read from the code, and the GIF's replay of them."""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.store.frame_replay import bob_offsets, shown
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.misc.frame_rules import FRAME_RULES
from idleonwikibot.models.misc.frame_rules import FrameBob, FrameCheck, FrameRule
from idleonwikibot.repos.published import published
from idleonwikibot.repos.version import Version

BANDIT_BOB = [270, 100, 100, 110, 100, 100, 10000, 130, 100]


def _rule(*checks: FrameCheck) -> FrameRule:
    return FrameRule(animation="one", checks=list(checks))


def test_a_frame_replaced_on_every_draw_is_not_shown() -> None:
    rule = _rule(FrameCheck(at=[6], to=[7, 0], keeps=False, every=0))
    assert [one.frame for one in shown(rule, BANDIT_BOB)] == [0, 1, 2, 3, 4, 5, 7, 8]


def test_a_frame_replaced_on_a_clock_shows_until_the_clock() -> None:
    rule = _rule(FrameCheck(at=[6], to=[7, 0], keeps=False, every=2000))
    assert shown(rule, BANDIT_BOB)[6].ms == 2000


def test_a_frame_held_as_a_state_keeps_its_time_and_a_frame_past_a_jump_is_unreached() -> None:
    durations = [1000, 35, 80, 80, 80, 80, 1000, 1000]
    rule = _rule(FrameCheck(at=[0, 6], to=[0], keeps=False, every=100),
                 FrameCheck(at=[0], to=[1], keeps=True, every=None))
    held = shown(rule, durations)
    assert [one.frame for one in held] == [0, 1, 2, 3, 4, 5, 6]
    assert (held[0].ms, held[6].ms) == (1000, 100)


def test_a_clock_slower_than_the_frame_may_miss_it() -> None:
    rule = _rule(FrameCheck(at=[1], to=[3, 0], keeps=False, every=2000))
    assert [one.frame for one in shown(rule, [100, 70, 100, 100])] == [0, 1, 2, 3]


def test_the_bob_plays_one_sine_cycle_on_its_clock() -> None:
    offsets = bob_offsets(FrameBob(animation="one", amplitude=3, step=11, every_ms=100))
    assert sum(ms for _, ms in offsets) == 3300
    assert {y for y, _ in offsets} == {-3, -2, -1, 0, 1, 2, 3}


@pytest.fixture(scope="module")
def build(extracted: Callable[[str], Version]) -> Source:
    return Source.for_version(extracted("1.23"))


def test_build_123_reads_each_rule_from_the_code(build: Source) -> None:
    rules = build.repo(published(FRAME_RULES)).row()
    assert rules is not None
    by_name = {one.animation: one.checks for one in rules.rules}
    assert by_name["Bandit_Bob"][0].model_dump() == {"at": [6], "to": [7, 0], "keeps": False, "every": 0}
    assert by_name["Mr_Pigibank"][0].every == 2000 and by_name["Chest"][0].every == 400
    assert [(one.at, one.to) for one in by_name["CoralBoi"][1:]] == [([12], [0]), ([25], [13])]
    assert (rules.bobs[0].amplitude, rules.bobs[0].step, rules.bobs[0].every_ms) == (3, 11, 100)
    assert (rules.squashes[0].out, rules.squashes[0].every_ms) == ([2.7, 1.8], 4800)


def test_build_122_has_no_second_coral_loop(extracted: Callable[[str], Version]) -> None:
    rules = Source.for_version(extracted("1.22")).repo(published(FRAME_RULES)).row()
    assert rules is not None
    assert "CoralBoi" not in {one.animation for one in rules.rules}
    assert "Bandit_Bob" in {one.animation for one in rules.rules}


def test_build_123_reads_the_shopkeepers_and_killroy(build: Source) -> None:
    rules = build.repo(published(FRAME_RULES)).row()
    assert rules is not None
    by_name = {one.animation: one.checks for one in rules.rules}
    assert (by_name["GrassShopKeep"][0].at, by_name["GrassShopKeep"][0].to) == ([3], [10, 4, 0, 2])
    assert [(one.to, one.every) for one in by_name["DesShop"][1:]] == [([23], 1010), ([23], 870)]
    assert by_name["W6shop"][0].every == 100 and by_name["Skull"][0].every == 1000
    assert by_name["Skull"][-1].to == [1, 21]
