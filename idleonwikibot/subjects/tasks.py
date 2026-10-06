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

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field
from idleonwikibot.core.wiki.part import Part
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Notes, Subject, Table
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.item.item_repo import ItemRepo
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

UNLOCK_POINTS = "[[File:Unlockpoint.png|20px|link=]] "


def _merit(world: int) -> str:
    return f"[[File:{WORLDS[world]} Merit.png|20px|link=]] "


def _rewards(merits: bool = True) -> Part:
    """Unlock points, and the world's merits under them where the tier gives any."""
    then = [col.amount(field="merits", whole=True, before=Field("merit_before"))] if merits else []
    return col.amount('style="width:10%;"|Rewards', "points", id="rewards", whole=True, before=UNLOCK_POINTS,
                      align="center", then=then)


def _opened(side: str) -> Part:
    """What an unlock tier opens: an item, its picture and its page, or gems."""
    return col.choose(f"Unlock {1 if side == 'first' else 2}", by=Field(f"{side}_kind"), id=side, kinds={
        "item": col.picture(file=lambda row: f"{row[side]}.png" if row[f"{side}_kind"] == "item" else None,
                            size=50, name=side, name_link=True, id=f"{side}_item"),
        "gems": col.amount(field=side, whole=True, before="[[File:Gem.png|50px|link=]] "),
    })


class Tasks(Subject):
    """The task board: each task's tiers, the daily tasks, the merit shops and the unlocks."""

    # One task's tiers: world= and position= choose it. The game's text: { is the
    # tier's threshold, } its word; the game's own words are linked, no fill.
    task = Table(
        "task_rows", key="tier", caption="{name}", caption_anchor=True, title=False, notes=NOTES,
        filters=("world", "position"), class_name="wikitable sortable mw-collapsible", style="width:100%",
        columns=[
            col.plain('style="width:10%;"|#', "tier_shown", id="tier", align="center"),
            col.text('style="width:40%;"|Description', "text", align="center", autolink="before",
                     fill={"{": col.amount(field="threshold", whole=True), "}": col.plain(field="word")}),
            _rewards(),
            col.note('style="width:40%;"|Notes', id="note", align="center"),
        ],
    )
    # A world's daily tasks: world= chooses it; each has one tier and no merits.
    dailies = Table(
        "daily_rows", key="name", caption="Daily Tasks", caption_anchor=True, title="name", notes=NOTES,
        filters=("world",), class_name="wikitable sortable mw-collapsible", style="width:100%",
        columns=[
            col.plain('style="width:10%;"|Name', "name", align="center"),
            col.text('style="width:40%;"|Description', "text", align="center", autolink="before",
                     fill={"{": col.amount(field="threshold", whole=True)}),
            _rewards(merits=False),
            col.note('style="width:40%;"|Notes', id="note", align="center"),
        ],
    )
    # A world's merit shop: world= chooses it. A purchase's { is its bonus at the
    # purchases made (the level box), } the word for each purchase, all listed;
    # the task it needs is its own small line, in place of the text's second.
    shop = Table(
        "shop_rows", key="number", caption="Merit Shop", caption_anchor=True, title=False, notes=NOTES,
        filters=("world",), max_level="max_purchases", class_name="wikitable sortable mw-collapsible",
        columns=[
            col.picture('style="width:15%"|Img', file=lambda row: f"{row['image']}.png" if row["image"] else None,
                        size=50, id="image", align="center"),
            col.text("Description", "text", align="center", autolink=True,
                     fill={"}": col.plain(field="fills"), "{": col.per_level(field="per")},
                     then=[col.amount(field="required_tier", whole=True, before=Field("needs_before"),
                                      after=", one more for each purchase''</small>")]),
            col.amount("Cost", "cost", whole=True, before=Field("merit"), align="center"),
            col.amount("Tiers", "max_purchases", id="tiers", whole=True, align="center"),
            col.note("Notes", id="note"),
        ],
    )
    # One anvil tab's unlocks: set= chooses it. A tier opens an item or gems.
    unlocks = Table(
        "unlock_rows", key="tier", caption="Unlockables", caption_anchor=True, filters=("set",), notes=False,
        class_name="wikitable sortable mw-collapsible",
        columns=[col.plain('style="width:15%"|Number', "tier_shown", id="number", align="center"),
                 _opened("first"), _opened("second")],
    )
    trophies = Table(
        "trophy_rows", key="unlock", caption="Task Trophies Required for Unlocks", notes=False,
        columns=[col.plain("Unlock", "unlock"), col.amount("Task Trophies Required", "trophies", whole=True),
                 col.amount("From Previous", "step", whole=True)],
    )
    tabs = Table(
        "tab_rows", key="tab", caption="Unlocks Required for Tabs", notes=False,
        columns=[col.plain("Tab", "tab"), col.amount("Unlocks Required", "unlocks", whole=True)],
    )

    def _worlds(self) -> list[dict[str, Any]]:
        worlds = world_tasks(self.source)
        shops = merit_shops(self.source, worlds)
        for world in worlds:
            world["shop"] = shops.get(world["world"], [])
        return worlds

    def task_rows(self) -> list[dict[str, Any]]:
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

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:Tasks`` reads until its tables are drawn from ``_tables``."""
        unlock_tiers = unlocks(self.source)
        total = sum(len(world["tiers"]) for world in unlock_tiers)
        return {
            "worlds": self._worlds(),
            "unlocks": unlock_tiers,
            "trophies": [{"unlock": t, "trophies": trophies(t)} for t in range(1, total + 1)],
            "tabs": [{"tab": at + 2, "unlocks": need} for at, need in enumerate(UNLOCKS_FOR_TABS)],
        }
