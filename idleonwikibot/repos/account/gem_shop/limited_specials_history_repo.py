"""Every lineup the gem shop's Limited Specials has sold, from the committed history."""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar

from idleonwikibot.core.store import generated_files, history
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.limited_specials import SECTION, lineup, offers
from idleonwikibot.core.store.published import pacific_day, published
from idleonwikibot.models.account.gem_shop.limited_specials_period import (
    GemShopGrid,
    LimitedSpecialsOffer,
    LimitedSpecialsPeriod,
    LineupSlot,
)
from idleonwikibot.paths import EXPORTED_ROOT
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.history_runs import Stored, stored_rows
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section

#: An offer's identity within a lineup: its slot and the item it hands over.
type Offer = tuple[int, str]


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

    grid = Section(GemShopGrid, SECTION, one=True)
    place = Place("Gem Shop")

    #: Where the history files are. The project's; a test points it elsewhere.
    history_root: ClassVar[Path | None] = None

    def build(self) -> None:
        root = self.history_root or generated_files.place(history.folder(EXPORTED_ROOT))
        builds = stored_rows(self, history.LIMITED_SPECIALS, root, lineup(self.grid.values) or [], LineupSlot,
                             undated=registered_day)
        runs: list[list[Stored[list[LineupSlot]]]] = []
        for one in builds:
            if runs and same_period(runs[-1][-1].value or [], one.value or []):
                runs[-1].append(one)
            else:
                runs.append([one])
        for position, run in enumerate(runs):
            record = run[-1].value or []
            if not record:
                continue
            following = runs[position + 1][0].day if position + 1 < len(runs) else None
            try:
                period = LimitedSpecialsPeriod(
                    first=run[0].build, last=run[-1].build, started=run[0].day, ended=following,
                    builds=[one.build for one in run],
                    offers=[LimitedSpecialsOffer.from_record(one, name=one.shop_name) for one in offers(record)])
            except ValueError as error:
                self.version.problem(f"limited specials {run[0].build}: {error}")
                continue
            self.add(run[0].build, period)


def registered_day(sha256: str) -> str | None:
    """The day (US Pacific time) a capture the register now names a manifest for was published."""
    entry = Archive().find(sha256) if sha256 else None
    return pacific_day(published(entry)) if entry is not None else None


def same_period(before: list[LineupSlot], after: list[LineupSlot]) -> bool:
    """Whether ``after`` continues ``before``'s period: every offer of it still sold.

    A run of builds selling nothing is one stretch, and a build selling nothing
    ends the period before it.
    """
    if not before or not after:
        return not before and not after
    return offered(before) <= offered(after)


def offered(record: list[LineupSlot]) -> set[Offer]:
    """Each offer of a lineup: its slot and the item it hands over."""
    return {(one.slot, one.row[0]) for one in record}
