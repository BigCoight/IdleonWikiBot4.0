"""A line the Justice monument's judge says when a run ends."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import DisplayText


class JusticeEnding(Model):
    """One of the two end-of-run lines, by whether the run collected a chest.

    ``none`` is said when no chest was collected, ``chests`` when one or more
    was (`facts.world_5.the_caverns.monuments.justice_endings`).
    """

    kind: str
    text: DisplayText

    class Meta:
        match_on = "kind"

    def render(self) -> str:
        return f"{self.kind}: {self.text}"
