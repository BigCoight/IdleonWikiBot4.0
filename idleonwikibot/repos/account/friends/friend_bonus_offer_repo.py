"""Every friend bonus the game has offered, and when."""

from __future__ import annotations

from typing import NamedTuple

from idleonwikibot.models.account.friends.friend_bonus_era import FriendBonusEra
from idleonwikibot.models.account.friends.friend_bonus_offer import FriendBonusOffer
from idleonwikibot.models.account.friends.friend_bonuses_record import FriendBonusesRecord
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.friends.friend_bonus_history_repo import (
    FriendBonusHistoryRepo,
)
from idleonwikibot.repos.plumbing.server.server_var_history_repo import (
    ServerVarHistoryRepo,
)
from idleonwikibot.repos.plumbing.server.server_var_repo import ServerVarRepo


class Reading(NamedTuple):
    """One reading of the server's list: the day it was taken and the bonuses it held."""

    day: str
    held: frozenset[int]


def day_of(reading: Reading) -> str:
    """The day a reading was taken: readings sort by it."""
    return reading.day


def indexes(value: object) -> frozenset[int]:
    """The bonuses a server list (``"0,1,5"``) holds."""
    return frozenset(int(one) for one in str(value).split(",") if one and not one.isspace())


def offered(record: FriendBonusesRecord, index: int, listed: frozenset[int] | None) -> str | None:
    """``code`` or ``server`` where the record offers bonus ``index``, else None.

    ``listed`` is every index any reading of the server's list held; None where none is known.
    """
    if index not in {one.index for one in record.bonuses}:
        return None
    if record.offered is not None:
        return "code" if index in record.offered else None
    return "server" if listed is None or index in listed else None


def listing(readings: list[Reading], index: int) -> tuple[str | None, str | None]:
    """The day of the last reading that listed ``index``, and of the first one after it that did not."""
    last = next((one.day for one in reversed(readings) if index in one.held), None)
    if last is None:
        return None, None
    return last, next((one.day for one in readings if one.day > last and index not in one.held), None)


class FriendBonusOfferRepo(Repository[FriendBonusOffer]):
    """Each bonus the friend screen has held (`FriendBonusHistoryRepo`), in the game's order, keyed by its
    name, with the days it was offered.

    A build that lists the offered bonuses in its code offers those; from the build that reads the list
    from the server (``offered_by``), a bonus is offered while the server's list holds it. The list is known
    only as the bot read it (`ServerVarHistoryRepo`, and `ServerVarRepo` for the newest read), and every
    read stands for every build that reads the list: a bonus no read holds was last offered by the builds
    that listed it in their code.
    """

    place = Place("Friends")

    eras: FriendBonusHistoryRepo
    history: ServerVarHistoryRepo
    server: ServerVarRepo

    def build(self) -> None:
        eras = self.eras.as_list
        if not eras:
            return
        named = eras[-1].record.offered_by
        held = self.server.get(named) if named else None
        current = indexes(held.value) if held is not None else None
        readings = sorted((Reading(str(one.taken)[:10], indexes(one.fields[named]))
                           for one in self.history.as_list if named and named in one.fields), key=day_of)
        listed = frozenset[int]().union(*(one.held for one in readings)) if readings else current
        by_server = eras[-1].record.offered is None
        read = str(held.taken)[:10] if held is not None and by_server else None
        for index in sorted({one.index for era in eras for one in era.record.bonuses}):
            ever = [(era, how) for era in eras if (how := offered(era.record, index, listed)) is not None]
            if ever:
                row = self._offer(eras, index, ever, readings, (read, current))
                self.add(row.name, row)

    def _offer(self, eras: list[FriendBonusEra], index: int, ever: list[tuple[FriendBonusEra, str]],
               readings: list[Reading], server: tuple[str | None, frozenset[int] | None]) -> FriendBonusOffer:
        """Bonus ``index`` with the builds that offered it (``ever``, each with how), its listing filled where
        the server chooses: ``server`` is the day its list was last read and what that read held."""
        bonus = next(one for era in reversed(eras) for one in era.record.bonuses if one.index == index)
        newest = eras[-1].record
        since, last = ever[0][0], ever[-1][0]
        ended = None if last is eras[-1] else eras[eras.index(last) + 1]
        by_server = newest.offered is None
        # Offered by the server in the newest era, but not in its list as read.
        dropped = ended is not None and by_server and index in {one.index for one in newest.bonuses}
        last_listed, unlisted_since = listing(readings, index) if by_server else (None, None)
        read, current = server
        return FriendBonusOffer.from_record(
            bonus, name=bonus.name, most=newest.curve.worth(bonus.base, newest.curve.level_cap), published=since.published,
            first=since.first, until=ended.published if ended else None, until_build=ended.first if ended else None,
            server=ever[-1][1] == "server" or dropped, server_read=read,
            in_server_list=index in current if current is not None and by_server else None,
            last_listed=last_listed if unlisted_since else None, unlisted_since=unlisted_since,
            formula=newest.curve.formula(bonus.base))
