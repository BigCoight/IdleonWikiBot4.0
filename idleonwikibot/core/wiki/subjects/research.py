"""``Module:Research/data.json``: Research's observations, Posty Notes and shapes.

- **Observations** (`OccurrenceRepo`, `MapNameRepo`): name, the Research level
  and roll each needs, the game's hint to where it is, and the map it is on.
- **Posty Notes** (`ResearchPostyNoteRepo`): each note's text and, from the game's code,
  the Research level it arrives at.
- **Shapes** (`ResearchShapeRepo`): name, the game's text, and the bonus its
  marks stand for (`{` the bonus, `}` 1 plus the bonus in hundredths).
- **The Grid** (`ResearchGridBonusRepo`, `ResearchGridFillsRepo`): the grid's
  width and rows, and every named square by its number (column
  ``square % width``, row ``square // width``), its max
  level, its value per level, and its text with the game's marks filled per
  level (see :func:`grid_text`), with lines saying what the text leaves out:
  the Legend Talents a Fever square raises, and the sentence a companion
  changes.
- **Lenses** (`ResearchMagnifierRepo`, `ResearchLensFillRepo`): each lens's name
  and text, and ``fill``, the figure the screen writes for its ``{`` where it
  has one (the Kaleidoscope's, with other systems' shares held at none).
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import (
    JSON_MODEL,
    NOTICE,
    DataPage,
    per_level,
    without_phrases,
)
from idleonwikibot.models.types import GameText
from idleonwikibot.models.world7.research_grid_bonus import ResearchGridBonus
from idleonwikibot.models.world7.research_grid_fills import ResearchGridFills
from idleonwikibot.repos.misc.companion_repo import CompanionRepo
from idleonwikibot.repos.misc.map_name_repo import MapNameRepo
from idleonwikibot.repos.world5.occurrence_repo import OccurrenceRepo
from idleonwikibot.repos.world7.legend_talent_repo import LegendTalentRepo
from idleonwikibot.repos.world7.research_grid_bonus_repo import ResearchGridBonusRepo
from idleonwikibot.repos.world7.research_grid_fills_repo import (
    ONLY,
    ResearchGridFillsRepo,
)
from idleonwikibot.repos.world7.research_lens_fill_repo import ResearchLensFillRepo
from idleonwikibot.repos.world7.research_magnifier_repo import ResearchMagnifierRepo
from idleonwikibot.repos.world7.research_posty_note_repo import ResearchPostyNoteRepo
from idleonwikibot.repos.world7.research_shape_repo import ResearchShapeRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


#: What the grid screen fills from a save: cut to the end of the line.
GRID_SAVED = ("Total Bonus", "Total Boost", "Total Reduction")

#: A square the game has not filled in: its name is this placeholder.
UNUSED_SQUARE = "Name"


def grid_text(square: ResearchGridBonus, fills: ResearchGridFills) -> str:
    """A square's text with its marks filled per level, as the grid screen fills them.

    ``{`` is the value per level, ``}`` one plus it in hundredths, ``|`` the
    level, ``$`` the square's own number per level where the game has one, and
    ``<`` the sentence drawn without the companion. A phrase reporting a save's
    total is cut.

    Raises:
        ValueError: If a ``$`` is left that the game fills from no level.
    """
    number = int(square.square)
    value = float(square.bonus_per_level)
    # The game's braces are set aside first, so a fill's own braces are never
    # read as marks.
    text = without_phrases(said(square.bonus), GRID_SAVED).replace("{", "\0").replace("}", "\1")
    if "$" in text:
        scale = fills.dollar_scales.get(str(number))
        if scale is None:
            raise ValueError(f"grid square {number} fills $ from no level")
        text = text.replace("$", per_level(scale))
    if number == fills.arctis.square:
        text = text.replace("<", fills.arctis.other)
    return (text.replace("|", per_level(1)).replace("\0", per_level(value))
            .replace("\1", per_level(value / 100, 1)))


def grid(source: Source) -> dict[str, Any]:
    """The grid's shape and every named square, with its filled text and what it
    leaves out. Empty on a build extracted before the grid's fills were read."""
    found = source.repo(ResearchGridFillsRepo).by_key.get(ONLY)
    if found is None:
        return {}
    talents = source.repo(LegendTalentRepo).as_list
    companions = source.repo(CompanionRepo).as_list
    rows: list[dict[str, Any]] = []
    for _key, one in source.repo(ResearchGridBonusRepo).items():
        if said(one.name) == UNUSED_SQUARE:
            continue
        number = int(one.square)
        explain = []
        raised = found.legend_talents.get(str(number))
        if raised:
            explain.append("Talents raised: " + ", ".join(said(talents[at].name) for at in raised) + ".")
        if number == found.arctis.square:
            companion = companions[found.arctis.companion].display_name
            explain.append(f"With {companion} owned: {found.arctis.owned}")
        rows.append({
            "square": number, "name": said(one.name), "maxLevel": int(float(one.max_level)),
            "perLevel": one.bonus_per_level, "text": grid_text(one, found),
            **({"explain": explain} if explain else {}),
        })
    return {"width": found.width, "rows": found.size // found.width, "squares": rows}


def _lenses(source: Source) -> list[dict[str, Any]]:
    """Every lens's name and text, with the figure for its ``{`` where the screen fills one."""
    fills = source.repo(ResearchLensFillRepo)
    out = []
    for one in source.repo(ResearchMagnifierRepo).as_list:
        fill = fills.get(str(one.index))
        out.append({"name": said(one.name), "text": said(one.description),
                    **({"fill": fill.value} if fill is not None else {})})
    return out


def research_data(source: Source, version: str) -> DataPage:
    """Research's observations, Posty Notes and shapes."""
    maps = source.repo(MapNameRepo).as_list
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "observations": [
            {"name": said(one.name), "level": one.study_level_requirement,
             "roll": one.roll_requirement, "hint": said(one.description),
             "found": said(maps[int(one.found_on_map)].name) if int(one.found_on_map) < len(maps) else None}
            for _key, one in source.repo(OccurrenceRepo).items()
        ],
        "postyNotes": [
            {"index": one.index, "text": said(one.description), "level": one.research_level}
            for _key, one in source.repo(ResearchPostyNoteRepo).items()
        ],
        "shapes": [
            {"name": said(one.name), "text": said(one.description), "bonus": one.bonus}
            for _key, one in source.repo(ResearchShapeRepo).items()
        ],
        "grid": grid(source),
        "lenses": _lenses(source),
    }
    return DataPage(
        title="Module:Research/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Research-data.json",
    )
