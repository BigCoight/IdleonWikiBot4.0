"""What the Research grid's lens screen fills a lens's ``{`` with."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class ResearchLensFill(Model):
    """One lens's ``{``, by its type (`ResearchMagnifierRepo`'s key).

    Only the Kaleidoscope's text has the mark: how much more powerful the
    lenses beside it are, in per cent. ``value`` is that figure with what
    other systems add held at none.
    """

    index: Count
    value: Numeric

    def render(self) -> str:
        return f"lens {self.index}: {self.value}"

    class Meta:
        hide = ("index",)
