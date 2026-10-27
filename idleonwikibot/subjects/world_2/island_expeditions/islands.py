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

from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.overrides.constants import pending
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_2.island_expeditions.island_expedition_facts import (
    IslandExpeditionFacts,
)
from idleonwikibot.repos.world_2.island_expeditions.shimmer_challenge_facts import (
    ShimmerChallengeFacts,
)

#: The shimmers a challenge starts at and the most it earns, where the build lists none.
SHIMMERS = pending(10)
MOST = pending(40)


def island(one: Any) -> str:
    """An island's name as the wiki titles it: ``Trash Island``."""
    return island_title(str(one.name))


def island_title(name: str) -> str:
    """The game's island name (``TRASH``) as the wiki titles it: ``Trash Island``."""
    return name.replace("_", " ").title() + " Island"


def cost_heads(rows: Sequence[Any]) -> list[str]:
    """The cost columns' heads: the base, then each count of islands unlocked before."""
    widest = max((len(one.costs) for one in rows), default=0)
    return ["Base" if at == 0 else str(at) for at in range(widest)]


def _first(rows: Sequence[Any], name: str, default: int) -> int:
    return int(getattr(rows[0], name)) if rows else default


class Islands(Subject):
    """Island Expeditions' unlock costs, and Shimmer Island's challenges."""

    place = Place("Island Expeditions")

    costs = Table(
        IslandExpeditionFacts,
        key="island",
        fields=("costs",),
        files={"island_file": "{island}.png"},
        values={"c_heads": cost_heads},
    )
    shimmer = Table(
        ShimmerChallengeFacts,
        key="challenge",
        fields=("threshold", "score_for_most"),
        values={"threshold_head": lambda rows: f"Required For {_first(rows, 'shimmers_at_threshold', SHIMMERS)} Shimmers", "most_head": lambda rows: f"For Max. {_first(rows, 'most_shimmers', MOST)} Shimmers"},
    )

    def island(self, one: Any) -> str:
        return island(one)
