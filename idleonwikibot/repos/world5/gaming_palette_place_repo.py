"""Where each Palette colour sits on the Gaming screen."""

from __future__ import annotations

import math

from idleonwikibot.models.world5.gaming_place import GamingPlace
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.world5.gaming_palette_repo import GamingPaletteRepo


class GamingPalettePlaceRepo(Repository[GamingPlace]):
    """Every `GamingPaletteRepo` colour's place, keyed by its index, from the
    ``gaming_layout`` code fact: colour ``s`` is in row ``floor((s + .5) / per_row)``
    and column ``ceil(s - floor(per_row * row))``; odd rows are shifted by half
    a colour.

    A build extracted before the fact existed holds nothing here.
    """

    sections = (FACTS,)
    category = "Worlds/5"

    palette: GamingPaletteRepo

    def build(self) -> None:
        found = code_fact(self, "gaming_layout")
        if found is None:
            return
        per = found["palette"]["per_row"]
        for index in range(len(self.palette.as_list)):
            row = math.floor((index + 0.5) / per)
            column = math.ceil(index - math.floor(per * row))
            self.add(str(index), GamingPlace(index=index, row=row, column=column, shifted=row % 2 == 1))
