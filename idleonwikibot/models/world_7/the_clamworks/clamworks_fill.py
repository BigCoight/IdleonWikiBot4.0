"""What the Clamworks screens fill an upgrade's ``$`` with."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.types import Count


class ClamworksFill(Model):
    """One upgrade's ``$``, as its page of the Clamworks fills it.

    ``curve`` is the value as a curve of the upgrade's own level. Where none
    fits, ``formula`` is the game's rule for it written as arithmetic of the
    level ``L`` (a count that stops at a most). Both are None where the screen's
    number reads the player or the map -- the Scurge EXP a kill gives, the other
    players on the map -- and the page has nothing to fill.
    """

    #: ``"<place>:<page>"``: the upgrade's place on its page, from 0, and the page: 0 the Pearl
    #: upgrades, 1 the Scurgeworks.
    key: str
    place: Count
    page: Count
    curve: LevelCurve | None = None
    #: What the screen shows at ``$`` where it reads the player's own state, as its repository declares it.
    shows: str | None = None
    formula: str | None = None

    class Meta:
        match_on = "key"
        hide = ("key",)

    def render(self) -> str:
        what = self.curve.render() if self.curve else self.formula or "reads the save"
        return f"clamworks page {self.page} upgrade {self.place}: {what}"
