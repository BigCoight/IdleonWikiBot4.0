"""One percent of Killroy Prime's damage bonus."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class KillroyPrimeStep(Model):
    """The total kills that reach a Killroy Prime percent, and what damage takes of it."""

    #: ``RiftStuff("KillroyDMG")``, the bonus in percent.
    percent: Count
    #: The least total of Killroy kills that reaches it.
    kills_required: Count
    #: The percent damage counts: ``DamageDealed`` caps it.
    damage_percent: Numeric

    class Meta:
        match_on = "percent"

    def render(self) -> str:
        return f"{self.percent}%: {self.kills_required} kills"
