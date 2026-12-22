"""A stretch of builds across which the Daily Gifts screen accepts a code."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import DisplayText


class DailyGiftCodeRun(Model):
    """A code with the builds that accepted it, in one unbroken stretch.

    ``first`` and ``last`` are the labels of the first and last build holding it; ``published`` is the
    day (US Pacific time) the first was published and ``ended`` the day the next build, the first
    without the code, was; ``current`` is whether the newest build still holds it. A day is None
    where the capture records none. A code that leaves and returns is two runs.
    """

    code: str
    reward: DisplayText
    first: str
    last: str
    published: str | None = None
    ended: str | None = None
    current: bool = False

    class Meta:
        match_on = "code"
        # The code a player types.
        show = ("code",)

    def render(self) -> str:
        return self.code
