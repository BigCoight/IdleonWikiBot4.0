"""Where a Palette colour or a Superbit sits on its Gaming screen."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class GamingPlace(Model):
    """One colour or Superbit's place: ``page`` (Superbits only), ``row`` and
    ``column`` from 0, and whether the row is shifted by half a place (the
    Palette's alternate rows)."""

    index: Count
    page: Count = 0
    row: Count
    column: Count
    shifted: bool = False

    class Meta:
        match_on = "index"
        hide = ("index", "row")

    def render(self) -> str:
        return f"{self.index}: page {self.page}, row {self.row}, column {self.column}"
