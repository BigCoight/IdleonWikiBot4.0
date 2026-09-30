"""Running a rule the game writes as statements, over every draw it can make."""

from __future__ import annotations

from typing import Any

import pytest

from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.core.logic.run_statements import (
    MOST_STEPS,
    every_draw,
    run_statements,
)

#: The post office's reward pick as 1.22 writes it, the box and the list shortened.
PICK = (
    'for(e=0;5>e;){var s=e++;if(i=a.engine.getGameAttribute("DNSM"),'
    'n=c.randomInt(1,Math.round(Math.min(c.asNumber(a.engine.getGameAttribute("CustomLists").h.Rewards[0][2])'
    '+c.asNumber(a.engine.getGameAttribute("Shipped"))/2,a.engine.getGameAttribute("CustomLists").h.Rewards.length-1))),'
    'i.h.PostOfficeDN=n,s>=Math.round(c.asNumber(a.engine.getGameAttribute("CustomLists").h.Rewards[0|n][2])))break}'
)
PICKED = 'c.asNumber(a.engine.getGameAttribute("DNSM").h.PostOfficeDN)'


def _chances(rewards: list[list[Any]], shipped: int) -> dict[int, float]:
    def run(draw: object) -> int:
        bindings = {"CustomLists": {"h": {"Rewards": rewards}}, "Shipped": shipped,
                    "DNSM": {"h": {}}, "random.randomInt(...)": draw}
        return int(run_statements([PICK], PICKED, bindings=bindings))

    found: dict[int, float] = {}
    for chance, picked in every_draw(run):
        found[picked] = found.get(picked, 0.0) + chance
    return found


def test_a_loop_runs_until_its_break() -> None:
    bindings = {"Limit": 3}
    got = run_statements(
        ['for(t=0,e=0;10>e;){var s=e++;t=t+1;if(s>=a.engine.getGameAttribute("Limit"))break}'],
        "t", bindings=bindings,
    )
    assert got == 4


def test_every_draw_counts_the_loop_exactly() -> None:
    # Three rewards on offer; the third is re-picked on the first attempt only.
    rewards: list[list[Any]] = [[0, 0, 3], ["A", 1, 0], ["B", 1, 0], ["C", 1, 1]]
    chances = _chances(rewards, shipped=0)
    assert sum(chances.values()) == pytest.approx(1)
    # A first pick of C is thrown back and the second attempt accepts
    # anything: C is 1/3 * 1/3, and A and B each 1/3 + 1/3 * 1/3.
    assert chances[3] == pytest.approx(1 / 9)
    assert chances[1] == pytest.approx(chances[2]) == pytest.approx(4 / 9)


def test_a_draw_nothing_bound_is_refused() -> None:
    with pytest.raises(RuleRefused):
        run_statements([PICK], PICKED, bindings={
            "CustomLists": {"h": {"Rewards": [[0, 0, 1], ["A", 1, 0]]}}, "Shipped": 0, "DNSM": {"h": {}}})


def test_a_loop_that_never_ends_is_refused() -> None:
    with pytest.raises(RuleRefused, match=str(MOST_STEPS)):
        run_statements(["for(;;){}"], "0")
