"""``Module:Gallery/data.json``: The Gallery's slot grades and nametag deposits.

- **Slot grades** (`GallerySlotGradeFacts`): each grade's trophy multiplier and
  the podium level that gives it, where one does.
- **Nametags** (`NametagDepositFacts`): the multiplier by nametags deposited.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.repos.world7.gallery_slot_grade_facts import GallerySlotGradeFacts
from idleonwikibot.repos.world7.nametag_deposit_facts import NametagDepositFacts


def gallery_data(source: Source, version: str) -> DataPage:
    """The slot grades' multipliers and the nametag deposits'."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "grades": [
            {"grade": one.grade, "podium": one.podium_level, "multiplier": one.multiplier}
            for one in source.repo(GallerySlotGradeFacts).as_list
        ],
        "nametags": [
            {"deposited": one.deposited, "multiplier": one.multiplier}
            for one in source.repo(NametagDepositFacts).as_list
        ],
    }
    return DataPage(
        title="Module:Gallery/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Gallery-data.json",
    )
