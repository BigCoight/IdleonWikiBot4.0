"""The task board as its pages list it: each task's tiers, the daily tasks, the merit shops, the unlocks, the
trophies each unlock needs and the unlocks each anvil tab needs."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, ItemId, Numeric


class TaskTier(Model):
    """One tier of a task: its world and place on the board (both from 0), the tier (from 1), its threshold, the
    word its ``}`` takes, and the unlock points it gives."""

    world: Count
    position: Count
    name: str
    text: str
    tier: Count
    #: The tier from 0, as the game's rules take it.
    step: Count
    threshold: Numeric
    word: str | None
    points: Count
    #: A task counting a shop purchase: the tier's price, and the price of every tier to it.
    tier_cost: Numeric | None = None
    total_cost: Numeric | None = None
    #: A world's achievement task, on its first tier: the achievements it can count.
    achievements: Count | None = None

    def render(self) -> str:
        return f"{self.name} tier {self.tier}"


class TaskTierRow(TaskTier):
    """A tier with the merits it gives (``MeritsGiven``)."""

    merits: Numeric | None = None


class TaskDaily(Model):
    """One daily task of a world: its one threshold and the unlock points it gives."""

    world: Count
    name: str
    text: str
    threshold: Numeric | None
    points: Count

    def render(self) -> str:
        return self.name


class TaskShopListing(Model):
    """One merit shop purchase of a world, numbered from 1 in the shop's order: its text, the words its ``}`` takes
    (one per purchase), what each purchase adds, its price in merits, the task it needs with the tier the first
    purchase needs, its reward and the anvil recipes it unlocks."""

    world: Count
    number: Count
    text: str
    fills: list[str]
    bonus_per_purchase: Numeric
    cost: Numeric
    max_purchases: Numeric
    required_task: str | None
    required_tier: Numeric | None
    reward: str | None
    reward_name: str | None
    recipes: list[ItemId] | None

    def render(self) -> str:
        return self.text


class TaskUnlockTier(Model):
    """One unlock tier of an anvil tab (``set``, from 0): the first and second things it opens, each an item
    or gems."""

    set: Count
    tier: Count
    first_kind: str | None
    first: ItemId | Count | None
    second_kind: str | None
    second: ItemId | Count | None
    #: The item each opens, where it opens one.
    first_item: ItemId | None = None
    second_item: ItemId | None = None

    def render(self) -> str:
        return f"set {self.set} tier {self.tier}"


class TaskUnlockStep(Model):
    """One unlock, counted from 1 across every anvil tab's tiers."""

    unlock: Count

    def render(self) -> str:
        return f"unlock {self.unlock}"


class TaskUnlockStepRow(TaskUnlockStep):
    """An unlock with the task trophies it needs (``UnlockPtsFORMULA``)."""

    trophies: Numeric | None = None


class TaskTrophy(Model):
    """The task trophies an unlock needs, and how many more than the unlock before it."""

    unlock: Count
    trophies: Numeric
    step: Numeric

    def render(self) -> str:
        return f"unlock {self.unlock}: {self.trophies}"


class TaskTab(Model):
    """The unlocks an anvil tab (from 2) needs."""

    tab: Count
    unlocks: Count

    def render(self) -> str:
        return f"tab {self.tab}: {self.unlocks}"
