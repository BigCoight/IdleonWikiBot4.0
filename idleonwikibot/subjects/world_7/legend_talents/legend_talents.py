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

The table draws each talent's picture, name, the game's text with the wiki's
links put in and, for a raised talent, the square that raises it, and its
most levels with the square's extra on hover. ``skills_note`` names the skills a Skill EXP
multiplier leaves out without its text saying so. ``raised_by`` lists every source
of the talent's extra levels (the square, the Menagerie unlock) for the line under
its text.
"""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.core.wiki.curves import curve, fitted_curve
from idleonwikibot.core.wiki.effect_notes import noted
from idleonwikibot.core.wiki.numbers import figure
from idleonwikibot.core.wiki.skill_exp_notes import missed_skills_note
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.world_7.legend_talents.legend_talent_fill import (
    LegendTalentFill,
)
from idleonwikibot.models.world_7.research.research_grid_fills import ResearchGridFills
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.general.skills.skill_exp_multiplier_repo import (
    SkillExpMultiplierRepo,
)
from idleonwikibot.repos.world_7.legend_talents.legend_talent_fill_repo import (
    LegendTalentFillRepo,
)
from idleonwikibot.repos.world_7.legend_talents.legend_talent_repo import LegendTalentRepo
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_unlock_repo import (
    MenagerieUnlockRepo,
)
from idleonwikibot.repos.world_7.research.research_grid_bonus_repo import (
    ResearchGridBonusRepo,
)
from idleonwikibot.repos.world_7.research.research_grid_fills_facts import (
    ResearchGridFillsFacts,
)
from idleonwikibot.subjects.world_7.research import UNUSED_SQUARE


def _dollar(fill: LegendTalentFill | None) -> dict[str, Any]:
    """A talent's ``$`` as its row publishes it."""
    if fill is None:
        return {}
    drawn = fitted_curve(fill.curve)
    return noted({"dollarCurve": drawn} if drawn is not None else {"dollarReadsSave": True}, fill)



#: The Research Grid's column letters, as its page labels a square.
COLUMNS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

#: The anchor of the Research page's grid board (`Module:Research`'s ``id``).
GRID_ANCHOR = "research-grid"


def _raised_by(source: Source, grid: ResearchGridFills | None) -> dict[int, dict[str, Any]]:
    """Each talent a Research Grid square raises, by the talent's place in the game's list."""
    if grid is None:
        return {}
    squares = {int(one.square): one for one in source.repo(ResearchGridBonusRepo).as_list}
    drawn = sorted(number for number, one in squares.items() if spaced(one.name) != UNUSED_SQUARE)
    rows = grid.size // grid.width
    out: dict[int, dict[str, Any]] = {}
    for key, talents in grid.legend_talents.items():
        square = squares.get(int(key))
        if square is None:
            continue
        number = int(key)
        most = int(float(square.max_level))
        raised = {"square": f"{COLUMNS[number % grid.width]}{rows - number // grid.width}", "name": spaced(square.name),
                  "perLevel": 1, "maxLevel": most, "extra": most,
                  "anchor": f"{GRID_ANCHOR}-{drawn.index(number) + 1}"}
        for at in talents:
            out[int(at)] = raised
    return out


#: Where the Luminous Menagerie article lists its unlocks.
MENAGERIE_UNLOCKS = "Luminous Menagerie#Unlocks"


def _menagerie_unlocks(source: Source) -> dict[int, str]:
    """Each Menagerie unlock's text, by its place in the game's order, as the wiki words it."""
    return {int(one.position): spaced(one.text).strip() for one in source.repo(MenagerieUnlockRepo).as_list}


def _menagerie_extra(source: Source, grid: ResearchGridFills | None) -> tuple[dict[int, int], str]:
    """The Max LV each talent gains from the Menagerie, and the unlock's text."""
    given = grid.menagerie_legend_talents if grid is not None else None
    if given is None:
        return {}, ""
    return {int(at): given.levels for at in given.talents}, _menagerie_unlocks(source).get(given.unlock, "")


