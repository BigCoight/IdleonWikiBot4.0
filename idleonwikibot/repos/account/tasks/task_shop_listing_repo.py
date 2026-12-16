"""The merit shops, the unlocks each anvil tab opens, the task trophies each unlock needs and the unlocks each
anvil tab needs, as the task board lists them."""

from __future__ import annotations

from idleonwikibot.facts.account.merit_shops.task_rules import TASK_RULES
from idleonwikibot.models._core.plain_values import number_of
from idleonwikibot.models._core.types import ItemId, Numeric, spaced_words
from idleonwikibot.models.account.merit_shops.task_shop_entry import TaskShopEntry
from idleonwikibot.models.account.tasks.task_listing import (
    TaskShopListing,
    TaskTab,
    TaskTrophy,
    TaskUnlockStep,
    TaskUnlockTier,
)
from idleonwikibot.models.account.tasks.task_unlock import TaskUnlock
from idleonwikibot.overrides.constants import pending
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule
from idleonwikibot.repos.account.merit_shops.task_shop_upgrade_repo import (
    TaskShopUpgradeRepo,
)
from idleonwikibot.repos.account.tasks.task_board_repo import TASKS_PER_WORLD, by_world
from idleonwikibot.repos.account.tasks.task_repo import TaskRepo
from idleonwikibot.repos.account.tasks.task_unlock_repo import TaskUnlockRepo
from idleonwikibot.repos.items.item_repo import ItemRepo

#: The item id a gem reward carries in ``TaskUnlocks``. On such a row the second field holds how many gems
#: rather than an anvil tab.
GEMS = "PremiumGem"

#: A merit shop purchase that gives nothing of its own.
NO_REWARD = "Blank"

#: The unlocks each anvil tab from the second on needs: the list the task board holds (``_GenINFO[20]`` of
#: ``ActorEvents_312``, ``7 22 60 90 106 119 999 999``). The board reads the first six; ``999`` is a sentinel.
UNLOCKS_FOR_TABS = pending((7, 22, 60, 90, 106, 119), why="fact: the unlocks per anvil tab the task board lists")


def task_names(tasks: TaskRepo) -> dict[int, list[str]]:
    """Each world's task names (not its daily tasks), in the board's order."""
    return {world: [str(one.name) for one in rows[:TASKS_PER_WORLD]] for world, rows in by_world(tasks).items()}


class TaskShopListingRepo(Repository[TaskShopListing]):
    """Each written purchase of `TaskShopUpgradeRepo`, keyed ``world:number`` (numbered in the shop's order, the
    unwritten rows counted): the task it needs by name (`TaskRepo`), its reward's item name (`ItemRepo`).

    The shop draws a purchase's second line only where it needs no task; on the others the line holds the
    placeholder ``Descline2`` and the requirement shows. ``}`` takes the word at the purchases made so far."""

    place = Place("Tasks")

    shops: TaskShopUpgradeRepo
    tasks: TaskRepo
    known_items: ItemRepo

    def build(self) -> None:
        names = task_names(self.tasks)
        numbers: dict[int, int] = {}
        for one in self.shops.as_list:
            shop = int(one.shop)
            numbers[shop] = number = numbers.get(shop, 0) + 1
            # An unwritten row reads `IDK_YET`, or the word `cost` where the price goes.
            cost = self._cost(one)
            if self.shops.is_placeholder("", one) or cost is None:
                continue
            required = int(one.required_task) if one.requires_task else None
            listed = names.get(shop, [])
            self.add(f"{shop}:{number}", TaskShopListing(
                world=shop, number=number, text=one.shown_text(required is None), fills=self._fills(one), cost=cost,
                bonus_per_purchase=one.bonus_per_level, max_purchases=one.max_level,
                required_task=listed[required] if required is not None and required < len(listed) else None,
                required_tier=one.required_task_count if required is not None else None,
                reward=None if one.reward == NO_REWARD else one.reward, reward_name=self._item_name(one.reward),
                recipes=[ItemId(item) for item in one.recipes] if one.recipes else None))

    @staticmethod
    def _cost(one: TaskShopEntry) -> float | None:
        """The purchase's price in merits; none where the row holds a word in its place."""
        try:
            return number_of(str(one.cost))
        except ValueError:
            return None

    @staticmethod
    def _fills(one: TaskShopEntry) -> list[str]:
        """The words ``}`` takes, one per purchase; none where the text has no ``}``."""
        return spaced_words(one.level_text)[: int(one.max_level or 0)] if "}" in str(one.description_1) else []

    def _item_name(self, reward: str) -> str | None:
        item = self.known_items.get(reward)
        return str(item.display_name) if item is not None else None


