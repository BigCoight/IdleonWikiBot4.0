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
- **A map entered**: a scene's ``init`` setting ``AnvilCraftStatus[tab][recipe] = 0``,
  the scene ``scripts.SceneEvents_<id>``.

Each is found from a name or string its code holds and read on the syntax tree;
a giver is the condition that ends last in the code before its drop.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.world_1.anvil.anvil_unlocks_reader import AnvilRecipeUnlocks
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


ANVIL_RECIPE_UNLOCKS = Fact(
    name="anvil_recipe_unlocks",
    at=WHOLE_FILE,
    about="the anvil recipes the code unlocks: dropped, bought, dreamt, at a tab's start, by crafting, an achievement or a map",
    read=AnvilRecipeUnlocks(),
    gives=AnvilRecipeUnlocksRecord,
    place=Place("Anvil"),
)
