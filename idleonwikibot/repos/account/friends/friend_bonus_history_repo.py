"""The friend bonuses across every archived build."""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar

from idleonwikibot.core.extract.facts import FACTS_SECTION
from idleonwikibot.core.store import generated_files, history
from idleonwikibot.facts.account.friends.friend_bonuses import FRIEND_BONUSES
from idleonwikibot.models.account.friends.friend_bonus_era import FriendBonusEra
from idleonwikibot.models.account.friends.friend_bonuses_record import FriendBonusesRecord
from idleonwikibot.paths import EXPORTED_ROOT
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.history_runs import runs, stored
from idleonwikibot.repos._core.places import Place


class FriendBonusHistoryRepo(Repository[FriendBonusEra]):
    """One row per run of builds whose friend bonuses read the same, keyed by its first build.

    **The history is the records before this build in
    ``exported/history/friend_bonuses.json``, and this build's own**, from its
    `_customblocks` (:mod:`core.store.history`). A build with no friend bonuses
    (every one before 1.00) starts no run.
    """

    sections = (FACTS_SECTION,)
    place = Place("Friends")

    #: Where the history files are. The project's; a test points it elsewhere.
    history_root: ClassVar[Path | None] = None

    def build(self) -> None:
        own = self.version.fact_records().get(FRIEND_BONUSES.name)
        root = self.history_root or generated_files.place(history.folder(EXPORTED_ROOT))
        for run in runs(stored(self, history.FRIEND_BONUSES_FILE, root, own, FriendBonusesRecord)):
            if run.value is not None:
                self.add(run.first, FriendBonusEra.from_record(run, record=run.value))
