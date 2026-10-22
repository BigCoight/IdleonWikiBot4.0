"""Every lineup the gem shop's Limited Specials has sold, from the committed history."""

from __future__ import annotations

from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any, ClassVar

from idleonwikibot.core.store import history
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.limited_specials import SECTION, lineup, offers
from idleonwikibot.core.store.published import published
from idleonwikibot.models.misc.limited_specials_period import (
    LimitedSpecialsOffer,
    LimitedSpecialsPeriod,
)
from idleonwikibot.paths import EXPORTED_ROOT
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.places import Place

#: An offer's identity within a lineup: its slot and the item it hands over.
type Offer = tuple[int, str]

#: One build of the history: its label, when it was published, and its lineup.
type Build = tuple[str, datetime | None, list[dict[str, Any]]]


class LimitedSpecialsHistoryRepo(Repository[LimitedSpecialsPeriod]):
    """One row per period, keyed by its first build, oldest first.

    **The history is the lineups recorded before this build in
    ``exported/history/limited_specials.json``, and this build's own**, read from
    its `MTXinfo` (:mod:`core.store.history`). So a build exported before it is
    filed is already in its own history, and an old build's history stops at it.
    No bundle is read here.

    A period starts when an offer of the one before it is gone -- its slot
    emptied or selling another item -- and is dated by its first build's
    publication: the record's, or the register's where the record was written
    before the capture's manifest was known.
    """

    sections = (SECTION,)
    place = Place("Gem Shop")

    #: Where the history files are. The project's; a test points it elsewhere.
    history_root: ClassVar[Path | None] = None

    def build(self) -> None:
        runs: list[tuple[list[tuple[str, datetime | None]], list[dict[str, Any]]]] = []
        for label, when, record in self._builds():
            if runs and _same_period(runs[-1][1], record):
                runs[-1][0].append((label, when))
                runs[-1] = (runs[-1][0], record)
                continue
            runs.append(([(label, when)], record))
        days = [_day(builds[0][1]) for builds, _ in runs]
        for position, (builds, record) in enumerate(runs):
            if not record:
                continue
            first = builds[0][0]
            try:
                period = LimitedSpecialsPeriod(
                    first=first,
                    last=builds[-1][0],
                    started=days[position],
                    ended=days[position + 1] if position + 1 < len(days) else None,
                    builds=[label for label, _ in builds],
                    offers=[_offer(one) for one in offers(record)],
                )
            except ValueError as error:
                self.version.problem(f"limited specials {first}: {error}")
                continue
            self.add(first, period)

    def _builds(self) -> list[Build]:
        """(label, published, lineup) per build, oldest first, this build's last."""
        sha256 = str(self.version.manifest().get("sha256") or "")
        root = self.history_root or history.folder(EXPORTED_ROOT)
        found: list[Build] = []
        own: datetime | None = None
        for one in history.read(root / history.LIMITED_SPECIALS[0]):
            when = _when(one)
            if one["sha256"] == sha256:
                own = when
                break
            found.append(
                (str(one["build"]), when, list(one[history.LIMITED_SPECIALS[1]]))
            )
        found.append(
            (
                self.version.version,
                own or _registered(sha256),
                lineup(self.section(SECTION)) or [],
            )
        )
        return found


def _when(record: dict[str, Any]) -> datetime | None:
    stamp = record.get("published")
    if stamp:
        return datetime.strptime(str(stamp), "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC)
    return _registered(str(record["sha256"]))


def _registered(sha256: str) -> datetime | None:
    """The publication of a capture the register now names a manifest for."""
    entry = Archive().find(sha256) if sha256 else None
    return published(entry) if entry is not None else None


def _same_period(before: list[dict[str, Any]], after: list[dict[str, Any]]) -> bool:
    """Whether ``after`` continues ``before``'s period: every offer of it still sold.

    A run of builds selling nothing is one stretch, and a build selling nothing
    ends the period before it.
    """
    if not before or not after:
        return not before and not after
    return _offered(before) <= _offered(after)


def _offered(record: list[dict[str, Any]]) -> set[Offer]:
    return {(int(one["slot"]), str(one["row"][0])) for one in record}


def _day(when: datetime | None) -> str | None:
    """The day a period starts, as players in US Pacific time saw it, as the wiki dates it."""
    return pacific(when).strftime("%Y-%m-%d") if when is not None else None


def pacific(when: datetime) -> datetime:
    """``when`` (UTC) on US Pacific time: UTC-7 from 02:00 local on the second Sunday of March
    to 02:00 local on the first Sunday of November, UTC-8 otherwise."""
    year = when.year
    march = datetime(year, 3, 8, 10, tzinfo=UTC)
    starts = march + timedelta(days=(6 - march.weekday()) % 7)
    november = datetime(year, 11, 1, 9, tzinfo=UTC)
    ends = november + timedelta(days=(6 - november.weekday()) % 7)
    return when - timedelta(hours=7 if starts <= when < ends else 8)


def _offer(item: Any) -> LimitedSpecialsOffer:
    return LimitedSpecialsOffer(
        slot=item.slot,
        item=str(item.item),
        name=str(item.shop_name),
        description=str(item.description),
        cost=item.cost,
        cost_increment=item.cost_increment,
        max_purchases=item.max_purchases,
        quantity=item.quantity,
    )
