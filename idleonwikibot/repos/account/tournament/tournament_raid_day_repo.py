"""Each tournament raid difficulty's newest loot and roster, and the days its loot changed."""

from __future__ import annotations

from collections.abc import Sequence

from idleonwikibot.core.store.published import pacific_day
from idleonwikibot.models.account.tournament.tournament_standing import (
    TournamentLootChange,
    TournamentLootShare,
    TournamentRaid,
    TournamentRaidReward,
    TournamentRaidSummary,
    TournamentRosterEntry,
)
from idleonwikibot.models.plumbing.server.tournament_raid_lineup import (
    TournamentRaidLineup,
)
from idleonwikibot.models.plumbing.server.tournament_raid_loot import TournamentRaidLoot
from idleonwikibot.repos._core.base import AnyRepository, Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.pets.companion_repo import CompanionRepo
from idleonwikibot.repos.account.tournament.tournament_raid_names_record_facts import (
    TournamentRaidNamesRecordFacts,
)
from idleonwikibot.repos.plumbing.server.tournament_raid_history_repo import (
    TournamentRaidLineupHistoryRepo,
    TournamentRaidLootHistoryRepo,
)
from idleonwikibot.repos.plumbing.server.tournament_raid_repo import (
    TournamentRaidLineupRepo,
    TournamentRaidLootRepo,
)


def latest[M: TournamentRaidLoot | TournamentRaidLineup](recorded: Sequence[M], last: Sequence[M]) -> list[M]:
    """The newest recorded day's rows, or the build's last reading where no day was recorded with them."""
    if not recorded:
        return list(last)
    newest = max(one.shop_day or 0 for one in recorded)
    return [one for one in recorded if one.shop_day == newest]


def companion_name(repo: AnyRepository, companions: CompanionRepo, companion_id: str | None, index: int) -> str:
    """A companion's name by its id; its id (or row) where `CompanionRepo` has none, reported."""
    known = companions.get(companion_id) if companion_id else None
    if known is None:
        repo.version.problem(f"Tournament: no companion {companion_id or index!r}")
        return str(companion_id or index)
    return known.shown_name


class TournamentRaidDifficultyRepo(Repository[TournamentRaid]):
    """Each raid difficulty of `TournamentRaidNamesRecordFacts`, keyed by its place from 0, easiest first."""

    place = Place("Tournament")

    names: TournamentRaidNamesRecordFacts

    def build(self) -> None:
        held = self.names.row()
        if held is None:
            return
        for index, (label, raid) in enumerate(zip(held.labels, held.names, strict=False)):
            self.add(str(index), TournamentRaid(difficulty=label, raid=raid))

    def of(self, index: int) -> TournamentRaid:
        """The difficulty at ``index``; its number as both names where the game names none."""
        return self.get(str(index)) or TournamentRaid(difficulty=str(index), raid=str(index))


class TournamentRaidRewardRepo(Repository[TournamentRaidReward]):
    """Each companion the newest raid day rewards (`latest` of `TournamentRaidLootHistoryRepo`, else
    `TournamentRaidLootRepo`), keyed ``difficulty:place``, with its chance per win (``1 in N``)."""

    place = Place("Tournament")

    recorded: TournamentRaidLootHistoryRepo
    reading: TournamentRaidLootRepo
    companions: CompanionRepo
    difficulties: TournamentRaidDifficultyRepo

    def build(self) -> None:
        for at, one in enumerate(latest(self.recorded.as_list, self.reading.as_list)):
            self.add(f"{one.difficulty}:{at}", TournamentRaidReward.from_record(
                self.difficulties.of(one.difficulty),
                name=companion_name(self, self.companions, one.companion_id, one.companion),
                chance=1 / one.one_in, date=pacific_day(one.taken)))


class TournamentRaidSummaryRepo(Repository[TournamentRaidSummary]):
    """One row, ``raids``: every difficulty of `TournamentRaidDifficultyRepo`, and the date of the first reward of
    `TournamentRaidRewardRepo`."""

    place = Place("Tournament", plumbing=True)

    difficulties: TournamentRaidDifficultyRepo
    rewards: TournamentRaidRewardRepo

    def build(self) -> None:
        rewards = self.rewards.as_list
        self.add("raids", TournamentRaidSummary(raids=list(self.difficulties.as_list),
                                                date=rewards[0].date if rewards else None))


class TournamentRosterRepo(Repository[TournamentRosterEntry]):
    """Each companion in the newest raid roster (`latest` of `TournamentRaidLineupHistoryRepo`, else
    `TournamentRaidLineupRepo`), keyed ``difficulty:entry``: its runs added up, its upgraded copy apart."""

    place = Place("Tournament")

    recorded: TournamentRaidLineupHistoryRepo
    reading: TournamentRaidLineupRepo
    companions: CompanionRepo
    difficulties: TournamentRaidDifficultyRepo

    def build(self) -> None:
        counted: dict[str, tuple[TournamentRaid, str, str, int]] = {}
        for one in latest(self.recorded.as_list, self.reading.as_list):
            name = companion_name(self, self.companions, one.companion_id, one.companion)
            entry = f"{name}+" if one.plus else name
            key = f"{one.difficulty}:{entry}"
            before = counted.get(key)
            counted[key] = (self.difficulties.of(one.difficulty), entry, name, (before[3] if before else 0) + one.count)
        for key, (raid, entry, name, count) in counted.items():
            self.add(key, TournamentRosterEntry.from_record(raid, entry=entry, name=name, count=count))


class TournamentLootChangeRepo(Repository[TournamentLootChange]):
    """Each recorded day of `TournamentRaidLootHistoryRepo` a difficulty's loot differed from the day recorded before
    it, keyed ``difficulty:day``, by difficulty then day."""

    place = Place("Tournament", plumbing=True)

    recorded: TournamentRaidLootHistoryRepo
    companions: CompanionRepo
    difficulties: TournamentRaidDifficultyRepo

    def build(self) -> None:
        by_day: dict[tuple[int, int], list[TournamentRaidLoot]] = {}
        for one in self.recorded.as_list:
            by_day.setdefault((one.difficulty, one.shop_day or 0), []).append(one)
        before: dict[int, list[TournamentLootShare]] = {}
        for (difficulty, day), entries in sorted(by_day.items()):
            loot = [TournamentLootShare(name=companion_name(self, self.companions, one.companion_id, one.companion),
                                        chance=1 / one.one_in) for one in entries]
            if before.get(difficulty) != loot:
                self.add(f"{difficulty}:{day}", TournamentLootChange(
                    difficulty=self.difficulties.of(difficulty).difficulty, date=pacific_day(entries[0].taken),
                    loot=loot))
            before[difficulty] = loot
