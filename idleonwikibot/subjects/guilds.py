"""``Module:Guilds/data.json``: the guild bonuses.

- **Bonuses** (`GuildBonusRepo`): each bonus in the game's order, with its text,
  its growth (the game's function and two coefficients), highest level, the
  bonus and level it needs first (by name), and its GP cost and increase.
  ``curve`` is its ``{`` as a curve of the level; where the guild screen
  (`GuildBonusScreenRepo`) writes more, ``inverseCurve`` is its ``}`` (a number
  less the value), ``membersCurve`` its ``]`` (the level plus a number), and
  ``screenText`` the text with the screen's second line joined to it.
- **Tasks** (`GuildTaskRepo`): each task's name, objective and the guild points
  it pays, in the game's order. **A weekly task pays 30 GP, a daily one 10**:
  that is how the game's list tells them apart, and ``kind`` says which. The
  list's ``Filler`` rows are no task and are left out.
- **Giftbox** (`GuildGiftboxRepo`): each outcome of opening a Guild Giftbox, in
  the code's order: the item, its type, how many (one figure, or a range), and
  its chance.

The bonuses' summary, the tasks and the Giftbox are declared tables; each
bonus's calculator box stays drawn by ``Module:Guilds``, which reads
``bonuses``. The keys the unconverted module reads are published beside the
declared tables until nothing reads them.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field
from idleonwikibot.core.wiki.curves import curve, scaling_curve
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.item.item_repo import ItemRepo
from idleonwikibot.repos.misc.guild_bonus_repo import GuildBonusRepo
from idleonwikibot.repos.misc.guild_bonus_screen_repo import GuildBonusScreenRepo
from idleonwikibot.repos.world3.guild_giftbox_repo import GuildGiftboxRepo
from idleonwikibot.repos.world3.guild_task_repo import GuildTaskRepo

#: The guild points a weekly task pays; a daily one pays less.
WEEKLY_GP = 30

#: The name the game gives a row of its task list that is no task.
FILLER = "Filler"


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def _giftbox(source: Source) -> list[dict[str, Any]]:
    items = source.repo(ItemRepo).by_key
    out = []
    for one in source.repo(GuildGiftboxRepo).as_list:
        item = items.get(str(one.item))
        specific = item.specific if item is not None else None
        out.append({
            "item": source.item_name(str(one.item)),
            "type": getattr(specific, "type", None),
            "quantity": one.quantity,
            "low": one.quantity_low,
            "high": one.quantity_high,
            "chance": one.chance,
        })
    return out


#: How the game marks a text it cuts and the line that finishes it.
CUT = "..."


def _screen(text: str, scaling: Any, screen: Any) -> dict[str, Any]:
    """A bonus's fills as curves, and its text joined to the screen's second line.

    The two lines are joined with one ``...``, as the screen shows them in turn.
    """
    if scaling is None:
        return {}
    out: dict[str, Any] = {}
    drawn = scaling_curve(scaling.func, scaling.x1, scaling.x2)
    if drawn is not None:
        out["curve"] = drawn
    if screen is None:
        return out
    if screen.inverse_of is not None and scaling.func == "decay":
        out["inverseCurve"] = curve("decay", x1=-scaling.x1, x2=scaling.x2, base=float(screen.inverse_of))
    if screen.members_from is not None:
        out["membersCurve"] = curve("add", per=1, base=float(screen.members_from))
    if screen.continued:
        out["screenText"] = f"{text.removesuffix(CUT).rstrip()}{CUT} {screen.continued.removeprefix(CUT).lstrip()}"
    return out


def _bonuses(source: Source) -> list[dict[str, Any]]:
    bonuses = source.repo(GuildBonusRepo).as_list
    names = [said(one.name) for one in bonuses]
    screens = source.repo(GuildBonusScreenRepo)
    out: list[dict[str, Any]] = []
    for index, one in enumerate(bonuses):
        scaling = one.scaling
        out.append(
            {
                "name": said(one.name),
                "text": said(one.bonus),
                "x1": scaling.x1 if scaling is not None else None,
                "x2": scaling.x2 if scaling is not None else None,
                "form": scaling.func if scaling is not None else None,
                "maxLevel": one.max_level,
                # A bonus needing level 0 of another needs nothing.
                "needs": names[one.req_index]
                if one.req_level > 0 and one.req_index < len(names)
                else None,
                "needsLevel": one.req_level,
                "baseCost": one.gp_base_cost,
                "costIncrease": one.gp_increase,
                **_screen(said(one.bonus), scaling, screens.get(str(index))),
            }
        )
    return out


def _tasks(source: Source) -> list[dict[str, Any]]:
    return [
        {"name": said(one.name), "objective": one.quantity, "gp": one.guild_points,
         "kind": "weekly" if one.guild_points >= WEEKLY_GP else "daily"}
        for one in source.repo(GuildTaskRepo).as_list
        if said(one.name) != FILLER
    ]


class Guilds(Subject):
    """The guild bonuses, tasks and Giftbox."""

    # Every guild bonus in the game's order. The effect is the text the screen
    # shows, its second line joined where it cuts the first; { is the bonus, }
    # the number the screen takes it from, ] the members it allows, each by level.
    summary = Table(
        "bonus_rows", key="name", caption="Guild Bonuses", sortable=True, collapsible=True,
        columns=[
            col.picture("Icon", file="{name}.png", id="icon", size=50, align="center"),
            col.plain("Bonus", "name", align="center"),
            col.amount("MaxLvl", "max_level", id="max", align="center"),
            col.text("Effect", "effect_text", id="effect", fill={
                "{": col.per_level(field="curve"),
                "}": col.per_level(field="inverse_curve"),
                "]": col.per_level(field="members_curve"),
            }),
            col.plain("Req", "needs", empty="None", align="center",
                      then=[col.number(field="needs_level", format="%.10g", before=", Level ")]),
        ],
    )
    # A kind's tasks (kind=daily or weekly): the guild points each pays, and the
    # wiki's notes and rotation.
    tasks = Table(
        "task_rows", key="name", filters=["kind"], style="width:75%;", sortable=True, collapsible=True,
        columns=[
            col.plain('style="width:10%"|Task', "name", id="task"),
            col.amount('style="width:5%"|Objective', "objective"),
            col.amount('style="width:5%"|GP', "gp"),
            col.note('style="width:20%"|Notes', id="notes"),
            col.note('style="width:5%"|Rotates', id="rotates"),
        ],
    )
    # What a Guild Giftbox rolls, in the code's order.
    giftbox = Table(
        "giftbox_rows", key="position", caption="Guild Giftboxes", sortable=True, collapsible=True,
        columns=[
            col.plain("Item Type", "type"),
            col.item("Name", "item"),
            col.choose("Quantity", by=Field("quantity_kind"), id="quantity", kinds={
                "one": col.amount(field="quantity", after="&times;"),
                "range": col.amount(field="low", then=[col.amount(field="high", before="~", after="&times;")]),
            }),
            col.chance("Chance", "chance"),
            col.note("Notes"),
        ],
    )

    def bonus_rows(self) -> list[dict[str, Any]]:
        return [
            {"name": one["name"], "max_level": one["maxLevel"], "effect_text": one.get("screenText") or one["text"],
             "curve": one.get("curve"), "inverse_curve": one.get("inverseCurve"),
             "members_curve": one.get("membersCurve"), "needs": one["needs"],
             "needs_level": one["needsLevel"] if one["needs"] else None}
            for one in _bonuses(self.source)
        ]

    def task_rows(self) -> list[dict[str, Any]]:
        return _tasks(self.source)

    def giftbox_rows(self) -> list[dict[str, Any]]:
        return [one | {"quantity_kind": "one" if one["quantity"] else "range"} for one in _giftbox(self.source)]

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:Guilds`` reads until its tables are drawn from ``_tables``."""
        return {"bonuses": _bonuses(self.source), "tasks": _tasks(self.source), "giftbox": _giftbox(self.source)}
