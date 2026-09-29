"""``Module:BonusBallot/data.json``: the Bonus Ballot's bonuses.

- **Bonuses** (`BallotBonusRepo`): each bonus the ballot can offer, with its text
  and value. The game offers the categories its server names; its own defaults
  are 1 to 4, and entry 0 (a copy of entry 1) is left out.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.misc.ballot_bonus_repo import BallotBonusRepo

#: The first entry the ballot offers.
FIRST_OFFERED = 1


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def bonus_ballot_data(source: Source, version: str) -> DataPage:
    """The Bonus Ballot's bonuses."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "bonuses": [
            {"index": one.index, "text": said(one.description), "value": one.bonus}
            for one in source.repo(BallotBonusRepo).as_list
            if one.index >= FIRST_OFFERED
        ],
    }
    return DataPage(
        title="Module:BonusBallot/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="BonusBallot-data.json",
    )
