"""``Module:LegendTalents/data.json``: the Legend Talents.

`LegendTalentRepo` holds the forty talents, listed here in the order the Legend
Talents screen shows them: name, the most levels, the bonus per level its
text's `{` stands for (``curve``), and the game's text, marks and all; its
``$`` as the screen fills it (`LegendTalentFillRepo`): ``dollarCurve`` from
the talent's level, ``dollarReadsSave`` from the player. ``raisedBy`` is the Research Grid square
that raises a talent's most levels (`ResearchGridFillsRepo.legend_talents`):
its label as the Research page writes it (column letter, row counted from the
bottom: ``L6``), its name and its own most levels. The talent's Max LV rises
by the square's level (the square's text writes it ``|``), so ``extra``, the
most it adds, is the square's most levels. ``anchor`` is the square's place on
the Research page: `Module:Research` draws the named squares in square order
and `Module:GameTable` anchors the n-th as ``research-grid-<n>``.

The table draws each talent's picture, name, the game's text with the wiki's
links put in and, for a raised talent, the square that raises it, and its
most levels with the square's extra on hover. The keys the unconverted
``Module:LegendTalents`` reads (talents) are published beside the declared
table until nothing reads them.
"""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field
from idleonwikibot.core.wiki.curves import curve, fitted_curve
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.types import GameText
from idleonwikibot.models.world7.legend_talent_fill import LegendTalentFill
from idleonwikibot.repos.world7.legend_talent_fill_repo import LegendTalentFillRepo
from idleonwikibot.repos.world7.legend_talent_repo import LegendTalentRepo
from idleonwikibot.repos.world7.research_grid_bonus_repo import ResearchGridBonusRepo
from idleonwikibot.repos.world7.research_grid_fills_repo import (
    ONLY,
    ResearchGridFillsRepo,
)
from idleonwikibot.subjects.research import UNUSED_SQUARE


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
    grid = source.repo(ResearchGridFillsRepo).by_key.get(ONLY)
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


def _talents(source: Source) -> list[dict[str, Any]]:
    """The talents in the screen's order (Spelunky[26]); index is the talent's place in the game's list."""
    talents = source.repo(LegendTalentRepo)
    fills = {int(one.index): one for one in source.repo(LegendTalentFillRepo).as_list}
    raised = _raised_by(source)
    return sorted(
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
    )


def _figure(value: float) -> str:
    return f"{value:.10g}"


#: The clauses reporting the player's own figure, left out of a talent whose ``$`` reads the save.
SAVED = (r" for a total bonus speed of \$x", r"\s*You currently get \$ daily guaranteed\.")


class LegendTalents(Subject):
    """The Legend Talents."""

    talents = Table(
        "talent_rows", key="name", caption="Legend Talents",
        columns=[
            # Pictures are numbered by the talent's place on the screen.
            col.picture("Image", file="Legend Talent {number}.png", id="image"),
            col.plain("Name", "name"),
            # { is the bonus, } the bonus as a multiplier, $ what the screen fills
            # from the talent's level; the wiki's links put in. A raised talent's
            # line names the Research Grid square that raises it.
            col.text("Description", "text", id="description", autolink=True, fill={
                "{": col.per_level(field="curve"),
                "}": col.per_level(field="curve", form="multi"),
                "$": col.per_level(field="dollar_curve"),
            }, under=[col.link(field="raised_square", to=Field("raised_link"), before="Max Level increased by ")]),
            col.amount("MaxLV", "max_level", id="max", then=[
                col.tooltip(field="raised_extra", hover=Field("raised_hover"), to=Field("raised_link"), before=" "),
            ]),
        ],
    )

    def talent_rows(self) -> list[dict[str, Any]]:
        out = []
        for at, one in enumerate(_talents(self.source)):
            text = one["text"]
            # A clause or sentence reporting the player's own figure is left out; a $
            # read from the player inside a sentence that states the bonus stays, as X.
            if one.get("dollarReadsSave"):
                for clause in SAVED:
                    text = re.sub(clause, "", text)
            raised = one.get("raisedBy")
            row = {
                "number": (one["position"] if one["position"] is not None else at) + 1,
                "name": one["name"], "text": text, "max_level": one["maxLevel"],
                "curve": one.get("curve"), "dollar_curve": one.get("dollarCurve"),
                "raised_square": None, "raised_link": None, "raised_extra": None, "raised_hover": None,
            }
            if raised:
                row |= {
                    "raised_square": f"Research Grid {raised['square']}",
                    "raised_link": f"Research#{raised['anchor']}",
                    "raised_extra": f"(+{_figure(raised['extra'])})",
                    "raised_hover": (f"Up to +{_figure(raised['extra'])} from Research Grid {raised['square']} "
                                     f"({raised['name']}, +{_figure(raised['perLevel'])} per level, max level "
                                     f"{_figure(raised['maxLevel'])})"),
                }
            out.append(row)
        return out

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:LegendTalents`` reads until its table is drawn from ``_tables``."""
        return {"talents": _talents(self.source)}
