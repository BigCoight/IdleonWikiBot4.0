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
- **Imports, Acorn Shop, King Rat** (`GamingShopUpgradeRepo`, `GamingImportRepo`):
  each import's texts, its bonus filled per level and as a formula of its level,
  its unlock price and its next level's bit cost as a formula; the Autumn
  Squirrel's and King Rat's three upgrades the same way, priced in acorns and
  King Tokens. ``bogLog`` adds the Bog Log's bits multiplier at each round, which
  the game counts once Pro Log Flipper is owned.
- **Snail and crowns** (`GamingShopUpgradeRepo`, `GamingCrownFacts`): ``snails``
  adds each level's bits multiplier and its base chances to level up and, failing,
  to reset; ``crownOdds`` a Royale plant's base chance to find a crown by its
  evolution, with a box for the crown chance multiplier; ``crownGrid`` where a
  found crown lands, by plant and evolution.
"""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.core.wiki import cost_formula
from idleonwikibot.core.wiki.cost_formula import check, number
from idleonwikibot.core.wiki.curves import curve_text, fitted_curve, per_level
from idleonwikibot.core.wiki.max_levels import max_level
from idleonwikibot.core.wiki.numbers import figure
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table, needs
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.world_5.gaming.gaming_palette.gaming_palette import (
    GamingPalette,
)
from idleonwikibot.models.world_5.gaming.gaming_palette.gaming_palette_rule import (
    GamingPaletteRule,
)
from idleonwikibot.models.world_5.gaming.gaming_shop_upgrade import GamingShopUpgrade
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.server.server_var_repo import ServerVarRepo
from idleonwikibot.repos.world_5.gaming.gaming_crown_facts import ONLY as CROWNS
from idleonwikibot.repos.world_5.gaming.gaming_crown_facts import GamingCrownFacts
from idleonwikibot.repos.world_5.gaming.gaming_fertilizer.gaming_fertilizer_repo import (
    SERVER_VAR,
    GamingFertilizerRepo,
)
from idleonwikibot.repos.world_5.gaming.gaming_fertilizer.gaming_upgrade_repo import (
    GamingUpgradeRepo,
)
from idleonwikibot.repos.world_5.gaming.gaming_import_repo import GamingImportRepo
from idleonwikibot.repos.world_5.gaming.gaming_mutation_repo import GamingMutationRepo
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
from idleonwikibot.repos.world_5.gaming.gaming_palette.gaming_palette_tip_repo import (
    GamingPaletteTipRepo,
)
from idleonwikibot.repos.world_5.gaming.gaming_seashell_rank_facts import (
    GamingSeashellRankFacts,
)
from idleonwikibot.repos.world_5.gaming.gaming_shop_upgrade_repo import (
    GamingShopUpgradeRepo,
    value_at,
)
from idleonwikibot.repos.world_5.gaming.gaming_snail_rank_facts import (
    GamingSnailRankFacts,
)
from idleonwikibot.repos.world_5.gaming.gaming_superbits.gaming_superbit import (
    GamingSuperbit,
)
from idleonwikibot.repos.world_5.gaming.gaming_superbits.gaming_superbit_place_repo import (
    GamingSuperbitPlaceRepo,
)
from idleonwikibot.repos.world_5.sailing.bog_log_guess_repo import BogLogGuessRepo
from idleonwikibot.subjects._core.shared import without_phrases

#: The power of ten from which a Superbit is a placeholder nobody can buy.
UNBUYABLE = 150

#: What the Superbits screen fills from a save: cut to the end of the line.
TOTALS = ("Total bonus", "Total Bonus")


def superbit_text(text: str) -> str:
    """A Superbit's text without its save-filled running total and count."""
    return " ".join(without_phrases(text.replace("(})", ""), TOTALS).split())


