"""``Module:Research/data.json``: Research's observations, Posty Notes and shapes.

- **Observations** (`OccurrenceRepo`, `MapNameRepo`): name, the Research level
  and roll each needs, the game's hint to where it is, and the map it is on.
- **Posty Notes** (`ResearchPostyNoteRepo`): each note's text and, from the game's code,
  the Research level it arrives at.
- **Shapes** (`ResearchShapeRepo`): name, the game's text, and the bonus its
  marks stand for (`{` the bonus, `}` 1 plus the bonus in hundredths).
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.misc.map_name_repo import MapNameRepo
from idleonwikibot.repos.world5.occurrence_repo import OccurrenceRepo
from idleonwikibot.repos.world7.research_posty_note_repo import ResearchPostyNoteRepo
from idleonwikibot.repos.world7.research_shape_repo import ResearchShapeRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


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
    }
    return DataPage(
        title="Module:Research/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Research-data.json",
    )
