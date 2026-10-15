"""Pacific time, the game's day."""

from __future__ import annotations

import pytest

from idleonwikibot.core.wiki.pacific import pacific_date, pacific_minute


def test_a_morning_utc_read_is_the_evening_before_in_pacific_daylight_time() -> None:
    # Shop day 238 was read at 06:47 UTC on 14 October: 23:47 on the 13th.
    assert pacific_date("2026-10-14T06:47:34Z") == "2026-10-13"
    assert pacific_minute("2026-10-14T06:47:34Z") == "2026-10-13 23:47"


@pytest.mark.parametrize(
    ("moment", "shown"),
    [
        ("2026-03-08T09:59:00Z", "2026-03-08 01:59"),  # still standard time (UTC-8)
        ("2026-03-08T10:00:00Z", "2026-03-08 03:00"),  # daylight time begins: 02:00 becomes 03:00
        ("2026-11-01T08:59:00Z", "2026-11-01 01:59"),  # still daylight time (UTC-7)
        ("2026-11-01T09:00:00Z", "2026-11-01 01:00"),  # daylight time ends: 02:00 becomes 01:00
        ("2027-01-01T05:00:00Z", "2026-12-31 21:00"),
        ("2026-10-18T20:00:00Z", "2026-10-18 13:00"),
    ],
)
def test_the_united_states_daylight_time_rule(moment: str, shown: str) -> None:
    assert pacific_minute(moment) == shown
