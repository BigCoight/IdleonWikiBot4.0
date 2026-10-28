"""Where the game's code unlocks an anvil recipe, beyond the drop tables and task unlocks.

A recipe is unlocked while ``AnvilCraftStatus[tab][recipe]`` is not -1. The code
sets it two ways this reads:

- **A dropped recipe**: ``_customBlock_DropSomething("SmithingRecipes<tab>", 0,
  <recipe>, ...)``, its third argument the recipe (a literal, or
  ``Math.round(a + s + Math.floor(s / 3))`` over a loop ``for (...; n > s;)``).
  What gives it is the condition before the call: a quest (``"NPC" == e && q ==
  t``), a monster killed (``"<monster>" == ..._MonsterType``), or an item used
  (``"<item>" == ...InventoryOrder[...] ? 1 == randomInt(1, n)``).
- **A Merit Shop purchase**: the task screen's chain ``k == Tasks[2][world][shop
  item] ? AnvilCraftStatus[tab][recipe] = 0 : ...``, the k-th purchase of the
  world's recipe item unlocking that recipe.
- **An Equinox dream**: ``-1 == WeeklyBoss.d_<n> && (AnvilCraftStatus[tab][recipe]
  = 0)``, where ``d_<n>`` is the cloud task whose completion the screen records,
  dream ``n + 1``.
- **The start of a tab**: the loader's ``<tab> == this._DummyNumber ? <condition on
  d> ? push(Math.max(0, ...))`` for tabs 1 to 3, and for a later tab the block that
  opens it (``<n> > AnvilCraftStatus.length ? push([]) : AnvilCraftStatus[tab] =
  []``), its ``AnvilCraftStatus[tab][recipe] = 0`` and ``for(...; n > i;) ...
  [tab][b + i] = 0``.
- **Crafting the recipe before it**: the anvil's ``<tab> == _ItemToCraftID[0] &&
  ... "Tutorial" ... && (<crafted> == _ItemToCraftID[1] && (AnvilCraftStatus[tab][recipe]
  = Math.max(0, ...), ...), ...)``, outside the tutorial.
- **An achievement**: the achievement chain's ``<n> == e ? AnvilCraftStatus[tab][recipe]
  = 2``, ``n`` the achievement's row in ``RegAchieves``.
- **A map entered**: a scene's own code setting ``AnvilCraftStatus[tab][recipe] = 0``,
  the scene ``scripts.SceneEvents_<id>``.

A drop's giver is the test guarding it; a tab opened is read in the code after
the opening, in the block that opens it.
"""

from __future__ import annotations

import math

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal, Name
from idleonwikibot.facts.shapes.collect import Behaviour, Collect
from idleonwikibot.facts.shapes.composite import MemberOf, OneOf
from idleonwikibot.facts.shapes.gathered import Holding, Numbered
from idleonwikibot.facts.shapes.holes import Code, HoleType, Int, Text
from idleonwikibot.facts.shapes.inside import After, Every, Readings
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.facts.shapes.values import dug, maybe, number, rows, table
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class Drop(Model):
    """One of ``AnvilRecipeUnlocksRecord.drops``."""

    tab: int
    recipes: list[int]
    by: str
    name: str
    quest: int | None = None
    chance: float | None = None


class AnvilRecipeUnlocksMerit(Model):
    """One of ``AnvilRecipeUnlocksRecord.merit``."""

    world: int
    tab: int
    recipes: list[int]


class Dream(Model):
    """One of ``AnvilRecipeUnlocksRecord.dreams``."""

    tab: int
    recipe: int
    dream: int


class Start(Model):
    """One of ``AnvilRecipeUnlocksRecord.starts``."""

    tab: int
    recipes: list[int]


class Crafted(Model):
    """One of ``AnvilRecipeUnlocksRecord.crafted``."""

    tab: int
    recipe: int
    after_tab: int
    after: int


class Achievement(Model):
    """One of ``AnvilRecipeUnlocksRecord.achievements``."""

    tab: int
    recipe: int
    achievement: int


class AnvilRecipeUnlocksScene(Model):
    """One of ``AnvilRecipeUnlocksRecord.scenes``."""

    tab: int
    recipe: int
    scene: int


