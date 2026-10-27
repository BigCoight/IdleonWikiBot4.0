"""GamingPalette."""

from __future__ import annotations

from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models.world_5.gaming.gaming_palette.gaming_palette import (
    GamingPalette,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.gaming.gaming_palette.gaming_palette_rule_facts import (
    ONLY as PALETTE_RULE,
)
from idleonwikibot.repos.world_5.gaming.gaming_palette.gaming_palette_rule_facts import (
    GamingPaletteRuleFacts,
)


class GamingPaletteRepo(Repository[GamingPalette]):
    sections = ("GamingPalette",)
    place = Place("Gaming", "Gaming Palette")

    palette_rules: GamingPaletteRuleFacts

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = GamingPalette.from_row(raw)
            except ValueError as error:
                self.version.problem(f"GamingPalette row {index}: {error}")
                continue
            self.add(str(row.name), row)
        found = self.palette_rules.by_key.get(PALETTE_RULE)
        for one in self.as_list:
            # The colour's value a level, or `value × level ÷ (decay_half + level)`
            # for a decay colour (`GamingStatType("PaletteBonus")`).
            if found is not None and int(one.uses_decay):
                one.bonus_curve = LevelCurve.decayed(one.bonus_value, float(found.decay_half))
            else:
                one.bonus_curve = LevelCurve.per_level(one.bonus_value)
