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
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.curves import curve, scaling_curve
from idleonwikibot.core.wiki.data_page import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.core.wiki.source import Source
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


def guilds_data(source: Source, version: str) -> DataPage:
    """The guild bonuses, tasks and Giftbox."""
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
    tasks = [
        {"name": said(one.name), "objective": one.quantity, "gp": one.guild_points,
         "kind": "weekly" if one.guild_points >= WEEKLY_GP else "daily"}
        for one in source.repo(GuildTaskRepo).as_list
        if said(one.name) != FILLER
    ]
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "bonuses": out,
        "tasks": tasks,
        "giftbox": _giftbox(source),
    }
    return DataPage(
        title="Module:Guilds/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Guilds-data.json",
    )
