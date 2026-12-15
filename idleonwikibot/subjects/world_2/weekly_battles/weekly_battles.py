"""``Module:WeeklyBattles/data.json``: Weekly Battles' tasks and actions.

- **Tasks** (`WeeklyTaskRepo`): each task's text and requirement, in the game's
  order; a task counting digits gives the smallest count it accepts (`least`).
- **Actions** (`WeeklyBossActionRepo`): each action, in the game's order, with its
  type (ATTACK, BUFF, MISC) and text.
- **Bosses** (`WeeklyBossRepo`): each boss's name, health, health growth and
  the tasks it requires, by their place in ``tasks`` (from 0).
- **Shop** (`WeeklyBossShopRepo`): each purchase's section (UI or items), name,
  Trophy cost and the game's text; an item purchase names the item it hands
  out where it hands out one; a talent book row names its talent, linked to the
  talent's card on its first tab's page, with the book's picture.
- **Picks** (`WeeklyShopPickFacts`): for a purchase the week picks (Gold Food,
  Statues), each progress level: the map whose portal reaches it, and every
  item it can be with its chance.
- **Trophies** (`WeeklyTrophiesFacts`): the Trophies each difficulty pays, the
  Equinox clouds' bonuses at 0, and the clouds that add to it.

The tasks, actions, Trophies and shop items are declared tables; the bosses'
boxes and the UI skins' rows stay drawn by ``Module:WeeklyBattles``, which
reads ``bosses`` and ``shop``, published beside the declared tables.
"""

from __future__ import annotations

from typing import Any, TypedDict

from idleonwikibot.core.wiki.asset_files import item_picture
from idleonwikibot.core.wiki.numbers import figure
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.core.wiki.table_heads import numbered_heads
from idleonwikibot.models._core.types import Numeric, spaced
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.general.maps.map_name_repo import MapNameRepo
from idleonwikibot.repos.world_2.weekly_battles.weekly_battle_rules import (
    WeeklyBattleRules,
)
from idleonwikibot.repos.world_2.weekly_battles.weekly_boss_action_repo import (
    WeeklyBossActionRepo,
)
from idleonwikibot.repos.world_2.weekly_battles.weekly_boss_repo import WeeklyBossRepo
from idleonwikibot.repos.world_2.weekly_battles.weekly_boss_shop_repo import (
    WeeklyBossShopRepo,
)
from idleonwikibot.repos.world_2.weekly_battles.weekly_digit_tasks_facts import (
    WeeklyDigitTasksFacts,
)
from idleonwikibot.repos.world_2.weekly_battles.weekly_shop_pick_facts import (
    WeeklyShopPickFacts,
)
from idleonwikibot.repos.world_2.weekly_battles.weekly_task_repo import WeeklyTaskRepo
from idleonwikibot.repos.world_2.weekly_battles.weekly_trophies_facts import (
    WeeklyTrophiesFacts,
)
from idleonwikibot.repos.world_3.equinox.equinox_clouds.equinox_challenge_repo import (
    EquinoxChallengeRepo,
)

#: The text the game gives a shop entry it has none for.
FILLER = "filler"

def _picks(source: Source) -> dict[str, list[dict[str, Any]]]:
    maps = source.repo(MapNameRepo).as_list
    out: dict[str, list[dict[str, Any]]] = {}
    for one in source.repo(WeeklyShopPickFacts).as_list:
        levels = out.setdefault(one.prefix, [])
        if not levels or levels[-1]["level"] != one.level:
            place = maps[one.map].name if one.map is not None and one.map < len(maps) else None
            levels.append({"level": one.level, "map": spaced(place) if place is not None else None, "items": []})
        levels[-1]["items"].append({"item": source.item_name(one.item), "chance": one.chance})
    return out


def _trophies(source: Source) -> dict[str, Any] | None:
    found = source.repo(WeeklyBattleRules).only(WeeklyTrophiesFacts)
    if found is None:
        return None
    clouds = source.repo(EquinoxChallengeRepo).as_list
    return {
        "perDifficulty": [found.at(at) for at in range(1, found.difficulties + 1)],
        "clouds": [{"challenge": spaced(clouds[at].challenge), "reward": spaced(clouds[at].reward)}
                   for at in found.clouds if at < len(clouds)],
    }


def _tasks(source: Source) -> list[dict[str, Any]]:
    """Each task; a task counting digits (`WEEKLY_DIGIT_TASKS`) carries ``least``, the smallest
    count the game reads as its digits."""
    digits = source.repo(WeeklyBattleRules).only(WeeklyDigitTasksFacts)
    counted = set(digits.tasks) if digits is not None else set()
    return [
        {"text": spaced(one.desc), "requirement": spaced(one.requirement), "level": one.req_for50,
         "least": digits.least(int(one.req_for50)) if digits is not None and at in counted else None}
        for at, one in enumerate(source.repo(WeeklyTaskRepo).as_list)
    ]


