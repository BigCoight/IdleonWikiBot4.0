"""``Module:LegendTalents/data.json``: the Legend Talents.

`LegendTalentRepo` holds the forty talents, listed here in the order the Legend
Talents screen shows them: name, the most levels, the bonus per level its
text's `{` stands for (``curve``), and the game's text, marks and all; its
``$`` as the screen fills it (`LegendTalentFillRepo`): ``dollarCurve`` from
the talent's level, ``dollarReadsSave`` from the player. ``raisedBy`` is the Research Grid square
that raises a talent's most levels (`ResearchGridFillsFacts.legend_talents`):
its label as the Research page writes it (column letter, row counted from the
bottom: ``L6``), its name and its own most levels. The talent's Max LV rises
by the square's level (the square's text writes it ``|``), so ``extra``, the
most it adds, is the square's most levels. ``anchor`` is the square's place on
the Research page: `Module:Research` draws the named squares in square order
and `Module:GameTable` anchors the n-th as ``research-grid-<n>``.
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.research import UNUSED_SQUARE
from idleonwikibot.core.wiki.subjects.shared import (
    JSON_MODEL,
    NOTICE,
    DataPage,
    curve,
    fitted_curve,
)
from idleonwikibot.facts.world7.research_grid_fills import RESEARCH_GRID_FILLS
from idleonwikibot.models.types import GameText
from idleonwikibot.models.world7.legend_talent_fill import LegendTalentFill
from idleonwikibot.repos.published import published
from idleonwikibot.repos.world7.legend_talent_fill_repo import LegendTalentFillRepo
from idleonwikibot.repos.world7.legend_talent_repo import LegendTalentRepo
from idleonwikibot.repos.world7.research_grid_bonus_repo import ResearchGridBonusRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def _dollar(fill: LegendTalentFill | None) -> dict[str, Any]:
    """A talent's ``$`` as its row publishes it."""
    if fill is None:
        return {}
    drawn = fitted_curve(fill.curve)
    return {"dollarCurve": drawn} if drawn is not None else {"dollarReadsSave": True}


#: The Research Grid's column letters, as its page labels a square.
COLUMNS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

#: The anchor of the Research page's grid board (`Module:Research`'s ``id``).
GRID_ANCHOR = "research-grid"


def _raised_by(source: Source) -> dict[int, dict[str, Any]]:
    """Each talent a Research Grid square raises, by the talent's place in the game's list."""
    grid = source.repo(published(RESEARCH_GRID_FILLS)).row()
    if grid is None:
        return {}
    squares = {int(one.square): one for one in source.repo(ResearchGridBonusRepo).as_list}
    drawn = sorted(number for number, one in squares.items() if said(one.name) != UNUSED_SQUARE)
    rows = grid.size // grid.width
    out: dict[int, dict[str, Any]] = {}
    for key, talents in grid.legend_talents.items():
        square = squares.get(int(key))
        if square is None:
            continue
        number = int(key)
        most = int(float(square.max_level))
        raised = {"square": f"{COLUMNS[number % grid.width]}{rows - number // grid.width}", "name": said(square.name),
                  "perLevel": 1, "maxLevel": most, "extra": most,
                  "anchor": f"{GRID_ANCHOR}-{drawn.index(number) + 1}"}
        for at in talents:
            out[int(at)] = raised
    return out


def legend_talents_data(source: Source, version: str) -> DataPage:
    """The Legend Talents."""
    talents = source.repo(LegendTalentRepo)
    fills = {int(one.index): one for one in source.repo(LegendTalentFillRepo).as_list}
    raised = _raised_by(source)
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        # In the screen's order (Spelunky[26]); index is the talent's place in the game's list.
        "talents": sorted(
            (
                {"index": index, "position": one.position, "name": said(one.name), "maxLevel": one.max_level,
                 "perLevel": one.bonus_value, "text": said(one.description),
                 **({"curve": curve("add", per=float(one.bonus_value))} if one.bonus_value is not None else {}),
                 **_dollar(fills.get(index)),
                 **({"raisedBy": raised[index]} if index in raised else {})}
                for index, one in enumerate(talents.as_list)
                if talents.by_key.get(str(one.name)) is one
            ),
            key=lambda row: (row["position"] is None, row["position"] or 0),
        ),
    }
    return DataPage(
        title="Module:LegendTalents/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="LegendTalents-data.json",
    )
