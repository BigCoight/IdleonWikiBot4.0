"""``Module:Islands/data.json``: Island Expeditions' unlock costs and Shimmer Island's challenges.

- **Islands** (`IslandExpeditionFacts`): each island's name and its cost, by the
  islands unlocked before it.
- **Shimmer challenges** (`ShimmerChallengeFacts`): each challenge, the score
  that earns the shimmers it starts at, and the score that earns the most.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.repos.world2.island_expedition_facts import IslandExpeditionFacts
from idleonwikibot.repos.world2.shimmer_challenge_facts import ShimmerChallengeFacts


def islands_data(source: Source, version: str) -> DataPage:
    """Each island's unlock costs, and the Shimmer challenges."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "islands": [
            {"name": str(one.name).replace("_", " ").title() + " Island", "costs": list(one.costs)}
            for one in source.repo(IslandExpeditionFacts).as_list
        ],
        "shimmer": [
            {"challenge": str(one.challenge).replace("_", " "), "threshold": one.threshold,
             "shimmers": one.shimmers_at_threshold, "most": one.most_shimmers, "scoreForMost": one.score_for_most}
            for one in source.repo(ShimmerChallengeFacts).as_list
        ],
    }
    return DataPage(
        title="Module:Islands/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Islands-data.json",
    )
