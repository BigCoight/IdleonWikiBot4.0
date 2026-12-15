"""The Gaming palette: each colour's text, curve and level-up formula."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.cost_formula import check, number
from idleonwikibot.core.wiki.curves import PerLevel, curve, per_level
from idleonwikibot.core.wiki.effect_notes import palette_note
from idleonwikibot.core.wiki.numbers import figure
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import needs
from idleonwikibot.core.wiki.upgrade_caps import cap_fields
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.world_5.gaming.gaming_palette.gaming_palette import (
    GamingPalette,
)
from idleonwikibot.models.world_5.gaming.gaming_palette.gaming_palette_rule import (
    GamingPaletteRule,
)
from idleonwikibot.repos.world_5.gaming.gaming_palette.gaming_palette import (
    GamingPalette as GamingPaletteRows,
)
from idleonwikibot.repos.world_5.gaming.gaming_palette.gaming_palette_place_repo import (
    GamingPalettePlaceRepo,
)
from idleonwikibot.repos.world_5.gaming.gaming_palette.gaming_palette_rule_facts import (
    ONLY,
    GamingPaletteRuleFacts,
)
from idleonwikibot.views.upgrade_caps import upgrade_caps


def palette_text(one: GamingPalette, rule: GamingPaletteRule) -> str:
    """The colour's text with its bonus filled per level (``{`` and ``#`` the
    bonus, ``}`` one plus it in hundredths)."""
    value = float(one.bonus_value)
    if int(one.uses_decay):
        bonus = "{" + f"{figure(value)} × level ÷ ({figure(rule.decay_half)} + level)" + "}"
        times = "{1 + " + f"{figure(value / 100)} × level ÷ ({figure(rule.decay_half)} + level)" + "}"
    else:
        bonus, times = per_level(value), per_level(value / 100, 1)
    text = spaced(one.bonus).replace("{", "\0").replace("}", "\1")
    return text.replace("#", bonus).replace("\0", bonus).replace("\1", times)


def palette_curve(one: GamingPalette, rule: GamingPaletteRule) -> PerLevel:
    """The colour's bonus by level as Module:PerLevel's curve: ``value × level``,
    or ``value × level ÷ (decay_half + level)`` for a decay colour."""
    value = float(one.bonus_value)
    if int(one.uses_decay):
        return curve("decay", x1=value, x2=rule.decay_half)
    return curve("add", per=value)


def level_up_formula(one: GamingPalette, rule: GamingPaletteRule) -> str:
    """How many tries a level-up takes at level ``L`` before Palette Luck (one
    over ``LVupChance``): ``base × scale^L``."""
    scale = max(rule.scale_least, float(one.level_up_exponent) - rule.scale_less)
    return check(f"{number(float(one.level_up_base))} * pow({number(scale)}, L)")


def palette(source: Source) -> list[dict[str, Any]]:
    rule = source.repo(GamingPaletteRuleFacts).by_key.get(ONLY)
    if rule is None:
        return []
    colours = source.repo(GamingPaletteRows)
    # A colour's bonus has more multipliers than its Black Stars, some without a top: no colour's most is known.
    caps = upgrade_caps(source, "GamingStatType", "PaletteBonus", {})
    places = [needs(colours.part(one, GamingPalettePlaceRepo), "a place for every palette colour") for one in colours.as_list]
    rows: list[dict[str, object]] = [
        {
            "index": at, "row": place.row, "column": place.column, "shifted": place.shifted,
            "name": spaced(one.name), "rgb": [int(one.red), int(one.green), int(one.blue)],
            "text": palette_text(one, rule),
            "effect": spaced(one.bonus), "curve": palette_curve(one, rule),
            "levelUpFormula": level_up_formula(one, rule),
            "unlock": 1 / float(one.unlock_chance_base),
            "levelUp": 1 / float(one.level_up_base),
            "levelUpScale": max(rule.scale_least, float(one.level_up_exponent) - rule.scale_less),
            "note": palette_note(one.read),
            **cap_fields(caps.of(at)),
        }
        for at, (one, place) in enumerate(zip(colours.as_list, places, strict=True))
    ]
    return rows
