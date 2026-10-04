"""``Module:Gaming/data.json``: Gaming's Superbits and Palette, laid out as their screens draw them, and its lists.

``mutations`` (`GamingMutationRepo`) holds each mutation's text, ``shellRanks``
(`GamingSeashellRankRepo`) the plant evolutions each Elegant Seashell rank needs
and the picture the screen draws it with,
``bogLog`` (`BogLogGuessRepo`) each guess's hours won and the chance it is safe
(the death cards among ``BOG_LOG_CARDS``), ``snails`` (`GamingSnailRankRepo`)
each snail rank's name and ``paletteTips`` (`GamingPaletteTipRepo`) the
Palette's instructions.

- **Superbits** (`GamingSuperbitRepo`, `GamingSuperbitPlaceRepo`): each upgrade's
  page, row and column, name, text and cost in Bits. The text keeps what the
  game says about the upgrade and leaves out the running total it reads from
  a save. An upgrade priced at ``1e150`` Bits or more is one of the screen's
  joke placeholders, whose own text says it cannot be bought, and is left out.
- **Palette** (`GamingPaletteRepo`, `GamingPalettePlaceRepo`,
  `GamingPaletteRuleRepo`): each colour's place on the board, its colour, its
  text with the bonus filled per level, its chance to unlock, and its chance
  to level up at level 0 with the factor that chance shrinks by each level, as
  the game computes them before Palette Luck. ``effect`` is the game's text with
  its marks, ``curve`` its bonus by level (Module:PerLevel's shape: ``{`` and
  ``#`` the value, ``}`` one plus it in hundredths) and ``levelUpFormula`` how
  many tries a level-up takes at level ``L``, in the calculator gadget's
  language.
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.cost_formula import check, number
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
from idleonwikibot.repos.world5.bog_log_guess_repo import BogLogGuessRepo
from idleonwikibot.repos.world5.gaming_mutation_repo import GamingMutationRepo
from idleonwikibot.repos.world5.gaming_palette_place_repo import GamingPalettePlaceRepo
from idleonwikibot.repos.world5.gaming_palette_repo import GamingPaletteRepo
from idleonwikibot.repos.world5.gaming_palette_rule_repo import (
    ONLY,
    GamingPaletteRuleRepo,
)
from idleonwikibot.repos.world5.gaming_palette_tip_repo import GamingPaletteTipRepo
from idleonwikibot.repos.world5.gaming_seashell_rank_repo import GamingSeashellRankRepo
from idleonwikibot.repos.world5.gaming_snail_rank_repo import GamingSnailRankRepo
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


def palette_curve(one: GamingPalette, rule: GamingPaletteRule) -> dict[str, Any]:
    """The colour's bonus by level as Module:PerLevel's curve: ``value × level``,
    or ``value × level ÷ (decay_half + level)`` for a decay colour."""
    value = float(one.bonus_value)
    if int(one.uses_decay):
        return {"kind": "decay", "x1": value, "x2": rule.decay_half}
    return {"kind": "add", "per": value}


def level_up_formula(one: GamingPalette, rule: GamingPaletteRule) -> str:
    """How many tries a level-up takes at level ``L`` before Palette Luck (one
    over ``LVupChance``): ``base × scale^L``."""
    scale = max(rule.scale_least, float(one.level_up_exponent) - rule.scale_less)
    return check(f"{number(float(one.level_up_base))} * pow({number(scale)}, L)")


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
            "effect": said(one.bonus), "curve": palette_curve(one, rule),
            "levelUpFormula": level_up_formula(one, rule),
            "unlock": 1 / float(one.unlock_chance_base),
            "levelUp": 1 / float(one.level_up_base),
            "levelUpScale": max(rule.scale_least, float(one.level_up_exponent) - rule.scale_less),
        })
    return rows


#: The cards a Bog Log guess draws its death cards among: the game picks them
#: with ``randomInt(0, 9)``.
BOG_LOG_CARDS = 10


def gaming_data(source: Source, version: str) -> DataPage:
    """Gaming's Superbits and Palette."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "superbits": superbits(source),
        "palette": palette(source),
        "mutations": [{"index": one.index, "text": str(one.description)} for one in source.repo(GamingMutationRepo).as_list],
        "shellRanks": [
            {"rank": one.rank, "evolutions": one.evolutions_required, "picture": one.picture}
            for one in source.repo(GamingSeashellRankRepo).as_list
        ],
        "bogLog": [
            {"guess": one.guess, "hours": one.hours_won, "safe": 1 - one.death_cards / BOG_LOG_CARDS}
            for one in source.repo(BogLogGuessRepo).as_list
        ],
        "snails": [str(one.name) for one in source.repo(GamingSnailRankRepo).as_list],
        "paletteTips": [str(one.text) for one in source.repo(GamingPaletteTipRepo).as_list],
    }
    return DataPage(
        title="Module:Gaming/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Gaming-data.json",
    )
