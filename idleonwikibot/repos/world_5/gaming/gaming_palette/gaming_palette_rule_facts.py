"""How a Palette colour's bonus and chances follow its level, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.facts.world_5.gaming.gaming_palette.palette_rules import PALETTE_RULES
from idleonwikibot.models.world_5.gaming.gaming_palette.gaming_palette_rule import (
    GamingPaletteRule,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The one row.
ONLY = "palette"

#: The `GamingPalette` columns the model reads as ``level_up_base``,
#: ``level_up_exponent`` and ``unlock_chance_base``; the fact must name the same.
COLUMNS = {"base_column": 6, "scale_column": 7, "unlock_column": 8}


class GamingPaletteRuleFacts(Repository[GamingPaletteRule]):
    """One row, ``palette``, from the ``palette_rules`` code fact.

    Refuses the fact where the columns it reads are not the ones
    :class:`GamingPalette` names ``level_up_base``, ``level_up_exponent`` and
    ``unlock_chance_base``.

    A build extracted before the fact existed holds nothing here.
    """
    place = Place("Gaming", "Gaming Palette")

    def build(self) -> None:
        found = self.fact(PALETTE_RULES)
        if found is None:
            return
        moved = {key: getattr(found, key) for key, at in COLUMNS.items() if getattr(found, key) != at}
        if moved:
            self.version.problem(f"{PALETTE_RULES.name}: the game reads GamingPalette columns {moved}, not {COLUMNS}")
            return
        self.add(ONLY, GamingPaletteRule(decay_half=found.decay_half, scale_less=found.scale_less,
                                         scale_least=found.scale_least))
