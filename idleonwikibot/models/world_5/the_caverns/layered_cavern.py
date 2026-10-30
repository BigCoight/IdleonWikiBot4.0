"""A cavern dug through in layers."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class LayeredCavern(Model):
    """One layered cavern, numbered as the layer rules number it (their ``t``)."""

    index: Count
    #: The screen's label for the efficiency a layer needs (``Mining_Efficency_needed:``).
    efficiency: str
    #: The item each layer drops.
    drop: str
    #: The word the screen numbers a layer with (``LAYER_``).
    layer: str
    #: The share of ``MotherlodeEffBase`` the screen draws as the efficiency needed.
    shown_efficiency: float

    class Meta:
        hide = ("index",)
        match_on = "index"

    def render(self) -> str:
        return f"{self.index}: {self.drop}"
