"""``Module:Cooking/data.json``: Cooking's meals, recipes, ribbons and kitchens.

- **Meals** (`CookingMealRepo`): each meal in the game's order, with its bonus text,
  amount per level and flavour text.
- **Spices** (`CookingSpiceRepo`): each spice's index, the territory row that
  forages it and that territory's battle name, by which the wiki's notes name
  the territory.
- **Recipes** (`CookingRecipeRepo`): each meal a table can unlock and its three
  best spice combinations (by chance, by fire, by earliest spices), each with
  its spices, fire and chance before bonuses.
- **Ribbons** (`CookingRibbonRepo`): every rank's multiplier alone, with the
  Emperor set, with the Equinox dream, with both, and with the Jelly Operator
  bonus too, and the rank-1 ribbons it takes; ``ribbonBonuses`` holds the
  game's text for each of the three.
- **Kitchens** (`CookingKitchenFacts`): each kitchen in unlock order, its coin
  cost (none for the first) and the spice each of its three upgrades costs.
- **Meal levels** (`CookingMealLevelCostRepo`): from the level a meal starts at
  (1) to the highest it reaches, the meals each level-up costs and the running
  total from level 1, with no reductions; ``mealLevelFormula`` is a level-up
  from level ``L`` as a formula, for a calculator. Entry ``i`` is the step from level
  ``i`` to ``i + 1``.

Every table is declared; the meal levels are a board of plates. A spice is
drawn by the wiki's name for the territory that forages it (Data:Breeding
Notes), a renamed meal by its Meals note.
"""

from __future__ import annotations

import math
from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Noted
from idleonwikibot.core.wiki.cost_formula import check
from idleonwikibot.core.wiki.part import Part
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import AtLevel, Board, Subject, Table
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.world4.cooking_kitchen_facts import CookingKitchenFacts
from idleonwikibot.repos.world4.cooking_meal_level_cost_repo import (
    CookingMealLevelCostRepo,
)
from idleonwikibot.repos.world4.cooking_meal_repo import CookingMealRepo
from idleonwikibot.repos.world4.cooking_recipe_repo import CookingRecipeRepo
from idleonwikibot.repos.world4.cooking_ribbon_repo import CookingRibbonRepo
from idleonwikibot.repos.world4.cooking_spice_repo import CookingSpiceRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


#: A meal's level-up from level ``L``, with no reductions: the game's
#: ``CookingMenuMealCosts``, the same for every meal.
MEAL_LEVEL_FORMULA = check(
    "pow(10, 22 * floor((L + 1000) / 1111)) * (10 + L + pow(L, 2)) * pow(1.2 + 0.05 * L, L)"
    " * pow(1 + 0.4 * floor((L + 1000) / 1111), L)"
)


def _meal_levels(source: Source) -> list[dict[str, Any]]:
    """Each level-up from level 1, its cost and the total paid since level 1."""
    out, total = [], 0.0
    for one in source.repo(CookingMealLevelCostRepo).as_list:
        if one.level < 1:
            continue
        total += float(one.cost)
        out.append({"level": one.level, "cost": one.cost, "total": total})
    return out


def _meals(source: Source) -> list[dict[str, Any]]:
    return [
        {"name": said(one.name), "text": said(one.bonus_text), "per_level": one.bonus_qty,
         "flavour": said(one.description)}
        for one in source.repo(CookingMealRepo).as_list
    ]


def _times(value: float) -> float:
    """A multiplier as the page writes it: to two decimals."""
    return math.floor(value * 100 + 0.5) / 100


#: A spice as the page draws it, by the territory that forages it: the game names
#: neither, and the territory's name is the wiki's, a note on Data:Breeding Notes
#: by the territory's battle name.
BREEDING_NOTES = "Data:Breeding Notes"

#: The three combinations a recipe row compares, by the field naming each.
COMBOS = ("luck", "fire", "earliest")


