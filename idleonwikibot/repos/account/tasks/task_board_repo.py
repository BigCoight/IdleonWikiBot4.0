"""The task board's tasks, each a row per tier with the merits it gives, and its daily tasks."""

from __future__ import annotations

import math

from idleonwikibot.facts.account.merit_shops.task_rules import TASK_RULES
from idleonwikibot.models._core.types import Numeric, shipped, spaced_words
from idleonwikibot.models.account.tasks.task import Task
from idleonwikibot.models.account.tasks.task_listing import (
    TaskDaily,
    TaskTier,
)
from idleonwikibot.overrides.constants import pending
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule
from idleonwikibot.repos.account.achievements.achievement_repo import AchievementRepo
from idleonwikibot.repos.account.achievements.achievement_task_facts import ONLY as COUNT
from idleonwikibot.repos.account.achievements.achievement_task_facts import (
    AchievementTaskFacts,
)
from idleonwikibot.repos.account.tasks.task_repo import TaskRepo
from idleonwikibot.repos.items.item_repo import ItemRepo
from idleonwikibot.repos.items.vendors.shop_task_purchase_facts import (
    ShopTaskPurchaseFacts,
)
from idleonwikibot.repos.items.vendors.vendor_price_facts import ONLY, VendorPriceFacts

#: How many of a world's rows are tasks; the rest are its daily tasks.
TASKS_PER_WORLD = pending(8, why="fact: the task board draws a world's first eight rows as its tasks")

#: The level words of a tier with none.
NO_WORD = "Blank420q"


def points(one: Task, world: int, step: int) -> int:
    """The unlock points tier ``step`` (from 0) of a task in world ``world`` (from 0) gives, as the board writes
    them: ``floor(points_base + (world + 1) * step)``."""
    return math.floor(one.points_base + (world + 1) * step)


def by_world(tasks: TaskRepo) -> dict[int, list[Task]]:
    """Each world's rows of ``TaskDescriptions``, in the board's order."""
    out: dict[int, list[Task]] = {}
    for one in tasks.as_list:
        out.setdefault(int(one.group), []).append(one)
    return out


class TaskTierRepo(Repository[TaskTier]):
    """Each tier of each task (the first `TASKS_PER_WORLD` rows of a world), keyed ``world:position:tier``: the
    price of a task counting a shop purchase (`ShopTaskPurchaseFacts`, at `VendorPriceFacts`' multiplier of the
    item's sell price) and the achievements a world's achievement task counts (`AchievementTaskFacts`)."""

    place = Place("Tasks")

    tasks: TaskRepo
    purchases: ShopTaskPurchaseFacts
    prices: VendorPriceFacts
    known_items: ItemRepo
    counting: AchievementTaskFacts
    achievements: AchievementRepo

    def build(self) -> None:
        counts = self._achievement_counts()
        for world, rows in sorted(by_world(self.tasks).items()):
            for position, one in enumerate(rows[:TASKS_PER_WORLD]):
                price, total = self._price(world, position), 0.0
                words = spaced_words(one.level_text)
                thresholds = [value for value in one.thresholds if value is not None]
                for step, threshold in enumerate(thresholds):
                    word = words[step] if step < len(words) and words[step] != NO_WORD else None
                    cost = None if price is None else float(threshold) * price
                    total += cost or 0.0
                    self.add(f"{world}:{position}:{step + 1}", TaskTier(
                        world=world, position=position, name=str(one.name), text=one.shown_description, tier=step + 1,
                        step=step, threshold=threshold, word=word, points=points(one, world, step), tier_cost=cost,
                        total_cost=None if cost is None else total,
                        achievements=counts.get((world, position)) if step == 0 else None))

    def _price(self, world: int, position: int) -> float | None:
        """What a shop asks for the item a task counts: its sell price times the shops' multiplier."""
        bought, rule = self.purchases.by_key.get(f"{world}:{position}"), self.prices.by_key.get(ONLY)
        found = self.known_items.get(bought.item) if bought else None
        if rule is None or found is None or found.specific is None:
            return None
        return rule.multiplier * float(found.specific.sell_price)

    def _achievement_counts(self) -> dict[tuple[int, int], int]:
        """Each achievement task's count of its world's achievements, as the game counts them."""
        rule = self.counting.by_key.get(COUNT)
        counts: dict[tuple[int, int], int] = {}
        if rule is None:
            return counts
        for one in self.achievements.as_list:
            if one.index < rule.counted and shipped(one.name) != rule.skipped:
                key = (one.index // rule.per_world, rule.task)
                counts[key] = counts.get(key, 0) + 1
        return counts


class TaskBoardRow(TaskTier):
    """A tier with the merits it gives (``MeritsGiven``)."""

    merits: Numeric | None = None


class TaskBoard(Combined[TaskBoardRow]):
    """Each tier of `TaskTierRepo` with the merits it gives: ``MeritsGiven`` at the tier from 0."""

    primary = TaskTierRepo
    joins = (Join(Rule(TASK_RULES, "MeritsGiven", over=TaskTierRepo, args=("step",), mode=Mode.AT), drop=("level",),
                  rename={"value": "merits"}),)


class TaskDailyRepo(Repository[TaskDaily]):
    """Each world's daily tasks (its rows from `TASKS_PER_WORLD` on), keyed ``world:position``: one threshold
    each, and the unlock points of its one tier."""

    place = Place("Tasks")

    tasks: TaskRepo

    def build(self) -> None:
        for world, rows in sorted(by_world(self.tasks).items()):
            for position, one in enumerate(rows):
                if position < TASKS_PER_WORLD:
                    continue
                thresholds = [value for value in one.thresholds if value is not None]
                self.add(f"{world}:{position}", TaskDaily(
                    world=world, name=str(one.name), text=one.shown_description,
                    threshold=thresholds[0] if thresholds else None, points=points(one, world, 0)))
