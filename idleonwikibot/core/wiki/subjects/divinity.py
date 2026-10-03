"""``Module:Divinity/data.json``: Divinity's offering costs and meditation styles.

- **Offerings** (`DivinityOfferingCostRepo`): per divines pleased, each
  offering's odds and its cost, from the game's ``OfferingCost``.
- **Styles** (`DivinityStyleRepo`): each style's name, the game's text and the
  Divinity level it opens at (``StyleLvReq``).
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.repos.world5.divinity_offering_cost_repo import (
    DivinityOfferingCostRepo,
)
from idleonwikibot.repos.world5.divinity_style_repo import DivinityStyleRepo


def divinity_data(source: Source, version: str) -> DataPage:
    """The offering costs by divines pleased, and the meditation styles."""
    offerings = source.repo(DivinityOfferingCostRepo).as_list
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "odds": list(offerings[0].odds) if offerings else [],
        "offerings": [{"pleased": one.divines_pleased, "costs": list(one.costs)} for one in offerings],
        "styles": [
            {"name": str(one.name), "text": str(one.desc).replace("_", " "), "level": one.level_required}
            for one in source.repo(DivinityStyleRepo).as_list
        ],
    }
    return DataPage(
        title="Module:Divinity/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Divinity-data.json",
    )
