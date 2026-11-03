"""The named conversions between the game's units."""

from __future__ import annotations

from idleonwikibot.models._core.units import Milliseconds, Percent


def test_milliseconds_are_seconds_a_thousandth_as_many() -> None:
    assert Milliseconds.to_seconds(15000) == 15
    assert Milliseconds.to_seconds(250) == 0.25


def test_a_percent_is_a_fraction_and_a_factor() -> None:
    assert (Percent.to_fraction(25), Percent.to_factor(25), Percent.of_fraction(0.25)) == (0.25, 1.25, 25)
