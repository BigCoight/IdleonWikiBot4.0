"""``Module:Tasks/data.json``: the task board, world by world.

- **Tasks**: each world's eight tasks, a row per tier: the threshold, the
  unlock points and the merits it gives (`TaskRepo`).
- **Daily tasks**: the rows from position 8 on. The board's ninth slot shows
  one of them at a time; each has one tier and gives no merits.
- **Merit shop**: each world's purchases (`TaskShopUpgradeRepo`): the text, the
  words its `}` takes (one per purchase), and the task a purchase needs with
  the tier the first purchase needs (each one after needs one more).
- **Unlocks**: the items and gems each unlock tier opens (`TaskUnlockRepo`),
  the task trophies each unlock needs, and the unlocks each anvil tab needs.

Every text is the game's own, marks and all; the tables fill them. The keys
the unconverted ``Module:Tasks`` reads are published beside the declared
tables until nothing reads them.
"""

from __future__ import annotations

import math
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Notes, Subject, Table
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.item.item_repo import ItemRepo
from idleonwikibot.repos.item.shop_task_purchase_facts import ShopTaskPurchaseFacts
from idleonwikibot.repos.item.vendor_price_facts import ONLY, VendorPriceFacts
from idleonwikibot.repos.misc.achievement_repo import AchievementRepo
from idleonwikibot.repos.misc.achievement_task_facts import ONLY as COUNT
from idleonwikibot.repos.misc.achievement_task_facts import AchievementTaskFacts
from idleonwikibot.repos.misc.task_repo import TaskRepo
from idleonwikibot.repos.misc.task_shop_upgrade_repo import TaskShopUpgradeRepo
from idleonwikibot.repos.misc.task_unlock_repo import TaskUnlockRepo

#: How many of a world's rows are tasks; the rest are its daily tasks.
TASKS_PER_WORLD = 8

#: The item id a gem reward carries in `TaskUnlocks`. On such a row the
#: second field holds how many gems rather than an anvil tab.
GEMS = "PremiumGem"

#: The unlocks each anvil tab from the second on needs: the task board's own
#: list (`_GenINFO[20]` of `ActorEvents_312`, `7 22 60 90 106 119 999 999`).
#: The board reads the first six; `999` is a sentinel and is not published.
UNLOCKS_FOR_TABS = (7, 22, 60, 90, 106, 119)


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def merits(tier: int) -> int:
    """The merits a task's tier *k* (from 0) gives: the game's `MeritsGiven`."""
    return 1 + tier // 5


def points(first_tier_points: float, world: int, tier: int) -> int:
    """The unlock points tier *k* (from 0) of a task in world *w* (from 0) gives."""
    return math.floor(first_tier_points + (world + 1) * tier)


def trophies(unlock: int) -> int:
    """The task trophies unlock *t* (from 1) needs: the game's `UnlockPtsFORMULA`."""
    return (
        9 * unlock
        + 2 * max(0, unlock - 5)
        + 7 * max(0, unlock - 12)
        + 11 * max(0, unlock - 20)
        + 1
    )


def world_tasks(source: Source) -> list[dict[str, Any]]:
    """Each world's tasks and daily tasks, in the order the board lists them."""
    by_world: dict[int, list[Any]] = {}
    for one in source.repo(TaskRepo).as_list:
        by_world.setdefault(int(one.group), []).append(one)
    worlds = []
    for world, rows in sorted(by_world.items()):
        tasks, dailies = [], []
        for position, one in enumerate(rows):
            words = said(one.level_text).split("|")
            thresholds = [value for value in one.thresholds if value is not None]
            if position < TASKS_PER_WORLD:
                tasks.append(
                    {
                        "position": position,
                        "name": said(one.name),
                        "text": said(one.description),
                        "tiers": [
                            {
                                "tier": tier + 1,
                                "threshold": threshold,
                                "word": words[tier] if tier < len(words) and words[tier] != "Blank420q" else None,
                                "points": points(one.points_base, world, tier),
                                "merits": merits(tier),
                            }
                            for tier, threshold in enumerate(thresholds)
                        ],
                    }
                )
            else:
                dailies.append(
                    {
                        "position": position,
                        "name": said(one.name),
                        "text": said(one.description),
                        "threshold": thresholds[0] if thresholds else None,
                        "points": points(one.points_base, world, 0),
                    }
                )
        worlds.append({"world": world, "tasks": tasks, "dailies": dailies})
    return worlds


