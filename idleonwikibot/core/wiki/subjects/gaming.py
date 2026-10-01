"""``Module:Gaming/data.json``: Gaming's Superbits and Palette, laid out as their screens draw them.

- **Superbits** (`GamingSuperbitRepo`, `GamingSuperbitPlaceRepo`): each upgrade's
  page, row and column, name, text and cost in Bits. The text keeps what the
  game says about the upgrade and leaves out the running total it reads from
  a save. An upgrade priced at ``1e150`` Bits or more is one of the screen's
  joke placeholders, whose own text says it cannot be bought, and is left out.
- **Palette** (`GamingPaletteRepo`, `GamingPalettePlaceRepo`,
  `GamingPaletteRuleRepo`): each colour's place on the board, its colour, its
  text with the bonus filled per level, its chance to unlock, and its chance
  to level up at level 0 with the factor that chance shrinks by each level, as
  the game computes them before Palette Luck.
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import (
    JSON_MODEL,
    NOTICE,
    DataPage,
    figure,
    per_level,
    without_phrases,
)
from idleonwikibot.models.types import GameText
from idleonwikibot.models.world5.gaming_palette import GamingPalette
from idleonwikibot.models.world5.gaming_palette_rule import GamingPaletteRule
from idleonwikibot.repos.world5.gaming_palette_place_repo import GamingPalettePlaceRepo
from idleonwikibot.repos.world5.gaming_palette_repo import GamingPaletteRepo
from idleonwikibot.repos.world5.gaming_palette_rule_repo import (
    ONLY,
    GamingPaletteRuleRepo,
)
from idleonwikibot.repos.world5.gaming_superbit_place_repo import GamingSuperbitPlaceRepo
from idleonwikibot.repos.world5.gaming_superbit_repo import GamingSuperbitRepo

#: The power of ten from which a Superbit is a placeholder nobody can buy.
UNBUYABLE = 150

#: What the Superbits screen fills from a save: cut to the end of the line.
TOTALS = ("Total bonus", "Total Bonus")


def said(text: object) -> str:
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def superbit_text(text: str) -> str:
    """A Superbit's text without its save-filled running total and count."""
    return " ".join(without_phrases(text.replace("(})", ""), TOTALS).split())


def superbits(source: Source) -> list[dict[str, Any]]:
    places = {one.index: one for one in source.repo(GamingSuperbitPlaceRepo).as_list}
    rows = []
    for at, one in enumerate(source.repo(GamingSuperbitRepo).as_list):
        if int(one.cost_exponent) >= UNBUYABLE or at not in places:
            continue
        place = places[at]
        rows.append({"index": at, "page": place.page, "row": place.row, "column": place.column,
                     "name": said(one.name).replace("|", " "), "text": superbit_text(said(one.description)),
                     "cost": float(one.cost_mantissa) * 10 ** int(one.cost_exponent)})
    return rows


def palette_text(one: GamingPalette, rule: GamingPaletteRule) -> str:
    """The colour's text with its bonus filled per level (``{`` and ``#`` the
    bonus, ``}`` one plus it in hundredths)."""
    value = float(one.bonus_value)
    if int(one.uses_decay):
        bonus = "{" + f"{figure(value)} × level ÷ ({figure(rule.decay_half)} + level)" + "}"
        times = "{1 + " + f"{figure(value / 100)} × level ÷ ({figure(rule.decay_half)} + level)" + "}"
    else:
        bonus, times = per_level(value), per_level(value / 100, 1)
    text = said(one.bonus).replace("{", "\0").replace("}", "\1")
    return text.replace("#", bonus).replace("\0", bonus).replace("\1", times)


def palette(source: Source) -> list[dict[str, Any]]:
    rule = source.repo(GamingPaletteRuleRepo).by_key.get(ONLY)
    if rule is None:
        return []
    places = {one.index: one for one in source.repo(GamingPalettePlaceRepo).as_list}
    rows = []
    for at, one in enumerate(source.repo(GamingPaletteRepo).as_list):
        place = places[at]
        rows.append({
            "index": at, "row": place.row, "column": place.column, "shifted": place.shifted,
            "name": said(one.name), "rgb": [int(one.red), int(one.green), int(one.blue)],
            "text": palette_text(one, rule),
            "unlock": 1 / float(one.unlock_chance_base),
            "levelUp": 1 / float(one.level_up_base),
            "levelUpScale": max(rule.scale_least, float(one.level_up_exponent) - rule.scale_less),
        })
    return rows


def gaming_data(source: Source, version: str) -> DataPage:
    """Gaming's Superbits and Palette."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "superbits": superbits(source),
        "palette": palette(source),
    }
    return DataPage(
        title="Module:Gaming/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Gaming-data.json",
    )
