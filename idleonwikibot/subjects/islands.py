"""``Module:Islands/data.json``: Island Expeditions' unlock costs and Shimmer Island's challenges.

- **Costs** (`IslandExpeditionFacts`): each island's name and its cost, by the
  islands unlocked before it: a column per count, the first the base.
- **Shimmer challenges** (`ShimmerChallengeFacts`): each challenge, the score
  that earns the shimmers it starts at, and the score that earns the most;
  the headings name the shimmers each earns.
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.repos.world2.island_expedition_facts import IslandExpeditionFacts
from idleonwikibot.repos.world2.shimmer_challenge_facts import ShimmerChallengeFacts

#: The shimmers a challenge starts at and the most it earns, where the build lists none.
SHIMMERS, MOST = 10, 40


def island(one: Any) -> str:
    """An island's name as the wiki titles it: ``Trash Island``."""
    return str(one.name).replace("_", " ").title() + " Island"


def cost_heads(rows: Sequence[Any]) -> list[str]:
    """The cost columns' heads: the base, then each count of islands unlocked before."""
    widest = max((len(one.costs) for one in rows), default=0)
    return ["Base" if at == 0 else str(at) for at in range(widest)]


def _first(rows: Sequence[Any], name: str, default: int) -> int:
    return int(getattr(rows[0], name)) if rows else default


class Islands(Subject):
    """Island Expeditions' unlock costs, and Shimmer Island's challenges."""

    costs = Table(
        IslandExpeditionFacts, key="island", collapsible=True,
        caption="Islands Unlock Cost Based On How Many Islands Been Unlocked Before",
        columns=[
            col.picture("Island", file="{island}.png", id="island", name="island"),
            col.spread("costs", heads=cost_heads, each=col.amount, id="c"),
        ],
    )
    shimmer = Table(
        ShimmerChallengeFacts, key="challenge", collapsible=True, caption="Possible Shimmer Island Challenges",
        columns=[
            col.plain("Challenge", "challenge"),
            col.amount(lambda rows: f"Required For {_first(rows, 'shimmers_at_threshold', SHIMMERS)} Shimmers",
                       "threshold"),
            col.amount(lambda rows: f"For Max. {_first(rows, 'most_shimmers', MOST)} Shimmers", "score_for_most",
                       id="most"),
        ],
    )

    def island(self, one: Any) -> str:
        return island(one)