def reward_name(source: Source, reward: str) -> str | None:
    """A merit shop reward's item name, where the reward is an item."""
    item = source.repo(ItemRepo).get(reward)
    return said(item.display_name) if item is not None else None


def merit_shops(source: Source, worlds: list[dict[str, Any]]) -> dict[int, list[dict[str, Any]]]:
    """Each world's merit shop in the order the shop lists it, unwritten rows left out."""
    repo = source.repo(TaskShopUpgradeRepo)
    task_names = {world["world"]: [task["name"] for task in world["tasks"]] for world in worlds}
    shops: dict[int, list[dict[str, Any]]] = {}
    positions: dict[int, int] = {}
    for one in repo.as_list:
        shop = int(one.shop)
        position = positions.get(shop, 0)
        positions[shop] = position + 1
        # An unwritten row reads `IDK_YET`, or the word `cost` where the price goes.
        if repo.is_placeholder("", one) or not str(one.cost).replace(".", "", 1).isdigit():
            continue
        required = int(one.required_task) if one.requires_task else None
        names = task_names.get(shop, [])
        # The shop draws the second line only where no task is needed; on the
        # others it holds the placeholder `Descline2` and the requirement shows.
        lines = [said(one.description_1)] + ([said(one.description_2)] if required is None else [])
        # `}` takes the word at the purchases made so far: one per purchase.
        words = said(one.level_text).split("|") if "}" in said(one.description_1) else []
        shops.setdefault(shop, []).append(
            {
                "position": position,
                "text": " ".join(part for part in lines if part),
                "fills": words[: int(one.max_level or 0)],
                "bonusPerPurchase": one.bonus_per_level,
                "cost": float(one.cost),
                "maxPurchases": one.max_level,
                "requiredTask": names[required] if required is not None and required < len(names) else None,
                "requiredTier": one.required_task_count if required is not None else None,
                # The picture the shop draws: the reward's own (an item's, by its
                # name) or the game's picture of that id.
                "reward": None if str(one.reward) == "Blank" else str(one.reward),
                "rewardName": reward_name(source, str(one.reward)),
                # The anvil recipe each purchase unlocks, in purchase order.
                "recipes": [source.item_name(item) for item in one.recipes] if one.recipes else None,
            }
        )
    return shops


def unlocks(source: Source) -> list[dict[str, Any]]:
    """Each world's unlock tiers: the items, or gems, each tier opens."""
    out = []
    for _key, world in source.repo(TaskUnlockRepo).items():
        tiers = []
        for tier, entries in enumerate(world.tiers):
            opened: list[dict[str, Any]] = []
            for entry in entries:
                if entry.item == GEMS:
                    opened.append({"gems": entry.tab})
                else:
                    opened.append({"item": source.item_name(entry.item)})
            tiers.append({"tier": tier + 1, "opens": opened})
        out.append({"world": int(world.world), "tiers": tiers})
    return out


#: The Tasks page of each world, by the game's world number. Its merit picture
#: is "<name> Merit.png", and its notes name it.
WORLDS = ("Blunder Hills", "Yum Yum Desert", "Frostbite Tundra", "Hyperion Nebula", "Smolderin' Plateau",
          "Spirited Valley", "Shimmerfin Deep")

