"""One upgrade of the Clamworks' Scurgeworks."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class ClamworksScurgeUpgrade(Model):
    """A Scurgeworks upgrade: its name, text, bonus per level, cost and the Scurge level it needs.

    The Scurgeworks is the second page of the Clamworks' upgrades: entries 9 to
    17 of ``Spelunky[27]`` and ``[28]``, in step. They are bought with Scurge
    points, one for each Scurge level reached less those spent, and each is
    open from a Scurge level (``ScurgeUpg_LvREQ``). ``index`` is the place on
    the page, from 0.
    """

    index: Count
    #: As the screen draws it (``RECKONING``).
    name: DisplayText | None = None
    description: DisplayText
    #: What one level adds, which ``ClamBonuses`` multiplies by the level.
    bonus_per_level: Numeric
    #: The Scurge points one level costs (``Clam_Cost`` on the Scurgeworks page).
    cost: Numeric
    #: The Scurge level the upgrade opens at.
    level_required: Count

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return str(self.description)