def superbits(source: Source) -> list[dict[str, Any]]:
    bits = source.repo(GamingSuperbit)
    rows = []
    for at, one in enumerate(bits.as_list):
        place = bits.part(one, GamingSuperbitPlaceRepo)
        if int(one.cost_exponent) >= UNBUYABLE or place is None:
            continue
        rows.append({"index": at, "page": place.page, "row": place.row, "column": place.column,
                     "name": spaced(one.name).replace("|", " "), "text": superbit_text(spaced(one.description)),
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
    text = spaced(one.bonus).replace("{", "\0").replace("}", "\1")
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
    colours = source.repo(GamingPaletteRows)
    rows = []
    for at, one in enumerate(colours.as_list):
        place = needs(colours.part(one, GamingPalettePlaceRepo), "a place for every palette colour")
        rows.append({
            "index": at, "row": place.row, "column": place.column, "shifted": place.shifted,
            "name": spaced(one.name), "rgb": [int(one.red), int(one.green), int(one.blue)],
            "text": palette_text(one, rule),
            "effect": spaced(one.bonus), "curve": palette_curve(one, rule),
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
        rows.append({"index": index, "name": spaced(upgrade.name), "text": spaced(upgrade.desc),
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

#: The wiki's pictures of the imports, where the file is not `Gaming Imports
#: <name>.png`: both listed by `list=allimages` under `Gaming_Imports_`.
IMPORT_PICTURES = {
    "Little Sprinkler": "Gaming Imports Little Splinker.png",
    "POiNG Controller": "Gaming Imports Pong Controller.png",
}

#: What each shop's upgrades are bought with.
SHOP_CURRENCY = {"acorn": " Acorns", "rat": " King Tokens"}


def import_picture(name: str) -> str:
    return IMPORT_PICTURES.get(name, f"Gaming Imports {name}.png")


def readable(formula: str) -> str:
    """A formula in the gadget's language as a reader follows it."""
    text = re.sub(r"pow\(([^(),]+), ([^(),]+)\)",
                  lambda found: (f"({found[1]})" if " " in found[1] else found[1]) + f"^{found[2]}", formula)
    text = text.replace(" * ", " × ").replace(" / ", " ÷ ").replace("jsround(", "round(")
    return re.sub(r"(?<![A-Za-z0-9_])L(?![A-Za-z0-9_])", "level", text)


def upgrade_text(one: GamingShopUpgrade) -> str:
    """The upgrade's words with its amount filled per level: ``{`` the amount,
    ``}`` one plus it in hundredths; a formula where it lies on no curve."""
    drawn = fitted_curve(one.bonus_curve)
    if drawn is not None:
        value, multi = curve_text(drawn), curve_text(drawn, "multi")
    else:
        value = "{" + readable(one.bonus_formula) + "}"
        multi = "{1 + (" + readable(one.bonus_formula) + ") ÷ 100}"
    text = one.text.replace("₣", " Bits").replace("{", "\0").replace("}", "\1")
    return _said(text.replace("\0", value).replace("\1", multi))


def at_level(one: GamingShopUpgrade) -> tuple[str | None, str | None]:
    """The "At This Level" line's formula and unit, as the upgrade's words draw
    its amount: ``}`` is one plus it in hundredths, a multiplier (``x``); ``x{``
    a multiplier already; ``{%`` a percentage. No amount in the words, no line."""
    if not re.search(r"[{}]", one.text):
        return None, None
    if "}" in one.text:
        return check(f"1 + ({one.bonus_formula}) / 100"), "x"
    if "x{" in one.text:
        return check(one.bonus_formula), "x"
    return check(one.bonus_formula), "%" if "{%" in one.text else None


def _said(text: str) -> str:
    """The game's text as the Gaming tables write it: its glyph for Bits written
    out, its ``@`` a line break, and each per-level fill (``{...}``) in bold."""
    out = re.sub(r"\s+", " ", re.sub(r"\s*@\s*", "<br>", text.replace("₣", " Bits"))).strip()
    return re.sub(r"(\{[^{}]*\})", r"'''\1'''", out)


def _title(name: str) -> str:
    """A name with each word capitalised; the game writes some in lower case."""
    return re.sub(r"([A-Za-z0-9])([A-Za-z0-9']*)", lambda found: found.group(1).upper() + found.group(2), name)


MONTHS = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December")


class Gaming(Subject):
    """Gaming's Superbits and Palette boards, mutations, shell ranks, Fertilizer,
    Bog Log, snails and the Palette's instructions."""

    place = Place("Gaming")

    # One page of Superbits (page=) as the screen lays it out, six to a row.
    superbits = Table("superbit_rows", key="index", filters=("page",), notes=False)
    # The Palette: rows of 7 and 8 (a row of 7 half a colour over), each colour in
    # its own colour. Typed a level, the colour's bonus and its chance to level up.
    palette = Table("palette_rows", key="index", notes=False)
    # Every mutation's effect; the plant's name is the wiki's, a note's plant=.
    mutations = Table("mutation_rows", key="plant", files={"name_file": "Gaming Plant {plant}.gif"})
    # The Elegant Seashell's ranks, by the picture the screen draws them with;
    # each one higher than the game stores it, as the screen shows it. Counts in
    # full; the last picture holds a box for any rank past the table.
    shellRanks = Table(
        "shell_rows",
        key="picture",
        notes=False,
        files={"rank_file": "Elegant Seashell Tier {tier}.png"},
    )
    # The three Fertilizer upgrades: typed a level, the effect at it, the cost of
    # the next level, what reaching it spent, from the bot's formulas.
    fertilizer = Table("fertilizer_rows", key="name", files={"picture_file": "Gaming Fertilizer {number}.png"})
    # The Mutation upgrade: typed a level, a sprout's chance to evolve each growth
    # cycle as the screen shows it (to 0.01%), and the bits each level costs.
    mutate = Table("mutate_rows", key="name")
    bogLog = Table("bog_rows", key="guess", notes=False)
    # Each import: its texts, its bonus per level with a level box, its unlock
    # price and what each level costs in Bits.
    imports = Table("import_rows", key="name", files={"picture_file": lambda row: import_picture(row["name"])})
    # The Autumn Squirrel's three acorn upgrades and King Rat's three, each with
    # a level box, priced in acorns and King Tokens.
    acornShop = Table("acorn_rows", key="name")
    kingRat = Table("rat_rows", key="name")
    snails = Table("snail_rows", key="rank", notes=False)
    max_levels = Table("_no_rows", key="key", notes=False, values="max_level_values")
    crownOdds = Table("crown_rows", key="evolution", notes=False)
    crownGrid = Table("crown_grid_rows", key="plant", notes=False, files={"plant_file": "Gaming Plant {plant}.gif"})
    crownRules = Table("crown_rule_rows", key="rule", notes=False)
    paletteTips = Table("tip_rows", key="number")

    def call_for(self, function: str, args: str, page: str | None = None) -> tuple[str, str]:
        """A Superbits page's board is named by its page (``superbits-1``), as its anchor."""
        found = re.search(r"\|page=(\d+)", args)
        if function == "superbits":
            return function, f"{args}|id=superbits-{found.group(1) if found else 0}" + ("" if found else "|page=0")
        return function, args

    def superbit_rows(self) -> list[dict[str, Any]]:
        return [{"index": one["index"], "page": one["page"], "row": one["row"], "column": one["column"],
                 "title": _title(one["name"]), "text": _said(one["text"]), "cost": one["cost"]}
                for one in superbits(self.source)]

    def palette_rows(self) -> list[dict[str, Any]]:
        return [{"index": one["index"], "row": one["row"], "column": one["column"], "half": not one["shifted"],
                 "style": f" background-color: rgba({one['rgb'][0]}, {one['rgb'][1]}, {one['rgb'][2]}, 0.5);",
                 "box": f"palette{one['index']}", "name": one["name"], "effect": one["effect"].replace("₣", " Bits"),
                 "curve": one["curve"], "level_up_formula": one["levelUpFormula"], "unlock": one["unlock"],
                 "level_up": one["levelUp"], "level_up_scale": one["levelUpScale"]}
                for one in palette(self.source)]

    def mutation_rows(self) -> list[dict[str, Any]]:
        return [{"plant": one.index + 1, "text": _said(str(one.description))}
                for one in self.source.repo(GamingMutationRepo).as_list]

    def shell_rows(self) -> list[dict[str, Any]]:
        ranks = list(self.source.repo(GamingSeashellRankFacts).as_list)
        formula = shell_rank_formula(self.source)
        groups: dict[int, list[Any]] = {}
        for one in ranks:
            if one.picture is not None:
                groups.setdefault(one.picture, []).append(one)
        before, previous = {}, 0
        for one in ranks:
            before[one.rank] = previous
            previous = one.evolutions_required
        last = max(groups) if groups else -1
        out = []
        for picture, group in groups.items():
            first, final = group[0].rank + 1, group[-1].rank + 1
            if picture == last:
                label = f"Ranks {first}+"
            elif first == final:
                label = f"Rank {first}"
            else:
                label = f"Ranks {first} ~ {final}"
            lines = []
            for one in group:
                total = f"{int(one.evolutions_required):,}"
                up = f"{int(one.evolutions_required - before.get(one.rank, 0)):,}"
                if len(group) == 1:
                    lines.append(f"'''Total:''' {total}<br>'''To Rank Up:''' {up}")
                else:
                    lines.append(f"* '''Total For Rank {one.rank + 1}:''' {total}<br>'''To Rank Up:''' {up}")
            box = None
            if picture == last and formula:
                earlier = re.sub(r"(?<![A-Za-z0-9_])L(?![A-Za-z0-9_])", "(L - 1)", formula)
                box = {"name": "shellRank", "label": "Rank", "least": final + 1,
                       "outputs": [["Total", formula, "full"], ["To Rank Up", f"{formula} - {earlier}", "full"]]}
            out.append({"picture": picture, "tier": picture + 1, "label": f"'''{label}'''",
                        "need": ("\n" if len(group) > 1 else "") + "\n".join(lines), "box": box})
        return out

    def fertilizer_rows(self) -> list[dict[str, Any]]:
        upgrades, server = fertilizer(self.source)
        out = []
        for one in upgrades:
            bits = one["effectUnit"] == "bits"
            note = None
            if one["index"] == 0 and server:
                year, month, day = (int(part) for part in str(server["taken"])[:10].split("-"))
                note = (f"<br><small>Priced with the game server's {server['name']} of {int(server['value'])}, read "
                        f"{day} {MONTHS[month - 1]} {year}; the developer can change it without a patch.</small>")
            out.append({"name": one["name"], "number": one["index"] + 1, "max_level": one["maxLevel"],
                        "effect_text": _said(one["text"].replace("{", one["effectFill"])),
                        "effect_formula": one["effectFormula"], "effect_format": "bits" if bits else "full",
                        "effect_unit": None if bits else f" {one['effectUnit']}", "cost_formula": one["costFormula"],
                        "first_cost": one["firstCost"], "server_note": note})
        return out

    def mutate_rows(self) -> list[dict[str, Any]]:
        """``SproutGrowthCHANCEperMUT`` at the Mutate level, floored to 0.01% as the screen draws
        it, and ``MutateUpgCosts`` for the next level (`GamingShopUpgradeRepo`)."""
        found = next((one for one in self.source.repo(GamingShopUpgradeRepo).as_list if one.shop == "mutate"), None)
        if found is None:
            return []
        chance = check(f"floor(10000 * ({found.bonus_formula})) / 100")
        cost = check(found.cost_formula)
        return [{"name": spaced(found.name), "effect_formula": chance, "effect_format": "full", "effect_unit": "%",
                 "cost_formula": cost, "first_cost": cost_formula.at(cost, 0),
                 "first_effect": cost_formula.at(chance, 0)}]

    def bog_rows(self) -> list[dict[str, Any]]:
        log = next((one for one in self.source.repo(GamingShopUpgradeRepo).as_list if one.shop == "log"), None)
        formula = check(log.bonus_formula) if log is not None else None
        return [{"guess": one.guess, "hours": one.hours_won, "hours_unit": " Hour" if one.hours_won == 1 else " Hours",
                 "safe": 1 - one.death_cards / BOG_LOG_CARDS,
                 "multi": float(figure(cost_formula.at(formula, one.guess))) if formula else None}
                for one in self.source.repo(BogLogGuessRepo).as_list]

    def import_rows(self) -> list[dict[str, Any]]:
        upgrades = {one.index: one for one in self.source.repo(GamingShopUpgradeRepo).as_list if one.shop == "import"}
        out = []
        for one in self.source.repo(GamingImportRepo).as_list:
            upgrade = upgrades.get(int(one.index))
            if upgrade is None:
                continue
            out.append({"name": spaced(one.name), "flavour": _said(spaced(one.flavour)),
                        "effect": _said(spaced(one.effect).replace("|", "@")),
                        "bonus": upgrade_text(upgrade),
                        # A bonus with no amount in its words ("No bonus. It's all skill.") has no line.
                        **dict(zip(("bonus_formula", "bonus_unit"), at_level(upgrade), strict=True)),
                        "unlock_cost": float(one.cost_mantissa) * 10 ** int(one.cost_exponent),
                        "cost_formula": check(upgrade.cost_formula)})
        return out

    def acorn_rows(self) -> list[dict[str, Any]]:
        return self._shop_rows("acorn")

    def rat_rows(self) -> list[dict[str, Any]]:
        return self._shop_rows("rat")

    def _shop_rows(self, shop: str) -> list[dict[str, Any]]:
        return [{"name": one.name, "number": one.index + 1, "bonus": upgrade_text(one),
                 **dict(zip(("bonus_formula", "bonus_unit"), at_level(one), strict=True)),
                 "cost_formula": check(one.cost_formula), "unit": SHOP_CURRENCY[shop]}
                for one in self.source.repo(GamingShopUpgradeRepo).as_list if one.shop == shop]

    def _no_rows(self) -> list[dict[str, Any]]:
        return []

    def max_level_values(self) -> dict[str, Any]:
        """What raises the Immortal Snail's max level past its base (:mod:`core.wiki.max_levels`)."""
        return {"snail": max_level(self.source, "GamingStatType.MaxSnailLV")}

    def snail_rows(self) -> list[dict[str, Any]]:
        snail = {one.index: one.bonus_formula for one in self.source.repo(GamingShopUpgradeRepo).as_list
                 if one.shop == "snail"}
        out = []
        for at, one in enumerate(self.source.repo(GamingSnailRankFacts).as_list):
            row: dict[str, Any] = {"rank": at, "title": f"{_title(str(one.name))} Snail", "level": at}
            if len(snail) == 3:
                # A chance the game's formula takes below none (past level 25, before
                # bonuses) is none: the level-up cannot succeed.
                row.update({"success": max(0.0, min(1.0, value_at(snail[0], at))),
                            "reset": max(0.0, min(1.0, value_at(snail[1], at))),
                            "multi": float(figure(value_at(snail[2], at)))})
            out.append(row)
        return out

    def crown_rows(self) -> list[dict[str, Any]]:
        crown = next((one for one in self.source.repo(GamingShopUpgradeRepo).as_list if one.shop == "crown"), None)
        picks = self.source.repo(GamingCrownFacts).by_key.get(CROWNS)
        if crown is None or picks is None:
            return []
        first, growth = value_at(crown.bonus_formula, 0), value_at(crown.bonus_formula, 1) / value_at(crown.bonus_formula, 0)
        # The King Rat screen's estimate at every evolution: the chance with the
        # page's multiplier, divided by its growth for every crown found (L).
        base, rise, fade = (number(float(figure(one))) for one in (first, growth, picks.display_growth))
        rows = []
        for evolution in range(picks.column_rolls + 1):
            rows.append({"evolution": evolution, "stage": evolution + 1,
                         "chance": value_at(crown.bonus_formula, evolution),
                         "with_formula": check(f"100 * min(1, {base} * pow({rise}, {evolution}) * crownmulti / 100)"
                                               f" / pow({fade}, L)")})
        return rows

    def crown_rule_rows(self) -> list[dict[str, Any]]:
        """How a crown is found, in words, with the game's own numbers."""
        picks = self.source.repo(GamingCrownFacts).by_key.get(CROWNS)
        if picks is None:
            return []
        row, column = figure(picks.row_chance * 100), figure(picks.column_chance * 100)
        miss_row, miss_column = figure(100 - picks.row_chance * 100), figure(100 - picks.column_chance * 100)
        rows, columns = picks.row_rolls + 1, picks.column_rolls + 1
        return [
            {"rule": 1, "text": "Collecting a Royale plant rolls the crown chance for the plant's evolution "
                                "(Crown Chance By Evolution, below)."},
            {"rule": 2, "text": f"If it hits, the game picks the crown's plant: it rolls up to {picks.row_rolls} times, "
                                f"stopping at the first miss, each roll hitting {row}% of the time. The plant is one "
                                f"more than the hits: plant n is picked with chance {row}%<sup>n − 1</sup> × "
                                f"{miss_row}%, and plant {rows} with {row}%<sup>{picks.row_rolls}</sup>."},
            {"rule": 3, "text": f"It picks the crown's evolution the same way, each roll hitting {column}%: "
                                f"evolution n with chance {column}%<sup>n − 1</sup> × {miss_column}%, and evolution "
                                f"{columns} with {column}%<sup>{picks.column_rolls}</sup> (Where A Found Crown Lands)."},
            {"rule": 4, "text": "The crown is kept only if the Log Book shows that plant at that evolution and it "
                                "is not reclaimed yet; otherwise it is lost, and nothing is rolled again."},
            {"rule": 5, "text": f"The King Rat screen shows the chance as \"1 in N\": one over the evolution 1 chance, "
                                f"times {figure(picks.display_growth)} for every crown reclaimed. The calculator "
                                f"below gives the same estimate at every evolution."},
        ]

    def crown_grid_rows(self) -> list[dict[str, Any]]:
        picks = self.source.repo(GamingCrownFacts).by_key.get(CROWNS)
        if picks is None:
            return []

        def odds(at: int, rolls: int, chance: float) -> float:
            return chance ** at * (1 - chance) if at < rolls else chance ** rolls

        return [{"plant": row, **{f"e{column}": odds(row, picks.row_rolls, picks.row_chance)
                                  * odds(column, picks.column_rolls, picks.column_chance)
                                  for column in range(picks.column_rolls + 1)}}
                for row in range(picks.row_rolls + 1)]

    def tip_rows(self) -> list[dict[str, Any]]:
        return [{"number": at, "tip": _said(str(one.text))}
                for at, one in enumerate(self.source.repo(GamingPaletteTipRepo).as_list, start=1)]
