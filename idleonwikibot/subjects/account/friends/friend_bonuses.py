"""``Module:FriendBonuses/data.json``: every friend bonus the game has offered.

- **Bonuses** (`FriendBonusHistoryRepo`, `ServerVarRepo`): each bonus the friend
  screen has held, in the game's order, with its base and its worth at the
  formula's most level; the days it was offered, from the builds that offered
  it. A build that lists the offered bonuses in its code offers those; from the
  build that reads the list from the server (``offered_by``), a bonus is
  offered while the server's list holds it. The server's list is known only as
  the bot last read it (``server_read``), and that read stands for every build
  that reads the list: a bonus it leaves out was last offered by the builds
  that listed it in their code.
- **Values**: each formula the bonuses have been worked out by, newest first,
  with the builds and days it held, written for the calculator gadget (``L`` the
  sender's account level); and the companions that raise every bonus.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.facts.account.friends.friend_bonuses import (
    FriendBonusesRecord,
    FriendCurve,
)
from idleonwikibot.models.account.friends.friend_bonus_era import FriendBonusEra
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.friends.friend_bonus_history_repo import (
    FriendBonusHistoryRepo,
)
from idleonwikibot.repos.account.pets.companion_repo import CompanionRepo
from idleonwikibot.repos.plumbing.server.server_var_history_repo import (
    ServerVarHistoryRepo,
)
from idleonwikibot.repos.plumbing.server.server_var_repo import ServerVarRepo


def worth(curve: FriendCurve, base: float, level: float) -> float:
    """A bonus of ``base`` sent at ``level``, before the companions' shares."""
    held = min(curve.level_cap, max(0.0, level))
    return base * min(curve.cap, curve.floor + curve.scale * held / (held + curve.half))


def formula(curve: FriendCurve, base: float) -> str:
    """:func:`worth` in the calculator gadget's language, ``L`` the level."""
    held = f"min({curve.level_cap:g}, max(0, L))"
    return f"{base:g} * min({curve.cap:g}, {curve.floor:g} + {curve.scale:g} * {held} / ({held} + {curve.half:g}))"


def _offered(record: FriendBonusesRecord, index: int, listed: set[int] | None) -> str | None:
    """``code`` or ``server`` where the record offers bonus ``index``, else None.

    ``listed`` is every index any reading of the server's list held; None where none is known.
    """
    if index not in {one.index for one in record.bonuses}:
        return None
    if record.offered is not None:
        return "code" if index in record.offered else None
    return "server" if listed is None or index in listed else None


def _readings(source: Any, eras: list[FriendBonusEra]) -> list[tuple[str, set[int]]]:
    """Each reading of the server's list, oldest first: the day it was taken and the indexes it held."""
    named = eras[-1].record.offered_by if eras else None
    if not named:
        return []
    readings = []
    for reading in source.repo(ServerVarHistoryRepo).as_list:
        value = reading.fields.get(named)
        if value is not None:
            readings.append((str(reading.taken)[:10], {int(one) for one in str(value).split(",") if one.strip()}))
    return sorted(readings, key=lambda one: one[0])


def _server(source: Any, eras: list[FriendBonusEra]) -> tuple[list[int] | None, str | None]:
    """The server's list as last read, and the day it was read, where the newest era reads it."""
    named = eras[-1].record.offered_by if eras else None
    held = source.repo(ServerVarRepo).get(named) if named else None
    if held is None:
        return None, None
    return [int(one) for one in str(held.value).split(",") if one.strip()], str(held.taken)[:10]


def _listing(readings: list[tuple[str, set[int]]], index: int) -> tuple[str | None, str | None]:
    """The day of the last reading that listed ``index``, and of the first one after it that did not."""
    last = next((at for at, held in reversed(readings) if index in held), None)
    if last is None:
        return None, None
    return last, next((at for at, held in readings if at > last and index not in held), None)


class FriendBonuses(Subject):
    """Every friend bonus, what it is worth by the sender's level, and when it was offered."""

    place = Place("Friends")

    bonuses = Table("bonus_rows", key="name", notes=False, values="bonus_values")

    def _eras(self) -> list[FriendBonusEra]:
        return list(self.source.repo(FriendBonusHistoryRepo).as_list)

    def bonus_rows(self) -> list[dict[str, Any]]:
        eras = self._eras()
        if not eras:
            return []
        server, read = _server(self.source, eras)
        readings = _readings(self.source, eras)
        listed = set().union(*(held for _, held in readings)) if readings else (set(server) if server is not None else None)
        newest = eras[-1].record
        texts: dict[int, tuple[str, float]] = {}
        for era in eras:
            for one in era.record.bonuses:
                texts[one.index] = (one.text, one.base)
        rows: list[dict[str, Any]] = []
        for index in sorted(texts):
            text, base = texts[index]
            # Where the server chooses, a bonus any reading listed was offered by every build
            # that reads the list.
            offered = [(era, _offered(era.record, index, listed)) for era in eras]
            held = [(era, how) for era, how in offered if how is not None]
            if not held:
                continue
            first, last = held[0][0], held[-1][0]
            current = last is eras[-1]
            ended = None if current else eras[eras.index(last) + 1]
            # Offered by the server in the newest era, but not in its list as read.
            dropped = not current and newest.offered is None and index in {one.index for one in newest.bonuses}
            last_listed, unlisted_since = _listing(readings, index)
            rows.append({
                "index": index,
                "name": text.replace("{%", "").strip(),
                "text": text,
                "base": base,
                "most": worth(newest.curve, base, newest.curve.level_cap),
                "from": first.published, "from_build": first.first,
                "until": ended.published if ended else None, "until_build": ended.first if ended else None,
                "server": held[-1][1] == "server" or dropped,
                "server_read": read if newest.offered is None else None,
                "in_server_list": (index in server) if server is not None and newest.offered is None else None,
                "last_listed": last_listed if newest.offered is None and unlisted_since else None,
                "unlisted_since": unlisted_since if newest.offered is None else None,
                "formula": formula(newest.curve, base),
            })
        return rows

    def bonus_values(self) -> dict[str, Any]:
        """Each formula with the builds it held, newest first, and the companions' shares."""
        eras = self._eras()
        if not eras:
            return {}
        curves: list[dict[str, Any]] = []
        for era in eras:
            curve = era.record.curve
            if curves and curves[-1]["curve"] == curve.model_dump():
                curves[-1] |= {"last": era.last}
                continue
            curves.append({"curve": curve.model_dump(), "first": era.first, "last": era.last, "from": era.published,
                           "formulas": [{"name": one.text.replace("{%", "").strip(), "formula": formula(curve, one.base)}
                                        for one in era.record.bonuses]})
        companions = self.source.repo(CompanionRepo).as_list
        shares = [
            {"companion": self.source.enemy_name(str(companions[one.companion].id))
             if one.companion < len(companions) else str(one.companion),
             "percent": one.percent, "plus": one.plus}
            for one in eras[-1].record.shares
        ]
        newest = eras[-1].record
        return {
            "curves": list(reversed(curves)),
            "level_cap": newest.curve.level_cap,
            "offered_by": newest.offered_by,
            "shares": shares,
        }