#: The wiki's file of each picture the merit shop draws, by the game's picture
#: id (TaskShopDesc column 10). An item's own picture is its name's.
SHOP_FILES = {
    "TaskSa1": "Blunder Hills Merit Shop 1", "TaskSa2": "Blunder Hills Merit Shop 2",
    "TaskSa3": "Desert Merit Shop 3", "TaskSa4": "Desert Merit Shop 5",
    "TaskSb1": "Desert Merit Shop 4", "TaskSb2": "Desert Merit Shop 2", "TaskSb3": "Desert Merit Shop 1",
    "TaskSb4": "Blunder Hills Merit Shop 5", "TaskSb5": "Blunder Hills Merit Shop 3",
    "TaskSbb1": "Blunder Hills Merit Shop 4", "TaskSbb2": "Desert Merit Shop 8",
    "TaskSbd1": "Hyperion Merit Shop 2", "TaskSbd2": "Hyperion Merit Shop 1", "TaskSbd3": "Hyperion Merit Shop 5",
    "TaskSbd4": "Hyperion Merit Shop 3", "TaskSbd5": "Hyperion Merit Shop 4", "TaskSbd6": "Hyperion Merit Shop 6",
    "TaskSc1": "Frostbite Merit Shop 1", "TaskSc2": "Frostbite Merit Shop 2", "TaskSc3": "Frostbite Merit Shop 3",
    "TaskSc4": "Frostbite Merit Shop 5", "TaskSc5": "Frostbite Merit Shop 4", "TaskSc6": "Frostbite Merit Shop 6",
    "TaskSe1": "Smoulderin Merit Shop 2", "TaskSe2": "Smoulderin Merit Shop 3", "TaskSe3": "Smoulderin Merit Shop 5",
    "TaskSe4": "Smoulderin Merit Shop 4", "TaskSe5": "Smoulderin Merit Shop 7",
    "TaskSz1": "Spirited Merit Shop 2", "TaskSz2": "Spirited Merit Shop 3", "TaskSz3": "Spirited Merit Shop 4",
    "TaskSz4": "Spirited Merit Shop 5",
    "Tasksy1": "Shimmerfin Merit Shop 1", "Tasksy2": "Shimmerfin Merit Shop 2", "Tasksy3": "Shimmerfin Merit Shop 3",
    "Tasksy4": "Shimmerfin Merit Shop 4", "Tasksy5": "Shimmerfin Merit Shop 5",
}

#: A note is named by the world's page, the task (or ``Merit Shop``) and the
#: tier (1 for a daily task, the purchase's place in the shop).
NOTES = Notes(page="Data:Tasks Notes", template="TasksNote", keys=("world_name", "list", "row"))


def _merit(world: int) -> str:
    return f"[[File:{WORLDS[world]} Merit.png|20px|link=]] "


