"""One fill of the Equinox bar."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class EquinoxBarStep(Model):
    """What the Equinox bar must fill to, at a total of Equinox upgrade levels."""

    #: The total of the fourteen Equinox upgrade levels, ``Dream[2]`` to ``Dream[15]``.
    upgrade_levels: Count
    #: The fill the bar needs, as ``Dreamstuff("BarFillReq")`` returns it.
    fill_required: Numeric

    class Meta:
        match_on = "upgrade_levels"

    def render(self) -> str:
        return f"{self.upgrade_levels}: {self.fill_required}"
