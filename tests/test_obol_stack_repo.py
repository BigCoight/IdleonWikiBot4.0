"""What an obol stack gives, and the odds of one stack giving each obol."""

from __future__ import annotations

from itertools import product
from types import SimpleNamespace

import pytest

from idleonwikibot.repos.world_2.obols.obol_stack_repo import ObolStackRepo, _three_draws


def _enumerated(low: int, high: int, floor: int) -> float:
    """The same chance by brute force over whole-number draws 0 to 99.

    Each draw is one of 100 equal cells; the raised third draw is one of the
    cells from ``floor`` up. Independent of the closed form it checks.
    """
    hits = total = 0.0
    for first, second in product(range(100), repeat=2):
        raised = first < floor and second < floor
        thirds = range(floor, 100) if raised else range(100)
        for third in thirds:
            weight = 1 / len(thirds)
            total += weight
            if any(low <= draw < high for draw in (first, second, third)):
                hits += weight
    return hits / total


@pytest.mark.parametrize(("low", "high", "floor"), [(0, 7, 67), (60, 70, 67), (80, 100, 65)])
def test_three_draws_with_a_raised_third_match_brute_force(low: int, high: int, floor: int) -> None:
    # A band below the floor gains nothing from the raised draw, one above it
    # gains on the third draw, and one across it gains on part of it. Ignoring
    # the raise would understate every rare obol.
    assert _three_draws(low, high, floor) == pytest.approx(_enumerated(low, high, floor))


class _Version:
    version = "test"

    def __init__(self) -> None:
        self.problems: list[str] = []

    def problem(self, message: str) -> None:
        self.problems.append(message)


def test_a_threshold_list_that_stops_short_of_100_has_no_rows() -> None:
    lists = {
        "obol_stack1": SimpleNamespace(elements=["ObolSilver0", "50", "ObolSilver1", "90"]),
        "obol_stack2": SimpleNamespace(elements=["ObolGold0", "100"]),
        "boss_obols": SimpleNamespace(elements=["ObolAmarokA", "ObolAmarokA", "ObolEfauntA"]),
    }
    version = _Version()
    repo = ObolStackRepo(version)  # type: ignore[arg-type]
    repo.rando = SimpleNamespace(get=lists.get)  # type: ignore[assignment]
    repo.build()
    assert repo.get("GemP9:ObolSilver0") is None
    assert any("obol_stack1" in one for one in version.problems)
    gold = repo.get("GemP10:ObolGold0")
    assert gold is not None and gold.chance == pytest.approx(1.0)
    amarok = repo.get("GemP19:ObolAmarokA")
    assert amarok is not None and amarok.chance == pytest.approx(2 / 3)
