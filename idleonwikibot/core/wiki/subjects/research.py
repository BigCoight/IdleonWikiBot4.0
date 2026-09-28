"""``Module:Research/data.json``: Research's observations, Posty Notes and shapes.

- **Observations** (`OccurrenceRepo`): name, the Research level and roll each
  needs, and the game's hint to where it is.
- **Posty Notes** (`PostyNoteRepo`): each note's text.
- **Shapes** (`ResearchShapeRepo`): name, the game's text, and the bonus its `}`
  stands for, as 1 plus the bonus in hundredths.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.world5.occurrence_repo import OccurrenceRepo
from idleonwikibot.repos.world7.posty_note_repo import PostyNoteRepo
from idleonwikibot.repos.world7.research_shape_repo import ResearchShapeRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def research_data(source: Source, version: str) -> DataPage:
    """Research's observations, Posty Notes and shapes."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "observations": [
            {"name": said(one.name), "level": one.study_level_requirement,
             "roll": one.roll_requirement, "hint": said(one.description)}
            for _key, one in source.repo(OccurrenceRepo).items()
        ],
        "postyNotes": [
            {"index": one.index, "text": said(one.description)}
            for _key, one in source.repo(PostyNoteRepo).items()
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
