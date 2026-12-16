"""FriendCurveRun."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models.account.friends.friend_bonuses_record import FriendCurve


class FriendFormula(Model):
    """One bonus's worth by level on a curve (:meth:`FriendCurve.formula`)."""

    name: str
    formula: str


class FriendCurveRun(Model):
    """A run of builds whose friend bonuses are worked out by one curve, oldest first: the first and last
    build's labels, the day the first was published, and each bonus of the run's first build by it."""

    curve: FriendCurve
    first: str
    last: str
    published: str | None
    formulas: list[FriendFormula]
