"""FriendBonusEra."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models.account.friends.friend_bonuses_record import FriendBonusesRecord


class FriendBonusEra(Model):
    """A run of builds whose friend bonuses read the same, oldest first.

    ``first`` and ``last`` are the run's first and last builds' labels, and
    ``published`` the day its first build was published (UTC, ``YYYY-MM-DD``),
    where the manifest list says.
    """

    first: str
    last: str
    published: str | None
    record: FriendBonusesRecord