def _talents(source: Source) -> list[dict[str, Any]]:
    """The talents in the screen's order (Spelunky[26]); index is the talent's place in the game's list."""
    talents = source.repo(LegendTalentRepo)
    fills = {int(one.index): one for one in source.repo(LegendTalentFillRepo).as_list}
    grid = source.repo(ResearchGridFillsFacts).row()
    raised = _raised_by(source, grid)
    extra, extra_text = _menagerie_extra(source, grid)
    unlocks = _menagerie_unlocks(source)
    return sorted(
        (
            {"index": index, "position": one.position, "name": spaced(one.name), "maxLevel": one.max_level,
             "perLevel": one.bonus_value, "text": spaced(one.description),
             **({"curve": curve("add", per=float(one.bonus_value))} if one.bonus_value is not None else {}),
             **_dollar(fills.get(index)),
             **({"raisedBy": raised[index]} if index in raised else {}),
             **({"menagerieExtra": extra[index], "menagerieExtraText": extra_text} if index in extra else {}),
             **({"unlockedBy": unlocks.get(int(one.menagerie_unlock), "")} if one.menagerie_unlock is not None else {})}
            for index, one in enumerate(talents.as_list)
            if talents.by_key.get(str(one.name)) is one
        ),
        key=lambda row: (row["position"] is None, row["position"] or 0),
    )


#: The clauses reporting the player's own figure, left out of a talent whose ``$`` reads the save.
SAVED = (r" for a total bonus speed of \$x", r"\s*You currently get \$ daily guaranteed\.")


class LegendTalents(Subject):
    """The Legend Talents."""

    place = Place("Legend Talents")

    talents = Table("talent_rows", key="name", files={"image_file": "Legend Talent {number}.png"})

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
                "name": (name := spaced(one["name"])), "text": text, "max_level": one["maxLevel"],
                "curve": one.get("curve"), "dollar_curve": one.get("dollarCurve"), "dollar_note": one.get("dollarNote"),
                "skills_note": missed_skills_note(
                    self.source.repo(SkillExpMultiplierRepo).multiplier(LegendTalentRepo, name)),
                "raised_link": None, "raised_extra": None, "raised_hover": None,
                "unlocked_by": one.get("unlockedBy") or None,
                "unlocked_link": MENAGERIE_UNLOCKS if one.get("unlockedBy") else None,
            }
            if raised:
                row |= {
                    "raised_by": [{"name": f"Research Grid {raised['square']}", "link": f"Research#{raised['anchor']}"}],
                    "raised_link": f"Research#{raised['anchor']}",
                    "raised_extra": f"(+{figure(raised['extra'])})",
                    "raised_hover": (f"Up to +{figure(raised['extra'])} from Research Grid {raised['square']} "
                                     f"({raised['name']}, +{figure(raised['perLevel'])} per level, max level "
                                     f"{figure(raised['maxLevel'])})"),
                }
            bonus = one.get("menagerieExtra")
            if bonus:
                # The Max LV a Menagerie unlock adds is shown as the Research Grid's is.
                lines = f"+{figure(bonus)} from the Luminous Menagerie unlock ({one['menagerieExtraText']})"
                if raised:
                    total = raised["extra"] + bonus
                    row["raised_extra"] = f"(+{figure(total)})"
                    row["raised_hover"] = f"{row['raised_hover']}; {lines}"
                else:
                    row |= {"raised_link": MENAGERIE_UNLOCKS,
                            "raised_extra": f"(+{figure(bonus)})", "raised_hover": f"Up to {lines}"}
                row["raised_by"] = [*row.get("raised_by", []), {"name": "the Luminous Menagerie", "link": MENAGERIE_UNLOCKS}]
            out.append(row)
        return out