class AnvilRecipeUnlocksRecord(Model):
    """The ``anvil_recipe_unlocks`` record."""

    drops: list[Drop]
    merit: list[AnvilRecipeUnlocksMerit]
    dreams: list[Dream]
    starts: list[Start]
    crafted: list[Crafted]
    achievements: list[Achievement]
    scenes: list[AnvilRecipeUnlocksScene]


#: A recipe's state, and the cell's two indexes.
STATUS = "AnvilCraftStatus[$tab][$recipe]"
CELL: dict[str, HoleType] = {"tab": Int(), "recipe": Int()}
#: Past the last recipe any tab has: how far a start-of-tab test is evaluated. A search limit, not the game's.
RECIPES = 200
#: The loader putting a recipe in at 0 or more.
PUSHED = "this._dummyList.push(max(0, $$$))"

PARTS = {
    # A drop's recipe is a number, or computed in a loop over the drop's count.
    "drops": Collect(
        "DropSomething($tab, 0, $recipe, $$$)",
        {"tab": Numbered("SmithingRecipes", number=True), "recipe": OneOf((
            ("at", "$at", {"at": Int()}), ("computed", "round($base + $s + floor($s / 3))", {"base": Int(), "s": Code()})))},
        anchor=Name("_customBlock_DropSomething"), least=0,
        optional=(("$npc == e", {"npc": Text()}), ("$quest == t", {"quest": Int()}),
                  ("$monster == $_._MonsterType", {"monster": Text()}),
                  ('$item == "" + InventoryOrder[$_]', {"item": Text()}), ("1 == random.randomInt(1, $roll)", {"roll": Int()}),
                  ("$count > $_", {"count": Int()})),
    ),
    # The Merit Shop's chain: the k-th purchase of the world's recipe item unlocks a recipe.
    "merit": Collect("$$$ && 5 == this._TriggerNUM && $chain", {"chain": Every((
        f"$_ == Tasks[2][$_][$_] ? {STATUS} = 0 : $_", f"$_ == Tasks[2][$_][$_] && ({STATUS} = 0)"), CELL)},
        anchor=Name("_TriggerNUM"), optional=(("$world == this._GenINFO[2]", {"world": Int()}),)),
    "dreams": Collect(f"$dream == -1 && ({STATUS} = 0)", {"dream": MemberOf("WeeklyBoss.h", numbered="d_"), **CELL},
                      anchor=Literal("WeeklyBoss"), least=0),
    "loader": Collect((f"$tab == this._DummyNumber ? $loaded ? {PUSHED} : $_ : $_",
                       f"$tab == this._DummyNumber && $loaded ? {PUSHED} : $_"),
                      {"tab": Int(), "loaded": Holding(RECIPES)}, anchor=Literal("AnvilCraftStatus")),
    # A tab opened, then its recipes set, one by one or a run of them in a loop.
    "opened": Collect("$_ > AnvilCraftStatus.length ? AnvilCraftStatus.push([]) : AnvilCraftStatus[$tab] = []",
                      {"tab": Int()}, whole=("after", After(Readings({
                          "sets": Every(f"{STATUS} = 0", CELL, least=0),
                          "spans": Every("for ($$$; $count > $_; ) { AnvilCraftStatus[$tab][$base + $_++] = 0 }",
                                         {"count": Int(), "tab": Int(), "base": Int()}, least=0)}), block=True)),
                      anchor=Literal("AnvilCraftStatus")),
    "crafted": Collect('$tab == this._ItemToCraftID[0] && -1 == engine.getCurrentSceneName().indexOf("Tutorial") && $steps',
                       {"tab": Int(), "steps": Every("$after == this._ItemToCraftID[1] && $sets", {
                           "after": Int(), "sets": Every(f"{STATUS} = max(0, $_)", CELL)})},
                       anchor=Name("_ItemToCraftID"), least=0),
    "achievements": Collect(f"$achievement == e ? {STATUS} = 2 : $_", {"achievement": Int(), **CELL},
                            anchor=Literal("AnvilCraftStatus"), least=0),
    "scenes": Collect(f"{STATUS} = 0", CELL, anchor=Literal("AnvilCraftStatus"), by=Behaviour("scripts.SceneEvents_"),
                      least=0),
}


