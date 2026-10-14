"""TournamentRaidLoot and TournamentRaidLineup, from the server's last reading."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.server.tournament_raid_lineup import TournamentRaidLineup
from idleonwikibot.models.server.tournament_raid_loot import TournamentRaidLoot
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.server.tournament_shop_item_repo import COMPANION_ID, TOURNAMENT

#: What separates one entry of a packed raid string from the next.
ENTRY = ";"
#: What separates an entry's two numbers.
PART = ","


def packed(text: object) -> list[tuple[int, int]]:
    """A packed raid string's entries as pairs: ``"170,10;172,25"`` is ``[(170, 10), (172, 25)]``.

    Raises:
        ValueError: If an entry is not two whole numbers.
    """
    found = []
    for entry in str(text or "").split(ENTRY):
        if not entry:
            continue
        first, second = entry.split(PART)
        found.append((int(first), int(second)))
    return found


def runs(entries: list[tuple[int, int]]) -> list[tuple[int, int, int]]:
    """A roster's entries as runs, ``(companion, plus, count)``, in order."""
    found: list[tuple[int, int, int]] = []
    for companion, plus in entries:
        if found and found[-1][:2] == (companion, plus):
            found[-1] = (companion, plus, found[-1][2] + 1)
        else:
            found.append((companion, plus, 1))
    return found


def add_raids(
    repo: Repository[Any],
    day: dict[str, Any],
    kind: str,
    model: type[TournamentRaidLoot] | type[TournamentRaidLineup],
    prefix: str = "",
) -> None:
    """Add one day's loot (``kind`` ``"rr"``) or roster runs (``"rl"``): one model per entry or run."""
    companions = repo.section("CompanionDB")
    name = type(repo).__name__

    def known(index: int) -> str | None:
        if 0 <= index < len(companions):
            return str(companions[index][COMPANION_ID])
        repo.version.problem(f"{name} day {day.get('shop_day')}: no CompanionDB row {index!r}")
        return None

    when = {"raid_day": day.get("raid_day"), "shop_day": day.get("shop_day"), "taken": day["taken"]}
    for difficulty, text in enumerate(day.get(kind) or []):
        try:
            entries = packed(text)
        except ValueError:
            repo.version.problem(f"{name}: {kind} {difficulty} is not packed pairs: {text!r}")
            continue
        if kind == "rr":
            for companion, one_in in entries:
                companion_id = known(companion)
                repo.add(
                    f"{prefix}{difficulty}:{companion_id or companion}",
                    model(difficulty=difficulty, companion=companion, companion_id=companion_id,
                          one_in=one_in, **when),
                )
            continue
        for order, (companion, plus, count) in enumerate(runs(entries), 1):
            repo.add(
                f"{prefix}{difficulty}:{order}",
                model(difficulty=difficulty, order=order, companion=companion, companion_id=known(companion),
                      plus=plus == 1, count=count, **when),
            )


def _reading(repo: Repository[Any]) -> dict[str, Any]:
    payload = repo.section(TOURNAMENT)
    fields = payload["fields"]
    return {"rr": fields.get("RR"), "rl": fields.get("RL"), "raid_day": fields.get("RD"),
            "shop_day": fields.get("S"), "taken": payload["taken"]}


class TournamentRaidLootRepo(Repository[TournamentRaidLoot]):
    """Each raid difficulty's rewards and odds when the server was last read for this build.

    Keyed ``difficulty:companionId``.
    """

    sections = (TOURNAMENT, "CompanionDB")
    category = "Server"

    def build(self) -> None:
        add_raids(self, _reading(self), "rr", TournamentRaidLoot)


class TournamentRaidLineupRepo(Repository[TournamentRaidLineup]):
    """Each raid difficulty's roster, as runs, when the server was last read for this build.

    Keyed ``difficulty:order``.
    """

    sections = (TOURNAMENT, "CompanionDB")
    category = "Server"

    def build(self) -> None:
        add_raids(self, _reading(self), "rl", TournamentRaidLineup)
