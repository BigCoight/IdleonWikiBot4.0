"""Pacific time, the game's day: an ISO 8601 UTC moment as the wiki shows it.

The game's day turns over on the Pacific calendar, so the dates a page shows are Pacific. The
repositories keep their ISO UTC values and a subject converts them where it draws them. The
United States rule is applied directly (daylight time from the second Sunday of March at 02:00
standard time to the first Sunday of November at 02:00 daylight time, since 2007), so no time-zone
database is needed.
"""

from __future__ import annotations

from datetime import UTC, datetime, timedelta, timezone

#: The column heading's word for these moments.
LABEL = "Pacific"


def _sunday(year: int, month: int, nth: int) -> datetime:
    """The ``nth`` Sunday of a month, at midnight UTC."""
    first = datetime(year, month, 1, tzinfo=UTC)
    return first + timedelta(days=(6 - first.weekday()) % 7 + 7 * (nth - 1))


def pacific(moment: str) -> datetime:
    """An ISO 8601 UTC moment (``2026-10-14T06:47:34Z``) as a Pacific time."""
    when = datetime.fromisoformat(moment.replace("Z", "+00:00")).astimezone(UTC)
    starts = _sunday(when.year, 3, 2) + timedelta(hours=10)
    ends = _sunday(when.year, 11, 1) + timedelta(hours=9)
    return when.astimezone(timezone(timedelta(hours=-7 if starts <= when < ends else -8)))


def pacific_date(moment: str) -> str:
    """The Pacific date of a moment: ``2026-10-13``."""
    return pacific(moment).strftime("%Y-%m-%d")


def pacific_minute(moment: str) -> str:
    """The Pacific date and time of a moment to the minute: ``2026-10-13 23:47``."""
    return pacific(moment).strftime("%Y-%m-%d %H:%M")


def pacific_minute_or_none(moment: str | None) -> str | None:
    """:func:`pacific_minute`, for a moment that may not be known: None where it is not."""
    return pacific_minute(moment) if moment else None


def headed(word: str) -> str:
    """A column heading for moments in Pacific time: ``Start (Pacific)``."""
    return f"{word} ({LABEL})"
