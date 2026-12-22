"""When Valve published each build, read from the transcribed manifest list.

A capture records the Steam depot manifest it came from (`VersionEntry.manifest`),
and `docs/steam-manifests.md` gives every manifest's publish time as SteamDB lists
it. Joined, they date a build: **the day a build was published is the day what it
ships went live**, which no capture records about itself (`captured` is when the
archive looked at the build, and a recovery run captures fifty in an afternoon).

A capture with no manifest id, or one the list does not hold, has no date. Nothing
is inferred from the order of the list or the capture time: two manifests published
the same week fit either of two captures equally well.
"""

from __future__ import annotations

from collections.abc import Mapping
from datetime import UTC, datetime, timedelta
from functools import cache
from pathlib import Path

from idleonwikibot.core.store.entry import VersionEntry
from idleonwikibot.core.store.sweep import parse_list
from idleonwikibot.paths import DOCS_ROOT
from idleonwikibot.repos._core.read_inputs import note_file

#: The hand-transcribed list of every manifest of the depot.
MANIFESTS = DOCS_ROOT / "steam-manifests.md"


@cache
def _published(path: Path) -> dict[str, datetime]:
    if not path.is_file():
        return {}
    return {row.gid: row.when for row in parse_list(path.read_text(encoding="utf-8"))}


def published(entry: VersionEntry, manifests: Path = MANIFESTS) -> datetime | None:
    """When the capture's manifest was published (UTC), or None if nothing says."""
    if not entry.manifest:
        return None
    note_file(manifests)
    return _published(manifests).get(str(entry.manifest))


def years(days: Mapping[str, str | None]) -> dict[str, str]:
    """The year each build was published, by label, from every build's day in build order: a build with
    no day is of the year of the one before it, and one before any day has none."""
    found: dict[str, str] = {}
    year = ""
    for label, day in days.items():
        year = day.partition("-")[0] if day else year
        if year:
            found[label] = year
    return found


def pacific(when: datetime) -> datetime:
    """``when`` (UTC) on US Pacific time: UTC-7 from 02:00 local on the second Sunday of March
    to 02:00 local on the first Sunday of November, UTC-8 otherwise."""
    year = when.year
    march = datetime(year, 3, 8, 10, tzinfo=UTC)
    starts = march + timedelta(days=(6 - march.weekday()) % 7)
    november = datetime(year, 11, 1, 9, tzinfo=UTC)
    ends = november + timedelta(days=(6 - november.weekday()) % 7)
    return when - timedelta(hours=7 if starts <= when < ends else 8)


def pacific_day(stamp: datetime | str | None) -> str | None:
    """The day a publication (UTC, a datetime or ``YYYY-MM-DDTHH:MM:SSZ``) fell on for players
    in US Pacific time, as the wiki dates what a build brought."""
    if not stamp:
        return None
    when = (
        stamp
        if isinstance(stamp, datetime)
        else datetime.strptime(str(stamp), "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC)
    )
    return pacific(when).strftime("%Y-%m-%d")
