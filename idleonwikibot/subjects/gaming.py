"""``Module:Gaming/data.json``: Gaming's Superbits and Palette, laid out as their screens draw them, and its lists.

``mutations`` (`GamingMutationRepo`) holds each mutation's text, ``shellRanks``
(`GamingSeashellRankFacts`) the plant evolutions each Elegant Seashell rank needs
and the picture the screen draws it with, ``shellRankFormula`` the evolutions
any rank needs as a formula on the rank the screen shows,
``bogLog`` (`BogLogGuessRepo`) each guess's hours won and the chance it is safe
(the death cards among ``BOG_LOG_CARDS``), ``snails`` (`GamingSnailRankFacts`)
each snail rank's name and ``paletteTips`` (`GamingPaletteTipRepo`) the
Palette's instructions.

- **Superbits** (`GamingSuperbitRepo`, `GamingSuperbitPlaceRepo`): each upgrade's
  page, row and column, name, text and cost in Bits. The text keeps what the
  game says about the upgrade and leaves out the running total it reads from
  a save. An upgrade priced at ``1e150`` Bits or more is one of the screen's
  joke placeholders, whose own text says it cannot be bought, and is left out.
- **Palette** (`GamingPaletteRepo`, `GamingPalettePlaceRepo`,
  `GamingPaletteRuleFacts`): each colour's place on the board, its colour, its
  text with the bonus filled per level, its chance to unlock, and its chance
  to level up at level 0 with the factor that chance shrinks by each level, as
  the game computes them before Palette Luck. ``effect`` is the game's text with
  its marks, ``curve`` its bonus by level (Module:PerLevel's shape: ``{`` and
  ``#`` the value, ``}`` one plus it in hundredths) and ``levelUpFormula`` how
  many tries a level-up takes at level ``L``, in the calculator gadget's
  language.
- **Fertilizer** (`GamingUpgradeRepo`, `GamingFertilizerRepo`): each of the three
  upgrades' name and text, its effect and its next level's cost at level ``L``
  as formulas in the gadget's language (``effectFormula``, ``costFormula``),
  ``effectFill`` what the game's text writes at its ``{``, for a reader,
  ``effectUnit`` what the effect counts (bits, seconds, sprouts), and ``maxLevel`` where the
  game caps the effect. Costs are in bits. ``fertilizerServer`` names the
  server variable Sprout Value's price reads, its value and when it was read:
  the developer can change it without a patch.
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki import cost_formula
from idleonwikibot.core.wiki.cost_formula import check, number
from idleonwikibot.core.wiki.curves import figure, per_level
from idleonwikibot.core.wiki.data_page import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.types import GameText
from idleonwikibot.models.world5.gaming_palette import GamingPalette
from idleonwikibot.models.world5.gaming_palette_rule import GamingPaletteRule
from idleonwikibot.repos.server.server_var_repo import ServerVarRepo
from idleonwikibot.repos.world5.bog_log_guess_repo import BogLogGuessRepo
from idleonwikibot.repos.world5.gaming_fertilizer_repo import (
    SERVER_VAR,
    GamingFertilizerRepo,
)
from idleonwikibot.repos.world5.gaming_mutation_repo import GamingMutationRepo
from idleonwikibot.repos.world5.gaming_palette_place_repo import GamingPalettePlaceRepo
from idleonwikibot.repos.world5.gaming_palette_repo import GamingPaletteRepo
from idleonwikibot.repos.world5.gaming_palette_rule_facts import (
    ONLY,
    GamingPaletteRuleFacts,
)
from idleonwikibot.repos.world5.gaming_palette_tip_repo import GamingPaletteTipRepo
from idleonwikibot.repos.world5.gaming_seashell_rank_facts import GamingSeashellRankFacts
from idleonwikibot.repos.world5.gaming_snail_rank_facts import GamingSnailRankFacts
from idleonwikibot.repos.world5.gaming_superbit_place_repo import GamingSuperbitPlaceRepo
from idleonwikibot.repos.world5.gaming_superbit_repo import GamingSuperbitRepo
from idleonwikibot.repos.world5.gaming_upgrade_repo import GamingUpgradeRepo
from idleonwikibot.subjects.shared import without_phrases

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
    rule = source.repo(GamingPaletteRuleFacts).by_key.get(ONLY)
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


def fertilizer_formulas(server: float) -> list[tuple[str, str, str, str]]:
    """Each Fertilizer upgrade's ``(costFormula, effectFormula, effectFill, effectUnit)`` on ``L``.

    From ``GamingStatType``'s ``FertilizerUpgCosts`` (by upgrade),
    ``SproutValueBase``, ``SproutGrowthTime`` and ``SproutCapacity``, with every
    bonus but the level at none. ``server`` is ``GamingFertCostExpA``, which the
    game clamps to a base of 1.13 to 1.25, written as the game computes it so
    the base is the game's to the last bit. ``effectFill`` is what the game's
    text writes at its ``{``, for a reader, and ``effectUnit`` what the effect
    counts. :func:`fertilizer` refuses a formula
    that disagrees with `GamingFertilizerRepo`, which runs the game's own rules.
    """
    base = f"min(1.25, max(1.13, 1 + {number(server)} / 1000))"
    value_cost = (f"(1 + (3 * L + pow(L, 2))) * pow({base} + "
                  "max(0, min(0.15, 0.18 * (L - 50) / (L + 100))), L)")
    capacity_cost = ("ifless(L, 11, (25 * (L + 1) + pow(L + 1, 3)) * pow(5 + 3.7 * L, L), "
                     "9999 * pow(10, 39 + 2 * L))")
    return [
        (check(value_cost), check("(1 + 4 * L) * pow(1.065, L)"), "{(1 + 4 × level) × 1.065^level} bits", "bits"),
        (check("(2 + (5 * L + pow(L, 2))) * pow(1.22, L)"), check("5000 / (1 + 2 * L / 100)"),
         "{5,000 ÷ (1 + 0.02 × level)} seconds", "seconds"),
        (check(capacity_cost), check("jsround(min(24, 3 + L))"), "{3 + level, at most 24}", "sprouts"),
    ]


def fertilizer(source: Source) -> tuple[list[dict[str, Any]], dict[str, Any] | None]:
    """The three Fertilizer upgrades, and the server reading Sprout Value's price uses.

    Raises:
        ValueError: If a published formula disagrees with the game's rule at a
            level `GamingFertilizerRepo` holds.
    """
    reading = source.repo(ServerVarRepo).get(SERVER_VAR)
    levels = source.repo(GamingFertilizerRepo)
    if reading is None or not levels.as_list:
        return [], None
    if not isinstance(reading.value, int | float):
        raise ValueError(f"{SERVER_VAR} is {reading.value!r}, not a number")
    formulas = fertilizer_formulas(float(reading.value))
    for one in levels.as_list:
        cost, effect, _, _ = formulas[one.upgrade]
        for formula, game in ((cost, one.cost), (effect, one.effect)):
            if cost_formula.at(formula, one.level) != game:
                raise ValueError(f"Fertilizer {one.upgrade} at level {one.level}: {formula} is not the game's {game}")
    rows = []
    for index, upgrade in enumerate(source.repo(GamingUpgradeRepo).as_list):
        first = levels.require(f"{index}:0")
        cost, effect, fill, unit = formulas[index]
        rows.append({"index": index, "name": said(upgrade.name), "text": said(upgrade.desc),
                     "costFormula": cost, "effectFormula": effect, "effectFill": fill, "effectUnit": unit,
                     "firstCost": first.cost, "firstEffect": first.effect, "maxLevel": first.max_level})
    return rows, {"name": SERVER_VAR, "value": reading.value, "taken": reading.taken}


#: The evolutions a rank the screen shows as ``L`` needs: ``ShellRankREQ`` at the
#: stored rank ``L - 1``, rounded up as the game's ``>=`` accepts it. Both of the
#: rule's branches: the first rank needs nothing, where the curve alone gives -17
#: and the second rank's "to rank up" would read 28 rather than 11.
SHELL_RANK_FORMULA = check(
    "ifless(L - 1, 1, 0, ceil((15 * (L - 1) + pow(5 * (L - 1), 1.2)) * pow(1.25, L - 1) - 17))"
)


def shell_rank_formula(source: Source) -> str | None:
    """:data:`SHELL_RANK_FORMULA`, once it agrees with every rank `GamingSeashellRankFacts` holds.

    Raises:
        ValueError: If it disagrees with the game's rule at a held rank.
    """
    ranks = source.repo(GamingSeashellRankFacts).as_list
    for one in ranks:
        if cost_formula.at(SHELL_RANK_FORMULA, one.rank + 1) != one.evolutions_required:
            raise ValueError(f"rank {one.rank + 1}: {SHELL_RANK_FORMULA} is not the game's {one.evolutions_required}")
    return SHELL_RANK_FORMULA if ranks else None


#: The cards a Bog Log guess draws its death cards among: the game picks them
#: with ``randomInt(0, 9)``.
BOG_LOG_CARDS = 10


def gaming_data(source: Source, version: str) -> DataPage:
    """Gaming's Superbits and Palette."""
    upgrades, server = fertilizer(source)
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "superbits": superbits(source),
        "palette": palette(source),
        "mutations": [{"index": one.index, "text": str(one.description)} for one in source.repo(GamingMutationRepo).as_list],
        "shellRanks": [
            {"rank": one.rank, "evolutions": one.evolutions_required, "picture": one.picture}
            for one in source.repo(GamingSeashellRankFacts).as_list
        ],
        "bogLog": [
            {"guess": one.guess, "hours": one.hours_won, "safe": 1 - one.death_cards / BOG_LOG_CARDS}
            for one in source.repo(BogLogGuessRepo).as_list
        ],
        "shellRankFormula": shell_rank_formula(source),
        "fertilizer": upgrades,
        "fertilizerServer": server,
        "snails": [str(one.name) for one in source.repo(GamingSnailRankFacts).as_list],
        "paletteTips": [str(one.text) for one in source.repo(GamingPaletteTipRepo).as_list],
    }
    return DataPage(
        title="Module:Gaming/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Gaming-data.json",
    )