def _opened(entry: TaskUnlock | None) -> tuple[str | None, ItemId | int | None, ItemId | None]:
    """What an unlock opens: its kind, what (how many gems, or the item), and the item where it is one."""
    if entry is None:
        return None, None, None
    if entry.item == GEMS:
        return "gems", int(entry.tab), None
    return "item", ItemId(entry.item), ItemId(entry.item)


class TaskUnlockTierRepo(Repository[TaskUnlockTier]):
    """Each unlock tier of each anvil tab of `TaskUnlockRepo`, keyed ``set:tier``: its first two openings."""

    place = Place("Tasks", plumbing=True)

    unlocks: TaskUnlockRepo

    def build(self) -> None:
        for world in self.unlocks.as_list:
            for tier, entries in enumerate(world.tiers, 1):
                first, second = (*entries, None, None)[:2]
                (first_kind, first_one, first_item), (second_kind, second_one, second_item) = _opened(first), _opened(second)
                self.add(f"{world.world}:{tier}", TaskUnlockTier(
                    set=world.world, tier=tier, first_kind=first_kind, first=first_one, second_kind=second_kind,
                    second=second_one, first_item=first_item, second_item=second_item))


class TaskUnlockStepRepo(Repository[TaskUnlockStep]):
    """Each unlock, counted from 1 across every tier of `TaskUnlockRepo`."""

    place = Place("Tasks")

    unlocks: TaskUnlockRepo

    def build(self) -> None:
        total = sum(len(world.tiers) for world in self.unlocks.as_list)
        for unlock in range(1, total + 1):
            self.add(str(unlock), TaskUnlockStep(unlock=unlock))


class TaskUnlockTrophiesRow(TaskUnlockStep):
    """An unlock with the task trophies it needs (``UnlockPtsFORMULA``)."""

    trophies: Numeric | None = None


class TaskUnlockTrophies(Combined[TaskUnlockTrophiesRow]):
    """Each unlock of `TaskUnlockStepRepo` with the task trophies it needs: ``UnlockPtsFORMULA`` at the unlock."""

    primary = TaskUnlockStepRepo
    place = Place("Tasks", plumbing=True)
    joins = (Join(Rule(TASK_RULES, "UnlockPtsFORMULA", over=TaskUnlockStepRepo, args=("unlock",), mode=Mode.AT),
                  drop=("level",), rename={"value": "trophies"}),)


class TaskTrophyRepo(Repository[TaskTrophy]):
    """Each unlock of `TaskUnlockTrophies`, keyed by the unlock, with how many more trophies it needs than the
    unlock before it."""

    place = Place("Tasks", plumbing=True)

    trophies: TaskUnlockTrophies

    def build(self) -> None:
        previous = 0.0
        for one in self.trophies.as_list:
            if one.trophies is None:
                continue
            self.add(str(one.unlock), TaskTrophy(unlock=one.unlock, trophies=one.trophies, step=one.trophies - previous))
            previous = one.trophies


class TaskTabRepo(Repository[TaskTab]):
    """The unlocks each anvil tab from the second on needs (`UNLOCKS_FOR_TABS`), keyed by the tab."""

    place = Place("Tasks", plumbing=True)

    def build(self) -> None:
        for at, need in enumerate(UNLOCKS_FOR_TABS):
            self.add(str(at + 2), TaskTab(tab=at + 2, unlocks=need))