def _giver(drop: dict[str, Json]) -> dict[str, Json]:
    """Who gives a drop: an item used, a quest step, or a monster killed.

    Raises:
        FactNotFound: If no test guarding it says.
    """
    if drop["item"] is not None and drop["roll"] is not None:
        return {"by": "item", "name": drop["item"], "chance": 1 / number(drop, "roll")}
    if drop["npc"] is not None and drop["quest"] is not None:
        return {"by": "quest", "name": drop["npc"], "quest": drop["quest"]}
    if drop["monster"] is not None:
        return {"by": "monster", "name": drop["monster"]}
    raise FactNotFound("a recipe drop with no quest, monster or item guarding it")


def _drops(parts: dict[str, Json]) -> list[Json]:
    """Each recipe drop: its tab, its recipes and who gives it.

    Raises:
        FactNotFound: If a computed recipe is in no counted loop.
    """
    drops: list[Json] = []
    for one in rows(parts, "drops"):
        recipe = table(one, "recipe")
        if recipe["kind"] == "at":
            recipes: list[Json] = [recipe["at"]]
        elif (count := maybe(one, int, "count")) is not None:
            recipes = [round(number(recipe, "base") + s + math.floor(s / 3)) for s in range(count)]
        else:
            raise FactNotFound("a recipe drop computes its recipe outside a loop")
        drops.append({"tab": dug(one, int, "tab") - 1, "recipes": recipes, **_giver(one)})
    return drops


def _merit(parts: dict[str, Json]) -> list[Json]:
    """Each world's Merit Shop recipes, by tab, in the chain's order."""
    merit: dict[tuple[int, int], list[Json]] = {}
    for one in rows(parts, "merit"):
        world = dug(one, int, "world")
        for cell in rows(one, "chain"):
            merit.setdefault((world, dug(cell, int, "tab")), []).append(cell["recipe"])
    return [{"world": world, "tab": tab, "recipes": recipes} for (world, tab), recipes in sorted(merit.items())]


def _starts(parts: dict[str, Json]) -> list[Json]:
    """Each tab's recipes unlocked from the start: the loader's tabs and each opened tab."""
    found: dict[int, set[int]] = {}
    for one in rows(parts, "loader"):
        found.setdefault(dug(one, int, "tab"), set()).update(dug(at, int) for at in dug(one, list, "loaded"))
    for one in rows(parts, "opened"):
        tab, after = dug(one, int, "tab"), table(one, "after")
        recipes = found.setdefault(tab, set())
        recipes.update(dug(cell, int, "recipe") for cell in rows(after, "sets") if cell["tab"] == tab)
        for span in rows(after, "spans"):
            if span["tab"] == tab:
                recipes.update(range(dug(span, int, "base"), dug(span, int, "base") + dug(span, int, "count")))
    return [{"tab": tab, "recipes": [*sorted(recipes)]} for tab, recipes in sorted(found.items())]


def _record(parts: dict[str, Json]) -> Record:
    drops, merit, starts = _drops(parts), _merit(parts), _starts(parts)
    if not drops or not merit or not starts:
        raise FactNotFound(f"{len(drops)} recipe drops, {len(merit)} Merit Shop chains and {len(starts)} starting tabs")
    return {
        "drops": drops,
        "merit": merit,
        "dreams": [{"tab": one["tab"], "recipe": one["recipe"], "dream": one["dream"]} for one in rows(parts, "dreams")],
        "starts": starts,
        "crafted": [{"tab": cell["tab"], "recipe": cell["recipe"], "after_tab": one["tab"], "after": step["after"]}
                    for one in rows(parts, "crafted") for step in rows(one, "steps") for cell in rows(step, "sets")],
        "achievements": [{"tab": one["tab"], "recipe": one["recipe"], "achievement": one["achievement"]}
                         for one in rows(parts, "achievements")],
        "scenes": [{"tab": cell["tab"], "recipe": cell["recipe"], "scene": int(scene)}
                   for scene, cells in table(parts, "scenes").items() for cell in rows(cells)],
    }


ANVIL_RECIPE_UNLOCKS = Fact(
    name="anvil_recipe_unlocks",
    at=WHOLE_FILE,
    about="the anvil recipes the code unlocks: dropped, bought, dreamt, at a tab's start, by crafting, an achievement or a map",
    read=Join(PARTS, record=_record),
    gives=AnvilRecipeUnlocksRecord,
    place=Place("Anvil"),
)
