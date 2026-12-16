"""TournamentRaidLoot and TournamentRaidLineup, from the server's last reading."""

from __future__ import annotations

from idleonwikibot.models.plumbing.server.server_documents import (
    RaidDay,
    TournamentReading,
)
from idleonwikibot.models.plumbing.server.tournament_raid_lineup import (
    TournamentRaidLineup,
)
from idleonwikibot.models.plumbing.server.tournament_raid_loot import TournamentRaidLoot
from idleonwikibot.repos._core.base import AnyRepository, Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.plumbing.server.tournament_shop_item_repo import (
    TOURNAMENT,
    companion_ids,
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

    def __init__(self, repo: AnyRepository, day: RaidDay, kind: str) -> None:
        self.repo = repo
        self.day = day
        self.kind = kind
        self.companions = companion_ids(repo.version)

    def known(self, index: int) -> str | None:
        """The companion's id, or None with a problem where ``CompanionDB`` has no such row."""
        found = self.companions.get(index)
        if found is None:
            self.repo.version.problem(
                f"{type(self.repo).__name__} day {self.day.shop_day}: no CompanionDB row {index!r}"
            )
        return found

    def difficulties(self) -> list[tuple[int, list[tuple[int, int]]]]:
        """Each difficulty's entries, a difficulty whose string is not packed pairs left out."""
        found = []
        for difficulty, text in enumerate(self.day.strings):
            try:
                found.append((difficulty, packed(text)))
            except ValueError:
                self.repo.version.problem(
                    f"{type(self.repo).__name__}: {self.kind} {difficulty} is not packed pairs: {text!r}"
                )
        return found


def add_loot[L: TournamentRaidLoot](
    repo: Repository[L], day: RaidDay, model: type[L], prefix: str = ""
) -> None:
    """Add one day's raid rewards (``rr``): one model per difficulty and companion."""
    raids = Raids(repo, day, "rr")
    for difficulty, entries in raids.difficulties():
        for companion, one_in in entries:
            companion_id = raids.known(companion)
            repo.add(
                f"{prefix}{difficulty}:{companion_id or companion}",
                model(difficulty=difficulty, companion=companion, companion_id=companion_id, one_in=one_in,
                      raid_day=day.raid_day, shop_day=day.shop_day, taken=day.taken),
            )


def add_lineup[L: TournamentRaidLineup](
    repo: Repository[L], day: RaidDay, model: type[L], prefix: str = ""
) -> None:
    """Add one day's raid rosters (``rl``): one model per difficulty and run."""
    raids = Raids(repo, day, "rl")
    for difficulty, entries in raids.difficulties():
        for order, (companion, plus, count) in enumerate(runs(entries), 1):
            repo.add(
                f"{prefix}{difficulty}:{order}",
                model(difficulty=difficulty, order=order, companion=companion, companion_id=raids.known(companion),
                      plus=plus == 1, count=count, raid_day=day.raid_day, shop_day=day.shop_day, taken=day.taken),
            )


def live_day(reading: TournamentReading, strings: list[str]) -> RaidDay:
    """The live reading's raid strings of one kind, with its raid day, shop day and moment."""
    fields = reading.fields
    return RaidDay(strings=strings, raid_day=fields.raid_day, shop_day=fields.shop_day, taken=reading.taken)


class TournamentRaidLootRepo(Repository[TournamentRaidLoot]):
    """Each raid difficulty's rewards and odds when the server was last read for this build.

    Keyed ``difficulty:companionId``.
    """

    sections = ("CompanionDB",)
    reading = Section(TournamentReading, TOURNAMENT, one=True)
    place = Place("Server")

    def build(self) -> None:
        add_loot(self, live_day(self.reading, self.reading.fields.raid_rewards), TournamentRaidLoot)


class TournamentRaidLineupRepo(Repository[TournamentRaidLineup]):
    """Each raid difficulty's roster, as runs, when the server was last read for this build.

    Keyed ``difficulty:order``.
    """

    sections = ("CompanionDB",)
    reading = Section(TournamentReading, TOURNAMENT, one=True)
    place = Place("Server")

    def build(self) -> None:
        add_lineup(self, live_day(self.reading, self.reading.fields.raid_lineups), TournamentRaidLineup)
