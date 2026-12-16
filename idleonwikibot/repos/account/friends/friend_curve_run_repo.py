"""The curves the friend bonuses have been worked out by."""

from __future__ import annotations

from idleonwikibot.models.account.friends.friend_curve_run import (
    FriendCurveRun,
    FriendFormula,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.friends.friend_bonus_history_repo import (
    FriendBonusHistoryRepo,
)


class FriendCurveRunRepo(Repository[FriendCurveRun]):
    """One row per run of builds on one curve (`FriendBonusHistoryRepo`'s runs joined while the curve
    holds), newest first, keyed by its first build; its formulas are its first build's bonuses. None where no
    history is held."""

    place = Place("Friends", plumbing=True)

    eras: FriendBonusHistoryRepo

    def build(self) -> None:
        eras = self.eras.as_list
        if not eras:
            return
        starts = [at for at, era in enumerate(eras) if at == 0 or era.record.curve != eras[at - 1].record.curve]
        for start, end in reversed(list(zip(starts, [*starts[1:], len(eras)], strict=True))):
            first, curve = eras[start], eras[start].record.curve
            self.add(first.first, FriendCurveRun.from_record(
                first, curve=curve, last=eras[end - 1].last,
                formulas=[FriendFormula(name=one.name, formula=curve.formula(one.base)) for one in first.record.bonuses]))
