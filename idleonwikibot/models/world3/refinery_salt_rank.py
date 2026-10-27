"""One rank of a refinery salt."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class RefinerySaltRank(Model):
    """What a salt at ``rank`` costs, makes and holds, from ``Refinery``'s rules."""

    rank: Count
    #: ``Refinery("CostsMulti")``: the multiplier on the salt's material cost.
    cost_multiplier: Numeric
    #: The same once the Salt Merit task covers the salt.
    cost_multiplier_with_merit: Numeric
    #: ``Refinery("PowerPerCycle")`` with no companion bonus.
    power_per_cycle: Numeric
    #: ``Refinery("PowerCAP")``: the power that ranks the salt up.
    power_cap: Numeric

    class Meta:
        match_on = "rank"

    def render(self) -> str:
        return f"rank {self.rank}: x{self.cost_multiplier:g}, {self.power_per_cycle:g}/{self.power_cap:g}"
