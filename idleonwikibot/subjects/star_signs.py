"""``Module:StarSigns/data.json``: the star signs.

- **Signs** (`StarSignRepo`): each sign in the game's order, with its bonuses and
  its cost in star chart points. The game's placeholders (named ``Fillerz``)
  are left out. Each sign's row in the star chart's interface, and where its
  icon sits on its chart's picture.
- **Charts**: the three tabs of the star chart, the rows each holds, the row
  drawn with the larger cosmos icon, the picture and the icons.
- **Constellations** (`StarChartConstellationRepo`): each constellation in the
  game's order, its map by name, its requirement as the game writes it, the
  players it needs and the star chart points it gives.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki import star_charts
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.item.item_repo import ItemRepo
from idleonwikibot.repos.misc.map_repo import MapRepo
from idleonwikibot.repos.misc.star_chart_constellation_repo import (
    StarChartConstellationRepo,
)
from idleonwikibot.repos.misc.star_sign_repo import StarSignRepo

#: The name the game gives its placeholder signs, with a number after it.
PLACEHOLDER = "Fillerz"
#: The name the game gives its placeholder constellations, with a number after it.
FILLER = "Filler"


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")



def _constellations(source: Source) -> list[dict[str, Any]]:
    maps = {int(one.id): str(one.name).replace("_", " ") for one in source.repo(MapRepo).as_list}
    return [
        {"name": str(one.name), "map": maps.get(int(one.map_index), ""), "requirement": str(one.requirement).replace("_", " "),
         "players": one.players_required, "points": one.star_chart_points}
        for one in source.repo(StarChartConstellationRepo).as_list
        if not str(one.name).startswith(FILLER)
    ]

def _drops(source: Source, sign: Any) -> dict[str, Any]:
    """The sign's Time Candy roll and its kill drop, by the items' names."""
    out: dict[str, Any] = {}
    if sign.candy_hours is not None:
        out["candyHours"] = sign.candy_hours
        out["candy"] = [{"item": _item(source, item), "chance": chance} for item, chance in sign.candy]
    if sign.drop_item is not None:
        out["drop"] = _item(source, sign.drop_item)
        out["dropOneIn"] = sign.drop_one_in
    return out


def _item(source: Source, name: str) -> str:
    found = source.repo(ItemRepo).get(name)
    return said(found.render()) if found is not None else name


def _payload(source: Source) -> dict[str, Any]:
    """The star signs, the charts they sit on, and the constellations."""
    return {
        "signs": [
            {
                "index": one.index,
                "name": said(one.name),
                "bonus": " ".join(said(line) for line in one.bonuses),
                "cost": one.cost,
                "startsUnlocked": one.starts_unlocked,
                **_drops(source, one),
                **_placed(one.interface_row, one.x, one.y),
            }
            for one in source.repo(StarSignRepo).as_list
            if not said(one.name).startswith(PLACEHOLDER)
        ],
        "charts": [
            {
                "chart": chart.name,
                "first": chart.first,
                "last": chart.first + chart.rows - 1,
                "cosmos": chart.first + chart.cosmos,
                "file": f"{chart.name} Star Chart Background.png",
                "width": star_charts.PICTURE[0],
                "height": star_charts.PICTURE[1],
                "icon": chart.icon(chart.first + 1).rsplit("/", 1)[-1],
                "iconWidth": star_charts.ICON[0],
                "iconHeight": star_charts.ICON[1],
                "cosmosIcon": chart.icon(chart.first + chart.cosmos).rsplit("/", 1)[-1],
                "cosmosWidth": chart.cosmos_size[0],
                "cosmosHeight": chart.cosmos_size[1],
            }
            for chart in star_charts.CHARTS
        ],
        "constellations": _constellations(source),
    }


class StarSigns(Subject):
    """The star signs, their charts and the constellations: data-only tables, drawn
    by ``Module:StarSigns`` itself (a chart's signs as {{Starsigns/row}} calls, a
    chart as the game draws it, the constellations' table)."""

    signs = Table("sign_rows", key="name")
    charts = Table("chart_rows", key="chart", notes=False)
    constellations = Table("constellation_rows", key="name")

    def sign_rows(self) -> list[dict[str, Any]]:
        return list(_payload(self.source)["signs"])

    def chart_rows(self) -> list[dict[str, Any]]:
        return list(_payload(self.source)["charts"])

    def constellation_rows(self) -> list[dict[str, Any]]:
        return list(_payload(self.source)["constellations"])


def _placed(row: int | None, x: int, y: int) -> dict[str, int]:
    """A sign's interface row and its icon's top-left on its chart's picture."""
    if row is None:
        return {}
    left, top = star_charts.sign_at(int(x), int(y))
    return {"row": int(row), "x": left, "y": top}
