"""One of the nine bonuses the Button's presses raise."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class ButtonBonus(Model):
    """A bonus, what one press adds to it, and the Button panel's name for it.

    **The amount is before the multiplier.** The game multiplies every press's
    amount by ``Minehead("Button_BonusMULTI")``, a companion's and a Research
    grid square's bonus, which is the player's own state; this is the amount
    with neither.
    """

    index: Count
    #: ``Minehead("Button_BonusPerTime", index)``: what one press adds.
    per_press: Numeric
    #: The panel's text: ``}`` is the total as a multiplier (``1 + total/100``),
    #: ``{`` the total as a number; ``@`` a line break; the font's picture
    #: glyphs kept.
    label: DisplayText

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return f"{self.index}: +{self.per_press} {self.label}"
