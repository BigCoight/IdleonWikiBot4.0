"""A bonus's text against two numbers, with and without it."""

from __future__ import annotations

import pytest

from idleonwikibot.core.bonuses.text_properties import (
    Kind,
    Property,
    Reading,
    property_of,
)


@pytest.mark.parametrize(
    ("text", "kind", "amount"),
    [
        ("1.30X TOTAL SPELUNKING POW", Kind.TIMES, 1.3),
        ("35% RESEARCH EXP GAINS", Kind.MORE, 35),
        ("+100%_Max_Charge", Kind.MORE, 100),
        ("The first 5 upgrades in the Royal Armory are 50% cheaper", Kind.CHEAPER, 50),
        ("-50% KITCHEN UPGRADE COSTS", Kind.CHEAPER, 50),
    ],
)
def test_a_wording_gives_its_property(text: str, kind: Kind, amount: float) -> None:
    assert property_of(text) == Property(kind, amount)


def test_a_text_without_a_known_wording_gives_none() -> None:
    assert property_of("Unlocks the next island") is None


def test_a_multiplier_added_to_a_sum_fails_beside_another_bonus() -> None:
    times = Property(Kind.TIMES, 1.5)
    assert not times.problem(1, 1.5)
    assert times.problem(2, 2.5)


def test_a_percentage_is_points_of_a_number_printed_as_one() -> None:
    more = Property(Kind.MORE, 100)
    assert not more.problem(200, 300, printed_as_percent=True)
    assert more.problem(200, 210, printed_as_percent=True)


def test_a_percentage_of_a_plain_number_is_held_against_its_peer() -> None:
    more = Property(Kind.MORE, 20)
    assert not more.problem(2, 2.2)
    assert not more.problem(2, 2.2, peer=2.2)
    assert more.problem(2, 2.03, peer=2.2)
    assert more.problem(2, 2)
    assert more.problem(2, 3)


def test_half_price_is_half_the_cost_and_not_the_cost_over_one_and_a_half() -> None:
    cheaper = Property(Kind.CHEAPER, 50)
    assert not cheaper.problem(100, 50)
    assert cheaper.problem(100, 100 / 1.5)


@pytest.mark.parametrize(
    ("states", "having", "right"),
    [
        (Property(Kind.FLAT, 20), 120, True),
        (Property(Kind.FLAT, 20), 103, False),
        (Property(Kind.CHANCE, 60), 100.6, True),
        (Property(Kind.CHANCE, 60), 100, False),
        (Property(Kind.GROWS, 0), 100, False),
        (Property(Kind.SAME, 0), 101, False),
        (Property(Kind.WHOLE, 25), 125, True),
        (Property(Kind.WHOLE, 25), 120, False),
    ],
)
def test_the_kinds_no_wording_gives(states: Property, having: float, right: bool) -> None:
    assert (not states.problem(100, having)) == right


@pytest.mark.parametrize(
    ("reading", "stated", "having", "comes_to", "right"),
    [
        # "1.5x faster, applied TWICE": from 1.5x to 3x, not to 2.25x.
        (Reading.REPEATED, Property(Kind.TIMES, 1.5), 3, 2, True),
        (Reading.REPEATED, Property(Kind.TIMES, 1.5), 4.5, 2, False),
        # 1.5x beside another 1.5x: 2x. Adding 50 where 0.50 is meant is no reading of the text.
        (Reading.ADDED, Property(Kind.TIMES, 1.5), 2, 0, True),
        (Reading.ADDED, Property(Kind.TIMES, 1.5), 76.5, 0, False),
        (Reading.ADDED, Property(Kind.TIMES, 1.5), 1.5, 0, False),
        # "-50% cost" as the cost over 1.50.
        (Reading.DIVIDED, Property(Kind.CHEAPER, 50), 1, 0, True),
        (Reading.DIVIDED, Property(Kind.CHEAPER, 50), 1.2, 0, True),
        # More than the figure off is no reading of it.
        (Reading.DIVIDED, Property(Kind.CHEAPER, 50), 0.75, 0, False),
    ],
)
def test_another_reading_holds_only_for_its_own_number(
    reading: Reading, stated: Property, having: float, comes_to: float, right: bool
) -> None:
    assert reading.holds(stated, 1.5, having, comes_to) is right
