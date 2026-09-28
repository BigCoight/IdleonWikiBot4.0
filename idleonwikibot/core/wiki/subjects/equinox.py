"""``Module:Equinox/data.json``: the Equinox's dream upgrades and challenges.

- **Upgrades** (`DreamUpgradeRepo`): each dream upgrade, in the game's order, with
  its text, its highest level before dream clouds raise it, and what a level adds.
- **Challenges** (`DreamChallengeRepo`): every dream cloud challenge, in the
  game's order, with its reward. The game keeps dreams and nightmares in one
  list and draws the challenges from position 36 on in its nightmare font; the
  module splits them there.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.equinox.dream_challenge_repo import DreamChallengeRepo
from idleonwikibot.repos.equinox.dream_upgrade_repo import DreamUpgradeRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def equinox_data(source: Source, version: str) -> DataPage:
    """The Equinox's dream upgrades and challenges."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "upgrades": [
            {
                "name": said(one.name),
                "text": said(one.upgrade),
                "maxLevel": one.base_max_level,
                "perLevel": one.bonus_per_level,
            }
            for one in source.repo(DreamUpgradeRepo).as_list
        ],
        "challenges": [
            {"text": said(one.challenge), "reward": said(one.reward)}
            for one in source.repo(DreamChallengeRepo).as_list
        ],
    }
    return DataPage(
        title="Module:Equinox/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Equinox-data.json",
    )
