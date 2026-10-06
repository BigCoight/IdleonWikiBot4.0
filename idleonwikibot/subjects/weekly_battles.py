"""``Module:WeeklyBattles/data.json``: Weekly Battles' tasks and actions.

- **Tasks** (`WeeklyTaskRepo`): each task's text and requirement, in the game's
  order.
- **Actions** (`WeeklyBossActionRepo`): each action, in the game's order, with its
  type (ATTACK, BUFF, MISC) and text.
- **Bosses** (`WeeklyBossRepo`): each boss's name, health, health growth and
  the tasks it requires, by their place in ``tasks`` (from 0).
- **Shop** (`WeeklyBossShopRepo`): each purchase's section (UI or items), name,
  Trophy cost and the game's text; an item purchase names the item it hands
  out where it hands out one.
- **Picks** (`WeeklyShopPickRepo`): for a purchase the week picks (Gold Food,
  Statues), each progress level: the map whose portal reaches it, and every
  item it can be with its chance.
- **Trophies** (`WeeklyTrophiesRepo`): the Trophies each difficulty pays, the
  Equinox clouds' bonuses at 0, and the clouds that add to it.

The tasks, actions, Trophies and shop items are declared tables; the bosses'
boxes and the UI skins' rows stay drawn by ``Module:WeeklyBattles``, which
reads ``bosses`` and ``shop``. The keys the unconverted module reads are
published beside the declared tables until nothing reads them.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field, Noted
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.equinox.equinox_challenge_repo import EquinoxChallengeRepo
from idleonwikibot.repos.misc.map_name_repo import MapNameRepo
from idleonwikibot.repos.weeklyboss.weekly_boss_action_repo import WeeklyBossActionRepo
from idleonwikibot.repos.weeklyboss.weekly_boss_repo import WeeklyBossRepo
from idleonwikibot.repos.weeklyboss.weekly_boss_shop_repo import WeeklyBossShopRepo
from idleonwikibot.repos.weeklyboss.weekly_shop_pick_repo import WeeklyShopPickRepo
from idleonwikibot.repos.weeklyboss.weekly_task_repo import WeeklyTaskRepo
from idleonwikibot.repos.weeklyboss.weekly_trophies_repo import WeeklyTrophiesRepo

#: The text the game gives a shop entry it has none for.
FILLER = "filler"


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def _picks(source: Source) -> dict[str, list[dict[str, Any]]]:
    maps = source.repo(MapNameRepo).as_list
    out: dict[str, list[dict[str, Any]]] = {}
    for one in source.repo(WeeklyShopPickRepo).as_list:
        levels = out.setdefault(one.prefix, [])
        if not levels or levels[-1]["level"] != one.level:
            place = maps[one.map].name if one.map is not None and one.map < len(maps) else None
            levels.append({"level": one.level, "map": said(place) if place is not None else None, "items": []})
        levels[-1]["items"].append({"item": source.item_name(one.item), "chance": one.chance})
    return out


def _trophies(source: Source) -> dict[str, Any] | None:
    found = source.repo(WeeklyTrophiesRepo).by_key.get("trophies")
    if found is None:
        return None
    clouds = source.repo(EquinoxChallengeRepo).as_list
    return {
        "perDifficulty": [found.at(at) for at in range(1, found.difficulties + 1)],
        "clouds": [{"challenge": said(clouds[at].challenge), "reward": said(clouds[at].reward)}
                   for at in found.clouds if at < len(clouds)],
    }


def _tasks(source: Source) -> list[dict[str, Any]]:
    return [
        {"text": said(one.desc), "requirement": said(one.requirement), "level": one.req_for50}
        for one in source.repo(WeeklyTaskRepo).as_list
    ]


def _shop(source: Source) -> list[dict[str, Any]]:
    return [
        {"section": one.section.value, "name": said(one.name), "cost": one.cost,
         "internal": str(one.internal_name),
         # A skin's text is the game's ``filler``: no text.
         "text": None if said(one.description).lower() == FILLER else said(one.description),
         "item": source.item_name(str(one.internal_name)) if one.grants_named_item else None}
        for one in source.repo(WeeklyBossShopRepo).as_list
    ]


def _bosses(source: Source) -> list[dict[str, Any]]:
    return [
        {"name": said(one.name), "health": one.health, "healthMulti": one.health_multiplier,
         "requires": list(one.task_indices)}
        for one in source.repo(WeeklyBossRepo).as_list
    ]


#: The words the wiki gives each action type's table.
CAPTIONS = {"ATTACK": "Attack", "BUFF": "Buff", "MISC": "Misc"}

#: The places each difficulty is headed by.
PLACES = ("1st", "2nd", "3rd")

#: The box listing which item a week's pick can be, by progress, collapsed.
PICKS_BOX = ('<div class="mw-collapsible mw-collapsed"><small>Which type, by progress</small>'
             '<div class="mw-collapsible-content">')


def _place(at: int) -> str:
    return PLACES[at - 1] if at <= len(PLACES) else f"{at}th"


class WeeklyBattles(Subject):
    """Weekly Battles' tasks, actions, Trophies and shop items."""

    tasks = Table(
        "task_rows", key="position", caption="List Of Possible Tasks", collapsed=True,
        columns=[
            col.text("Task", "text", id="task"),
            # { is the task's level, the game's req_for50.
            col.text("Description", "requirement", id="description", fill={"{": col.amount(field="level")}),
        ],
    )
    actions = Table(
        "action_rows", key="position", caption="List Of Possible {type_caption} Actions", filters=["type"],
        columns=[
            # An action's amount: its base times the week's boss POW to its power.
            col.text("Action", "text", id="action", fill={"{": col.plain(field="amount")}),
        ],
    )
    trophies = Table(
        "trophy_rows", key="key", caption="Weekly Bosses", form="table", title=False, style="text-align:center",
        notes=False, footer="cloud_line", footer_form="small",
        columns=[col.spread("pays", heads=lambda rows: [_place(at) for at in range(1, len(rows[0]["pays"]) + 1)]
                            if rows else [], each=col.amount, id="d")],
    )
    items = Table(
        "item_rows", key="name", caption="Item Rewards",
        columns=[
            col.choose("Item", by=Field("item_kind"), id="item", kinds={
                "item": col.item(field="item"),
                "name": col.plain(field="name"),
            }),
            col.amount("Price", "cost", id="price", after="x {{Icons|Trophie|text=Trophies}}"),
            # A note's `also` is a line under the game's text; an item the week
            # picks lists what it can be, by progress.
            col.text("Description", "text", then=[
                col.plain(noted=Noted("also"), before="<br>''", after="''"),
                col.list_of(None, "picks", sep="<br>", before=PICKS_BOX, after="</div></div>", each=col.plain(
                    field="when", then=[
                        col.plain(field="map", bold=True),
                        col.list_of(None, "icons", sep=" ", before=": ", each=col.picture(
                            file="{item}.png", id="icon", size=24, link=Field("item"), params=Field("caption"))),
                    ])),
            ]),
        ],
    )

    def task_rows(self) -> list[dict[str, Any]]:
        return _tasks(self.source)

    def action_rows(self) -> list[dict[str, Any]]:
        out = []
        for one in self.source.repo(WeeklyBossActionRepo).as_list:
            kind = one.action_type.value
            pow_ = "POW" if one.scaling == 1 else f"POW^{float(one.scaling):.10g}"
            out.append({
                "type": kind, "type_caption": CAPTIONS.get(kind, kind), "text": said(one.description),
                "amount": f"{{{float(one.max):.10g} × {pow_}}}" if one.max is not None else None,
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
                "name": one["name"], "item_kind": "item" if one["item"] else "name", "item": one["item"],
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

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:WeeklyBattles`` reads until its tables are drawn from ``_tables``."""
        source = self.source
        return {
            "tasks": _tasks(source),
            "actions": [
                {"type": one.action_type.value, "text": said(one.description), "base": one.max,
                 "power": one.scaling}
                for one in source.repo(WeeklyBossActionRepo).as_list
            ],
            "bosses": _bosses(source),
            "shop": _shop(source),
            "picks": _picks(source),
            "trophies": _trophies(source),
        }
