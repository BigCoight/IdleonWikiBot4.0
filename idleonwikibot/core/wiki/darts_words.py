"""How a page words Throwy Darts' board and play: a ring's name, what bullseyes in a row pay, and how the
wind changes."""

from __future__ import annotations

from collections.abc import Callable, Sequence

from idleonwikibot.core.wiki.numbers import figure
from idleonwikibot.core.wiki.words import listed, ordinal
from idleonwikibot.models._core.units import Percent
from idleonwikibot.models.account.minigames.darts_ring import RingPlace
from idleonwikibot.models.account.minigames.darts_streak import DartsStreak
from idleonwikibot.overrides.constants import bot_parameter


def ring_name(number: int, place: RingPlace) -> str:
    """``Ring 1 (outermost)``, ``Ring 2``, ``Ring 4 (bullseye)``."""
    return f"Ring {number}" if place is RingPlace.BETWEEN else f"Ring {number} ({place})"


def straight_or_angle(off: float | None) -> str:
    """How the page draws a wind's direction: ``straight`` at no angle, else ``angle``."""
    return "straight" if off is None else "angle"


def streak_lines(streaks: Sequence[DartsStreak], item_name: Callable[[str], str]) -> str:
    """What a run of bullseyes pays, a line a reward: every streak count a reward divides is paid, so one
    run can pay two."""
    lines: list[str] = []
    for one in streaks:
        lives = float(one.lives)
        paid = [f"+{figure(lives)} {_lives(lives)}", f"+{figure(float(one.points))} points"]
        paid += [f"the {{{{ItemDisplay|{item_name(item)}}}}} trophy" for item in one.items]
        lines.append(f"* Every {ordinal(one.every)} bullseye in a row: {listed(paid)}.")
    return "\n".join(lines) + "\n* A run that is a multiple of more than one of these is paid each."


def wind_intro(every: int, new_wind_chance: float) -> str:
    """How often the wind changes, and what a change brings."""
    return (f"The wind changes after every {ordinal(every)} scoring hit. While it blows, a change "
            f"brings new wind {figure(Percent.of_fraction(new_wind_chance))}% of the time and calm otherwise; "
            "a calm always gives way to new wind.")


#: The one life a reward's word is singular for.
ONE_LIFE = bot_parameter(1, why="the count a page writes life, not lives, for")


def _lives(lives: float) -> str:
    return "life" if lives == ONE_LIFE else "lives"
