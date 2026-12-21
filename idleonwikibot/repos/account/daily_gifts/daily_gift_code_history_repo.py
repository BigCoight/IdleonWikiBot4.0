"""Every stretch of builds in which the Daily Gifts screen accepted a code."""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar

from idleonwikibot.core.store import generated_files, history
from idleonwikibot.models._core.types import shipped
from idleonwikibot.models.account.daily_gifts.daily_gift_code_held import (
    DailyGiftCodeHeld,
)
from idleonwikibot.models.account.daily_gifts.daily_gift_code_record import (
    DailyGiftCodeRecord,
)
from idleonwikibot.models.account.daily_gifts.daily_gift_code_run import DailyGiftCodeRun
from idleonwikibot.paths import EXPORTED_ROOT
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.history_runs import Stored, runs, stored_rows
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.account.gem_shop.limited_specials_history_repo import (
    registered_day,
)


class DailyGiftCodeHistoryRepo(Repository[DailyGiftCodeRun]):
    """One row per code and stretch of builds holding it, keyed ``<code> <first build>``, oldest first.

    **The history is the codes recorded before this build in ``exported/history/gift_codes.json``, and
    this build's own** (its `GiftCodes`), so a build exported before it is filed is already in its own
    history. A stretch starts on the day its first build was published, and ends on the day of the first
    build without the code.
    """

    codes = Section(DailyGiftCodeHeld, "GiftCodes", optional=True)
    place = Place("Daily Gifts")

    #: Where the history files are. The project's; a test points it elsewhere.
    history_root: ClassVar[Path | None] = None

    def build(self) -> None:
        root = self.history_root or generated_files.place(history.folder(EXPORTED_ROOT))
        own = [
            DailyGiftCodeRecord(row=[one.code, shipped(one.reward)])
            for one in self.codes.values()
        ]
        builds = stored_rows(
            self,
            history.GIFT_CODES,
            root,
            own,
            DailyGiftCodeRecord,
            undated=registered_day,
        )
        held = [[record.held() for record in found.value or []] for found in builds]
        names: list[str] = []
        for one in (one for build in held for one in build):
            if one.code not in names:
                names.append(one.code)
        for name in names:
            present = [[one for one in build if one.code == name] for build in held]
            series = [Stored(found.build, found.day, name if here else None) for found, here in zip(builds, present, strict=True)]
            found_runs = runs(series)
            latest = next(here[0] for here in reversed(present) if here)
            for at, run in enumerate(found_runs):
                if run.value is None:
                    continue
                after = found_runs[at + 1] if at + 1 < len(found_runs) else None
                self.add(f"{name} {run.first}", DailyGiftCodeRun.from_record(
                    run, code=name, reward=latest.reward, ended=None if after is None else after.published,
                    current=after is None))