def _recipe_columns() -> list[Part]:
    columns: list[Part] = [col.template(None, "Icons", "{meal}", text="{meal}", id="meal",
                                        noted=Noted("name", table="meals", key="meal", page="Data:Cooking Notes"))]
    for name in COMBOS:
        columns += [
            col.amount(None, f"{name}_fire", id=f"{name}Fire"),
            col.chance(None, f"{name}_chance", id=f"{name}Luck"),
            col.list_of(None, f"{name}_spices", col.template(
                None, "Spice", "{fight}", field="fight",
                noted=Noted("territory", table="territories", key="fight", page=BREEDING_NOTES,
                            format="{{Spice|{}}}")), id=f"{name}Spices", sep="<br/>"),
        ]
    return columns


def _upgrade(head: str, field: str) -> Part:
    """A kitchen upgrade's spice; ``Spice N`` where the wiki names no territory."""
    return col.plain(head, f"{field}_fallback", id=field, noted=Noted("territory", table="territories",
                     key=f"{field}_fight", page=BREEDING_NOTES, format="{{Spice|{}}}"))


class Cooking(Subject):
    """Cooking's meals, recipes, ribbons, kitchens and meal levels."""

    meals = Table(
        "meal_rows", key="name", caption="Meals", collapsible=True,
        columns=[
            col.template("Name", "Icons", "{name}", text="{name}", id="name"),
            col.text("Effect", "text", id="effect", fill={"{": col.per_level(field="per_level")}),
            col.text("Flavor Text", "flavour"),
        ],
    )
    # Every meal a table can unlock and three spice combinations for it, from the
    # game's own rule: the highest chance, the lowest fire, and the earliest
    # spices. A chance is the table's roll before its luck and fire levels. A
    # meal the game renamed is drawn by its Meals note. Compared across: a table.
    recipes = Table(
        "recipe_rows", key="meal", caption="Unlocking Recipes", form="table", head=False, notes=False,
        class_name="wikitable mw-collapsible mw-uncollapsed",
        head_rows=["! rowspan='2' | Meal Name !! colspan='3' | Best recipe by Luck !! colspan='3' | Best recipe by "
                   "Fire Time !! colspan='3' | Recipe for the Earliest Chance",
                   "! " + " !! ".join(["Fire Requirement !! Luck !! Spice Combo"] * 3)],
        columns=_recipe_columns(),
    )
    # Every ribbon rank: the multiplier alone, the step from the rank before, the
    # rank-1 ribbons it merges from, and with each of the three bonuses the game
    # adds. Read down by rank: a table.
    ribbons = Table(
        "ribbon_rows", key="rank", caption="Ribbon Multipliers By Rank", form="table", collapsed=True, notes=False,
        style="width:100%; table-layout:fixed; text-align:center",
        columns=[
            col.picture("Rank", file="Ribbon Rank {rank}.png", name="rank_label", sep="<br>", id="rank"),
            col.amount("Multiplier", "base", after="x"),
            col.amount("Bonus Compared to Rank Before", "step", after="x", empty=""),
            col.number("Rank 1 Ribbons Required", "ones", commas=True, empty=""),
            col.amount(lambda rows: rows[0]["emperor_head"] if rows else "", "emperor", after="x"),
            col.amount(lambda rows: rows[0]["equinox_head"] if rows else "", "equinox", after="x"),
            col.amount("With Emperor Set and Equinox", "both", after="x"),
            col.amount(lambda rows: rows[0]["all_head"] if rows else "", "all", after="x"),
        ],
    )
    kitchens = Table(
        "kitchen_rows", key="kitchen", caption="Table Upgrades", form="table", notes=False,
        columns=[
            col.number("Unlock Order", "order", format="%d"),
            col.coins("Unlock Cost", "coin_cost", id="cost", format="%d", empty="Initially Unlocked"),
            _upgrade("Speed Upgrade", "speed"), _upgrade("Fire Upgrade", "fire"), _upgrade("Luck Upgrade", "luck"),
        ],
    )
    # A card per meal level, ten to a row. Level 1 is where a meal starts and
    # costs nothing; a plate's name is the wiki's (a note's name=, by the
    # plate's number). Any level, from the bot's formula, in the box over it.
    plates = Board(
        "plate_rows", key="plate", row="row", column="column", label="level", id="meal-levels",
        caption="Meal Level Requirements", columns=10, notes=True,
        at_level=AtLevel("mealLevel", "Meal LV", (("Cost", f"atlevel(L - 1, {MEAL_LEVEL_FORMULA})"),
                                                  ("Total", f"sumlevels(1, L, {MEAL_LEVEL_FORMULA})"))),
        body=[
            col.picture(file="CookingPlate{plate}.png"),
            col.plain(field="level", before="'''Lvl ", after="'''"),
            col.plain(noted=Noted("name")),
            col.plain(field="cost_label", after=": ", then=[col.amount(field="cost", empty="—")]),
            col.plain(field="total_label", after=": ", then=[col.amount(field="total", empty="—")]),
        ],
    )

    def call_for(self, function: str, args: str, page: str | None = None) -> tuple[str, str]:
        """The meal levels' board is ``plates``, as its notes name it."""
        return ("plates", args) if function == "levels" else (function, args)

    def meal_rows(self) -> list[dict[str, Any]]:
        return _meals(self.source)

    def recipe_rows(self) -> list[dict[str, Any]]:
        meals = _meals(self.source)
        spices = list(self.source.repo(CookingSpiceRepo).as_list)
        out = []
        for one in self.source.repo(CookingRecipeRepo).as_list:
            row: dict[str, Any] = {"meal": meals[one.meal]["name"] if one.meal < len(meals) else f"Meal {one.meal}"}
            for name, found in zip(COMBOS, (one.best_luck, one.best_fire, one.earliest), strict=True):
                row[f"{name}_fire"] = found.fire if found else None
                row[f"{name}_chance"] = found.chance if found else None
                row[f"{name}_spices"] = [{"fight": said(spices[index].fight)} for index in found.spices] if found else []
            out.append(row)
        return out

    def ribbon_rows(self) -> list[dict[str, Any]]:
        repo = self.source.repo(CookingRibbonRepo)
        texts = repo.bonus_texts or {}

        def head(text: str, tip: str | None) -> str:
            return text + (f"{{{{Tooltip|{tip}|*}}}}" if tip else "")

        out, before = [], None
        for one in repo.as_list:
            out.append({
                "rank": one.rank, "rank_label": f"Rank {one.rank}", "base": _times(one.base),
                "step": _times(one.base / before) if before else None,
                "ones": one.rank_ones if one.rank > 1 else None,
                "emperor": _times(one.with_emperor), "equinox": _times(one.with_equinox),
                "both": _times(one.with_both), "all": _times(one.with_all),
                "emperor_head": head("With Emperor Set", texts.get("emperor")),
                "equinox_head": head("With Equinox", texts.get("equinox")),
                "all_head": head("With all three", texts.get("jelly")),
            })
            before = one.base
        return out

    def kitchen_rows(self) -> list[dict[str, Any]]:
        spices = list(self.source.repo(CookingSpiceRepo).as_list)
        out = []
        for one in self.source.repo(CookingKitchenFacts).as_list:
            row: dict[str, Any] = {"kitchen": one.kitchen, "order": one.kitchen + 1, "coin_cost": one.coin_cost}
            for name, index in (("speed", one.speed_spice), ("fire", one.fire_spice), ("luck", one.luck_spice)):
                row[f"{name}_fight"] = said(spices[index].fight) if index < len(spices) else None
                row[f"{name}_fallback"] = f"Spice {index + 1}"
            out.append(row)
        return out

    def plate_rows(self) -> list[dict[str, Any]]:
        steps = [{"cost": None, "total": None}] + _meal_levels(self.source)
        return [
            {"plate": plate, "level": plate + 1, "row": plate // 10, "column": plate % 10,
             "cost": one["cost"], "total": one["total"],
             "cost_label": "{{Tooltip|Cost for this level.|C}}", "total_label": "{{Tooltip|Total cost to this level.|T}}"}
            for plate, one in enumerate(steps)
        ]