class _ShopRow(TypedDict):
    """One purchase as the shop and the item rows publish it."""

    section: str
    name: str
    cost: Numeric
    internal: str
    text: str | None
    item: str | None
    talent: str | None
    talent_link: str | None
    book_file: str | None


def _shop(source: Source) -> list[_ShopRow]:
    return [
        {"section": one.section.value, "name": spaced(one.name), "cost": one.cost,
         "internal": str(one.internal_name),
         # A skin's text is the game's ``filler``: no text.
         "text": None if spaced(one.description).lower() == FILLER else spaced(one.description),
         "item": source.item_name(str(one.internal_name)) if one.grants_named_item else None,
         # A talent book's talent and its card; none on another row.
         "talent": source.talent_at(one.book_talent) or None, "talent_link": source.talent_link(one.book_talent) or None,
         "book_file": source.talent_at(one.book_talent) and item_picture(one.internal_name) or None}
        for one in source.repo(WeeklyBossShopRepo).as_list
    ]


def _bosses(source: Source) -> list[dict[str, Any]]:
    return [
        {"name": spaced(one.name), "health": one.health, "healthMulti": one.health_multiplier,
         "requires": list(one.task_indices)}
        for one in source.repo(WeeklyBossRepo).as_list
    ]


#: The words the wiki gives each action type's table.
CAPTIONS = {"ATTACK": "Attack", "BUFF": "Buff", "MISC": "Misc"}

#: The places each difficulty is headed by.
PLACES = ("1st", "2nd", "3rd")


def _place(at: int) -> str:
    return PLACES[at - 1] if at <= len(PLACES) else f"{at}th"


class WeeklyBattles(Subject):
    """Weekly Battles' tasks, actions, Trophies and shop items."""

    place = Place("Weekly Battles")

    tasks = Table("task_rows", key="position")
    actions = Table("action_rows", key="position", filters=("type",))
    trophies = Table(
        "trophy_rows",
        key="key",
        notes=False,
        values={"d_heads": numbered_heads("pays", named=_place), "footer": "cloud_line"},
    )
    items = Table("item_rows", key="name")
    bosses = Table("boss_list", key="name", notes=False)
    shop = Table("shop_list", key="name", notes=False)

    def task_rows(self) -> list[dict[str, Any]]:
        return _tasks(self.source)

    def action_rows(self) -> list[dict[str, Any]]:
        out = []
        for one in self.source.repo(WeeklyBossActionRepo).as_list:
            kind = one.action_type.value
            pow_ = "POW" if one.scaling == 1 else f"POW^{figure(float(one.scaling))}"
            out.append({
                "type": kind, "type_caption": CAPTIONS.get(kind, kind), "text": spaced(one.description),
                "amount": f"{{{figure(float(one.max))} × {pow_}}}" if one.max is not None else None,
            })
        return out

    def trophy_rows(self) -> list[dict[str, Any]]:
        found = _trophies(self.source)
        return [{"key": 1, "pays": found["perDifficulty"]}] if found else []

    def cloud_line(self, _rows: object) -> str | None:
        """The Equinox clouds that add to every payment."""
        found = _trophies(self.source)
        if not found or not found["clouds"]:
            return None
        clouds = "; ".join(f"''{one['challenge']}''" for one in found["clouds"])
        return f"Each of these Equinox clouds adds {found['clouds'][0]['reward'].lower()}: {clouds}."

    def item_rows(self) -> list[dict[str, Any]]:
        picks = _picks(self.source)
        out = []
        for one in _shop(self.source):
            if one["section"] != "Items":
                continue
            levels = picks.get(one["internal"], [])
            first = levels[1]["map"] if len(levels) > 1 else None
            out.append({
                "name": one["name"], "item_kind": "talent" if one["talent"] else "item" if one["item"] else "name",
                "item": one["item"], "talent": one["talent"], "talent_link": one["talent_link"],
                "book_file": one["book_file"],
                "cost": one["cost"], "text": one["text"],
                "picks": [
                    {"when": "From " if level["map"] else ("Before " if first else "At first"),
                     "map": level["map"] or first,
                     "icons": [{"icon_file": f"{each['item']}.png", "item": each["item"],
                                "caption": f"{each['item']} ({each['chance'] * 100:.3g}%)"}
                               for each in level["items"]]}
                    for level in levels
                ] or None,
            })
        return out

    def boss_list(self) -> list[dict[str, Any]]:
        """The bosses `Module:WeeklyBattles`'s boss boxes read."""
        return _bosses(self.source)

    def shop_list(self) -> list[dict[str, Any]]:
        """The shop rows `Module:WeeklyBattles`'s UI rows read."""
        return [dict(one) for one in _shop(self.source)]
