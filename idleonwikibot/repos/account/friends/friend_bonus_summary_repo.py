"""The newest build's friend bonuses as a whole."""

from __future__ import annotations

from idleonwikibot.models._core.types import MonsterId
from idleonwikibot.models.account.friends.friend_bonus_summary import (
    FriendBonusSummary,
    FriendShareRow,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.friends.friend_bonus_history_repo import (
    FriendBonusHistoryRepo,
)
from idleonwikibot.repos.account.pets.companion_repo import CompanionRepo


class FriendBonusSummaryRepo(Repository[FriendBonusSummary]):
    """One row, keyed ``friends``, from the newest run of `FriendBonusHistoryRepo`; none where no build
    has friend bonuses. A share's companion is `CompanionDB`'s row at its index (`CompanionRepo`)."""

    place = Place("Friends", plumbing=True)

    eras: FriendBonusHistoryRepo
    companions: CompanionRepo

    def build(self) -> None:
        eras = self.eras.as_list
        if not eras:
            return
        newest = eras[-1].record
        companions = self.companions.as_list
        shares: list[FriendShareRow] = []
        for one in newest.shares:
            if one.companion >= len(companions):
                self.version.problem(f"FriendBonusXtraMulti: companion {one.companion} is past CompanionDB's rows")
            named = MonsterId(companions[one.companion].id) if one.companion < len(companions) else None
            shares.append(FriendShareRow(companion=named, percent=one.percent, plus=one.plus))
        self.add("friends", FriendBonusSummary(level_cap=newest.curve.level_cap, offered_by=newest.offered_by,
                                               shares=shares))