class Tasks(Subject):
    """The task board: each task's tiers, the daily tasks, the merit shops and the unlocks."""

    # One task's tiers: world= and position= choose it. The game's text: { is the
    # tier's threshold, } its word; the game's own words are linked, no fill.
    task = Table("task_rows", key="tier", filters=("world", "position"), notes=NOTES)
    # A world's daily tasks: world= chooses it; each has one tier and no merits.
    dailies = Table("daily_rows", key="name", filters=("world",), notes=NOTES)
    # A world's merit shop: world= chooses it. A purchase's { is its bonus at the
    # purchases made (the level box), } the word for each purchase, all listed;
    # the task it needs is its own small line, in place of the text's second.
    shop = Table(
        "shop_rows",
        key="number",
        filters=("world",),
        notes=NOTES,
        files={"image_file": lambda row: f"{row['image']}.png" if row["image"] else None},
    )
    # One anvil tab's unlocks: set= chooses it. A tier opens an item or gems.
    unlocks = Table(
        "unlock_rows",
        key="tier",
        filters=("set",),
        notes=False,
        files={"first_item_file": lambda row: f"{row['first']}.png" if row["first_kind"] == "item" else None,
               "second_item_file": lambda row: f"{row['second']}.png" if row["second_kind"] == "item" else None},
    )
    trophies = Table("trophy_rows", key="unlock", notes=False)
    tabs = Table("tab_rows", key="tab", notes=False)

    def _worlds(self) -> list[dict[str, Any]]:
        worlds = world_tasks(self.source)
        shops = merit_shops(self.source, worlds)
        for world in worlds:
            world["shop"] = shops.get(world["world"], [])
        return worlds

    def task_rows(self) -> list[dict[str, Any]]:
        rows = self._task_rows()
        # A task counting a shop purchase: each tier's price, and the price of every tier to it.
        bought = {key: self._buy_price(one.item) for key, one in self.source.repo(ShopTaskPurchaseFacts).items()}
        totals: dict[tuple[int, int], float] = {}
        for row in rows:
            price = bought.get(f"{row['world']}:{row['position']}")
            if price is None:
                continue
            key = (row["world"], row["position"])
            row["tier_cost"] = float(row["threshold"]) * price
            totals[key] = totals.get(key, 0.0) + row["tier_cost"]
            row["total_cost"] = totals[key]
        # A world's achievement task: the achievements it can count.
        counts = self._achievement_counts()
        for row in rows:
            # Once a task: on its first tier.
            if (row["world"], row["position"]) in counts and row["tier"] == 1:
                row["achievements"] = counts[(row["world"], row["position"])]
        return rows

    def _achievement_counts(self) -> dict[tuple[int, int], int]:
        """Each achievement task's count of its world's achievements, as the game counts them (`AchievementTaskFacts`)."""
        rule = self.source.repo(AchievementTaskFacts).by_key.get(COUNT)
        if rule is None:
            return {}
        skipped = rule.skipped.replace("_", " ")
        counts: dict[tuple[int, int], int] = {}
        for one in self.source.repo(AchievementRepo).as_list:
            if one.index < rule.counted and str(one.name).replace("_", " ") != skipped:
                key = (one.index // rule.per_world, rule.task)
                counts[key] = counts.get(key, 0) + 1
        return counts

    def _buy_price(self, item: str) -> float | None:
        """What a shop asks for an item: its sell price times the shops' multiplier (`VendorPriceFacts`)."""
        rule = self.source.repo(VendorPriceFacts).by_key.get(ONLY)
        found = self.source.repo(ItemRepo).get(item)
        sell = getattr(found.specific, "sell_price", None) if found and found.specific else None
        return None if rule is None or sell is None else rule.multiplier * float(sell)

    def _task_rows(self) -> list[dict[str, Any]]:
        return [
            {"world": world["world"], "position": task["position"], "name": task["name"], "tier": tier["tier"],
             "tier_shown": str(tier["tier"]), "text": task["text"], "threshold": tier["threshold"],
             "word": tier["word"], "points": tier["points"], "merits": tier["merits"],
             "merit_before": "<br>" + _merit(world["world"]),
             "world_name": WORLDS[world["world"]], "list": task["name"], "row": tier["tier"]}
            for world in world_tasks(self.source) for task in world["tasks"] for tier in task["tiers"]
        ]

    def daily_rows(self) -> list[dict[str, Any]]:
        return [
            {"world": world["world"], "name": daily["name"], "text": daily["text"], "threshold": daily["threshold"],
             "points": daily["points"], "world_name": WORLDS[world["world"]], "list": daily["name"], "row": 1}
            for world in world_tasks(self.source) for daily in world["dailies"]
        ]

    def shop_rows(self) -> list[dict[str, Any]]:
        out = []
        for world in self._worlds():
            for one in world["shop"]:
                needs = one["requiredTask"]
                out.append({
                    "world": world["world"], "number": one["position"] + 1,
                    "image": one["rewardName"] or (SHOP_FILES.get(one["reward"]) if one["reward"] else None),
                    "text": one["text"], "fills": " / ".join(one["fills"]),
                    "per": {"kind": "add", "per": one["bonusPerPurchase"]},
                    "required_tier": one["requiredTier"] if needs else None,
                    "needs_before": f"<br><small>''Requires [[#{needs}|{needs}]] tier " if needs else None,
                    "cost": one["cost"], "merit": _merit(world["world"]), "max_purchases": one["maxPurchases"],
                    "world_name": WORLDS[world["world"]], "list": "Merit Shop", "row": one["position"] + 1,
                    "recipes": one["recipes"],
                })
        return out

    def unlock_rows(self) -> list[dict[str, Any]]:
        out = []
        for world in unlocks(self.source):
            for tier in world["tiers"]:
                row: dict[str, Any] = {"set": world["world"], "tier": tier["tier"], "tier_shown": str(tier["tier"])}
                for side, opened in zip(("first", "second"), tier["opens"] + [None, None], strict=False):
                    kind = None if opened is None else ("gems" if "gems" in opened else "item")
                    row[f"{side}_kind"] = kind
                    row[side] = None if opened is None else opened.get("gems", opened.get("item"))
                out.append(row)
        return out

    def trophy_rows(self) -> list[dict[str, Any]]:
        total = sum(len(world["tiers"]) for world in unlocks(self.source))
        out, previous = [], 0
        for unlock in range(1, total + 1):
            out.append({"unlock": unlock, "trophies": trophies(unlock), "step": trophies(unlock) - previous})
            previous = trophies(unlock)
        return out

    def tab_rows(self) -> list[dict[str, Any]]:
        return [{"tab": at + 2, "unlocks": need} for at, need in enumerate(UNLOCKS_FOR_TABS)]
