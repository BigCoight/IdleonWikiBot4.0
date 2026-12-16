"""When the recording workflow reads the server, for the pages it feeds.

The workflow (`.github/workflows/tournament-record.yml`) reads the tournament
shop and the leaderboards on its `schedule` cron; the wiki pages built from
those readings are published by hand. A page says how often the readings are
taken, the newest reading, and the next one: ``ReadingShown`` is the values a
subject publishes for that line (``update_values`` works them out), and ``Module:Update Schedule`` draws it.

Only the cron forms the workflow uses are read: a fixed minute and an hour
list or step (``17 */6 * * *``, ``17 0,6,12,18 * * *``), every day.
"""

from __future__ import annotations

from collections.abc import Iterable
from datetime import timedelta
from pathlib import Path
from typing import TypedDict

from idleonwikibot.core.wiki.pacific import pacific_minute
from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.plumbing.server.server_reading import ServerReading
from idleonwikibot.paths import PACKAGE_ROOT

WORKFLOW = PACKAGE_ROOT.parent / ".github" / "workflows" / "tournament-record.yml"


#: The hours from one day's reading to the same hour the next day.
_DAY = timedelta(days=1) // timedelta(hours=1)


class ReadingSchedule(TypedDict):
    """What a page says about its readings (``Module:Update Schedule``'s values)."""

    readHours: list[int]
    readMinute: int
    readEvery: int | None
    lastReading: str | None
    lastReadingAt: str | None


class UnreadSchedule(ValueError):
    """The workflow's cron is not one this reader understands."""


def cron(text: str) -> str:
    """The workflow's one ``schedule`` cron line."""
    found = [line.split("cron:", 1)[1].strip().strip("\"'") for line in text.splitlines() if "- cron:" in line]
    if len(found) != 1:
        raise UnreadSchedule(f"{len(found)} cron lines in the workflow")
    return found[0]


def hours_and_minute(expression: str) -> tuple[list[int], int]:
    """The UTC hours and the minute a daily cron runs at."""
    at, hour, *daily = expression.split()
    if daily != ["*", "*", "*"] or not at.isdigit():
        raise UnreadSchedule(f"cron {expression!r}")
    minute = int(at)
    if hour.startswith("*/") and hour[2:].isdigit():
        hours = list(range(0, _DAY, int(hour[2:])))
    elif all(part.isdigit() for part in hour.split(",")):
        hours = sorted(int(part) for part in hour.split(","))
    else:
        raise UnreadSchedule(f"cron hours {hour!r}")
    return hours, minute


def update_values(taken: Iterable[str], workflow: Path = WORKFLOW) -> ReadingSchedule:
    """What a page says about its readings: the UTC hours and minute they run at,
    the hours between them where they are evenly spaced, and the newest reading
    (``taken``: ISO 8601 UTC moments) in Pacific time and as a moment."""
    hours, minute = hours_and_minute(cron(workflow.read_text(encoding="utf-8")))
    gaps = {later - earlier for earlier, later in zip(hours, [*hours[1:], hours[0] + _DAY], strict=True)}
    newest = max(taken, default=None)
    return {
        "readHours": hours, "readMinute": minute, "readEvery": gaps.pop() if len(gaps) == 1 else None,
        "lastReading": pacific_minute(newest) if newest else None, "lastReadingAt": newest,
    }


class ReadingShown(Shown[ServerReading]):
    """What a page says about a history's readings (``Module:Update Schedule``'s values): the UTC hours and minute
    they run at, the hours between them, and the newest reading in Pacific time and as a moment."""

    read_hours: list[int]
    read_minute: int
    read_every: int | None
    last_reading: str | None
    last_reading_at: str | None

    @classmethod
    def of(cls, one: ServerReading, source: Source, **given: object) -> ReadingShown:
        said = update_values([one.last_reading_at] if one.last_reading_at else [])
        return super().of(one, source, read_hours=said["readHours"], read_minute=said["readMinute"],
                          read_every=said["readEvery"], last_reading=said["lastReading"],
                          last_reading_at=said["lastReadingAt"])
