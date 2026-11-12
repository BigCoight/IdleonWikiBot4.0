"""``Module:Tasks/data.json``: the task board, world by world.

- **Tasks** (`TaskBoard`): each world's eight tasks, a row per tier: the threshold, the unlock points and the
  merits it gives; a task counting a shop purchase, each tier's price and the price to it; a world's
  achievement task, the achievements it counts.
- **Daily tasks** (`TaskDailyRepo`): the rows from position 8 on. The board's ninth slot shows one of them at
  a time; each has one tier and gives no merits.
- **Merit shop** (`TaskShopListingRepo`): each world's purchases: the text, the words its ``}`` takes (one per
  purchase), and the task a purchase needs with the tier the first purchase needs (each one after needs one
  more).
- **Unlocks** (`TaskUnlockTierRepo`): the items and gems each unlock tier opens; the task trophies each unlock
  needs (`TaskTrophyRepo`) and the unlocks each anvil tab needs (`TaskTabRepo`).

Every text is the game's own, marks and all; the tables fill them.
"""

from __future__ import annotations

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.curves import PerLevel, curve
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Notes
from idleonwikibot.core.wiki.task_words import (
    item_file,
    label,
    merit_icon,
    merit_line,
    png,
    requirement_line,
    shop_picture,
)
from idleonwikibot.core.wiki.world_titles import world_title
from idleonwikibot.repos.account.tasks import index as tasks
from idleonwikibot.repos.account.tasks.task_board_repo import TaskBoardRow

#: A note is named by the world's page, the task (or ``Merit Shop``) and the tier (1 for a daily task, the
#: purchase's place in the shop).
NOTES = Notes(page="Data:Tasks Notes", template="TasksNote", keys=("world_name", "list", "row"))

#: The ``list`` a merit shop purchase's note is filed under.
MERIT_SHOP = "Merit Shop"

#: The wiki's own art for the merit shop pictures whose wiki file is not the game sprite's bytes, by the game's
#: picture id (``TaskShopDesc`` column 10).
WIKI_ART = {
    "TaskSz1": "Spirited Merit Shop 2", "TaskSz2": "Spirited Merit Shop 3", "TaskSz3": "Spirited Merit Shop 4",
    "TaskSz4": "Spirited Merit Shop 5",
}


class TierShown(d.Shown[TaskBoardRow]):
    """A tier's label, the world's merit icon its merits follow, and the note's keys."""

    tier_shown: str
    merit_before: str
    world_name: str
    list: str
    row: int

    @classmethod
    def of(cls, one: TaskBoardRow, source: Source, **given: object) -> TierShown:
        return super().of(one, source, tier_shown=label(one.tier), merit_before=merit_line(one.world),
                          world_name=world_title(one.world + 1), list=one.name, row=one.tier)


class DailyShown(d.Shown[tasks.TaskDaily]):
    """A daily task's note keys: its world's page, its name, and its one tier."""

    world_name: str
    list: str
    row: int

    @classmethod
    def of(cls, one: tasks.TaskDaily, source: Source, **given: object) -> DailyShown:
        return super().of(one, source, world_name=world_title(one.world + 1), list=one.name, row=1)


class ShopShown(d.Shown[tasks.TaskShopListing]):
    """A purchase's picture, its words joined, what each purchase adds as a curve, the line naming the task it
    needs, the world's merit icon, and the note's keys."""

    image: str | None
    image_file: str | None
    fills: str
    per: PerLevel
    needs_before: str | None
    merit: str
    world_name: str
    list: str
    row: int

    @classmethod
    def of(cls, one: tasks.TaskShopListing, source: Source, **given: object) -> ShopShown:
        image = shop_picture(one.reward_name, one.reward, WIKI_ART)
        return super().of(one, source, image=image, image_file=png(image), fills=" / ".join(one.fills),
                          per=curve("add", per=one.bonus_per_purchase), needs_before=requirement_line(one.required_task),
                          merit=merit_icon(one.world), world_name=world_title(one.world + 1), list=MERIT_SHOP,
                          row=one.number)


class UnlockShown(d.Shown[tasks.TaskUnlockTier]):
    """A tier's label, and the picture of each item it opens."""

    tier_shown: str
    first_item_file: str | None
    second_item_file: str | None

    @classmethod
    def of(cls, one: tasks.TaskUnlockTier, source: Source, **given: object) -> UnlockShown:
        return super().of(one, source, tier_shown=label(one.tier),
                          first_item_file=item_file(source.item_name, one.first_item),
                          second_item_file=item_file(source.item_name, one.second_item))


class Tasks(d.Subject):
    """The task board: each task's tiers, the daily tasks, the merit shops and the unlocks."""

    place = d.Place("Tasks")

    # One task's tiers: world= and position= choose it. The game's text: { is the tier's threshold, } its word;
    # the game's own words are linked, no fill.
    task = d.Table(tasks.TaskBoard, key="tier", row=TierShown, filters=("world", "position"), notes=NOTES,
                   hidden=("step",), names={"tier_shown": "tier_shown", "merit_before": "merit_before",
                                            "world_name": "world_name", "tier_cost": "tier_cost",
                                            "total_cost": "total_cost"})
    # A world's daily tasks: world= chooses it; each has one tier and no merits.
    dailies = d.Table(tasks.TaskDailyRepo, key="name", row=DailyShown, filters=("world",), notes=NOTES,
                      names={"world_name": "world_name"})
    # A world's merit shop: world= chooses it. A purchase's { is its bonus at the purchases made (the level box),
    # } the word for each purchase, all listed; the task it needs is its own small line, in place of the text's
    # second.
    shop = d.Table(tasks.TaskShopListingRepo, key="number", row=ShopShown, filters=("world",), notes=NOTES,
                   pictures=("image_file",), hidden=("bonus_per_purchase", "required_task", "reward", "reward_name"),
                   names={"image_file": "image_file", "max_purchases": "max_purchases", "needs_before": "needs_before",
                          "required_tier": "required_tier", "world_name": "world_name"})
    # One anvil tab's unlocks: set= chooses it. A tier opens an item or gems.
    unlocks = d.Table(tasks.TaskUnlockTierRepo, key="tier", row=UnlockShown, filters=("set",), notes=False,
                      pictures=("first_item_file", "second_item_file"), hidden=("first_item", "second_item"),
                      names={"tier_shown": "tier_shown", "first_kind": "first_kind", "second_kind": "second_kind",
                             "first_item_file": "first_item_file", "second_item_file": "second_item_file"})
    trophies = d.Table(tasks.TaskTrophyRepo, key="unlock", notes=False)
    tabs = d.Table(tasks.TaskTabRepo, key="tab", notes=False)
