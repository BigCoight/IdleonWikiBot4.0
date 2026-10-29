"""TournamentRaidLoot and TournamentRaidLineup, from the server's last reading."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.plumbing.server.tournament_raid_lineup import (
    TournamentRaidLineup,
)
from idleonwikibot.models.plumbing.server.tournament_raid_loot import TournamentRaidLoot
from idleonwikibot.repos._core.base import AnyRepository, Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.server.tournament_shop_item_repo import (
    COMPANION_ID,
    TOURNAMENT,
)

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


class Raids:
    """One day's raid strings, read for a repository: each difficulty's entries, its companions named."""

    def __init__(self, repo: AnyRepository, day: dict[str, Any], kind: str) -> None:
        self.repo = repo
        self.day = day
        self.kind = kind
        self.companions = repo.section("CompanionDB")
        self.when = {"raid_day": day.get("raid_day"), "shop_day": day.get("shop_day"), "taken": day["taken"]}

    def known(self, index: int) -> str | None:
        """The companion's id, or None with a problem where ``CompanionDB`` has no such row."""
        if 0 <= index < len(self.companions):
            return str(self.companions[index][COMPANION_ID])
        self.repo.version.problem(
            f"{type(self.repo).__name__} day {self.day.get('shop_day')}: no CompanionDB row {index!r}"
        )
        return None

    def difficulties(self) -> list[tuple[int, list[tuple[int, int]]]]:
        """Each difficulty's entries, a difficulty whose string is not packed pairs left out."""
        found = []
        for difficulty, text in enumerate(self.day.get(self.kind) or []):
            try:
                found.append((difficulty, packed(text)))
            except ValueError:
                self.repo.version.problem(
                    f"{type(self.repo).__name__}: {self.kind} {difficulty} is not packed pairs: {text!r}"
                )
        return found


def add_loot[L: TournamentRaidLoot](
    repo: Repository[L], day: dict[str, Any], model: type[L], prefix: str = ""
) -> None:
    """Add one day's raid rewards (``rr``): one model per difficulty and companion."""
    raids = Raids(repo, day, "rr")
    for difficulty, entries in raids.difficulties():
        for companion, one_in in entries:
            companion_id = raids.known(companion)
            repo.add(
                f"{prefix}{difficulty}:{companion_id or companion}",
                model(difficulty=difficulty, companion=companion, companion_id=companion_id,
                      one_in=one_in, **raids.when),
            )


def add_lineup[L: TournamentRaidLineup](
    repo: Repository[L], day: dict[str, Any], model: type[L], prefix: str = ""
) -> None:
    """Add one day's raid rosters (``rl``): one model per difficulty and run."""
    raids = Raids(repo, day, "rl")
    for difficulty, entries in raids.difficulties():
        for order, (companion, plus, count) in enumerate(runs(entries), 1):
            repo.add(
                f"{prefix}{difficulty}:{order}",
                model(difficulty=difficulty, order=order, companion=companion, companion_id=raids.known(companion),
                      plus=plus == 1, count=count, **raids.when),
            )


def _reading(repo: AnyRepository) -> dict[str, Any]:
    payload = repo.section(TOURNAMENT)
    fields = payload["fields"]
    return {"rr": fields.get("RR"), "rl": fields.get("RL"), "raid_day": fields.get("RD"),
            "shop_day": fields.get("S"), "taken": payload["taken"]}


class TournamentRaidLootRepo(Repository[TournamentRaidLoot]):
    """Each raid difficulty's rewards and odds when the server was last read for this build.

    Keyed ``difficulty:companionId``.
    """

    sections = (TOURNAMENT, "CompanionDB")
    place = Place("Server")

    def build(self) -> None:
        add_loot(self, _reading(self), TournamentRaidLoot)


class TournamentRaidLineupRepo(Repository[TournamentRaidLineup]):
    """Each raid difficulty's roster, as runs, when the server was last read for this build.

    Keyed ``difficulty:order``.
    """

    sections = (TOURNAMENT, "CompanionDB")
    place = Place("Server")

    def build(self) -> None:
        add_lineup(self, _reading(self), TournamentRaidLineup)
