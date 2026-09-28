"""``Module:Tasks/data.json``: the task board, world by world.

- **Tasks**: each world's eight tasks, a row per tier: the threshold, the
  unlock points and the merits it gives (`TaskDescriptionRepo`).
- **Daily tasks**: the rows from position 8 on. The board's ninth slot shows
  one of them at a time; each has one tier and gives no merits.
- **Merit shop**: each world's purchases (`TaskShopDescRepo`): the text, the
  words its `}` takes (one per purchase), and the task a purchase needs with
  the tier the first purchase needs (each one after needs one more).
- **Unlocks**: the items and gems each unlock tier opens (`TaskUnlocksRepo`),
  the task trophies each unlock needs, and the unlocks each anvil tab needs.

Every text is the game's own, marks and all; `Module:Tasks` fills them.
"""

from __future__ import annotations

import json
import math
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.item.item_repo import ItemRepo
from idleonwikibot.repos.misc.task_description_repo import TaskDescriptionRepo
from idleonwikibot.repos.misc.task_shop_desc_repo import TaskShopDescRepo
from idleonwikibot.repos.misc.task_unlocks_repo import TaskUnlocksRepo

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
    for one in source.repo(TaskDescriptionRepo).as_list:
        by_world.setdefault(int(one.group), []).append(one)
    worlds = []
    for world, rows in sorted(by_world.items()):
        tasks, dailies = [], []
        for position, one in enumerate(rows):
            words = said(one.tier_words).split("|")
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
                                "points": points(one.first_tier_points, world, tier),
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
                        "points": points(one.first_tier_points, world, 0),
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
    repo = source.repo(TaskShopDescRepo)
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
        words = said(one.fill_words).split("|") if "}" in said(one.description_1) else []
        shops.setdefault(shop, []).append(
            {
                "position": position,
                "text": " ".join(part for part in lines if part),
                "fills": words[: int(one.max_purchases or 0)],
                "bonusPerPurchase": one.bonus_per_purchase,
                "cost": float(one.cost),
                "maxPurchases": one.max_purchases,
                "requiredTask": names[required] if required is not None and required < len(names) else None,
                "requiredTier": one.required_tier if required is not None else None,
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
    for _key, world in source.repo(TaskUnlocksRepo).items():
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


def tasks_data(source: Source, version: str) -> DataPage:
    """The task board's tasks, daily tasks, merit shops and unlocks."""
    worlds = world_tasks(source)
    shops = merit_shops(source, worlds)
    for world in worlds:
        world["shop"] = shops.get(world["world"], [])
    unlock_tiers = unlocks(source)
    total_unlocks = sum(len(world["tiers"]) for world in unlock_tiers)
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "worlds": len(worlds),
            "unlocks": total_unlocks,
        },
        "worlds": worlds,
        "unlocks": unlock_tiers,
        "trophies": [{"unlock": t, "trophies": trophies(t)} for t in range(1, total_unlocks + 1)],
        "tabs": [{"tab": at + 2, "unlocks": need} for at, need in enumerate(UNLOCKS_FOR_TABS)],
    }
    return DataPage(
        title="Module:Tasks/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Tasks-data.json",
    )
