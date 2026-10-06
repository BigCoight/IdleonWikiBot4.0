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
"""

from __future__ import annotations

import math
import re

from tree_sitter import Node

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

ACS = 'a.engine.getGameAttribute("AnvilCraftStatus")'
DROP = re.compile(
    r'_customBlock_DropSomething\("SmithingRecipes(\d+)",0,'
    r'(?:(\d+)|Math\.round\((\d+)\+(\w)\+Math\.floor\(\4/3\)\))[,)]'
)
LOOP = re.compile(r'for\(\w=0;(\d+)>\w;\)\w=\w\+\+,[^;]{0,120}$')
QUEST = re.compile(r'"(\w+)"==e&&(\d+)==t')
MONSTER = re.compile(r'"(\w+)"==n\.__cast\(e\.behaviors\.getBehavior\("ActorEvents_1"\),B\)\._MonsterType')
ITEM = re.compile(r'"(\w+)"==""\+h\.string\(a\.engine\.getGameAttribute\("InventoryOrder"\)\[[^\]]+\]\)\?1==c\.randomInt\(1,(\d+)\)')
MERIT = re.compile(
    r'(\d+)==a\.engine\.getGameAttribute\("Tasks"\)\[2\]\[0\|c\.asNumber\(this\._GenINFO\[2\]\)\]'
    r'\[0\|this\._TriggerNUM\]\?' + re.escape(ACS) + r'\[(\d+)\]\[(\d+)\]=0'
    r'|' + r'&&\(' + re.escape(ACS) + r'\[(\d+)\]\[(\d+)\]=0\)\)'
)
WORLD = re.compile(r'(\d+)==this\._GenINFO\[2\]')
DREAM = re.compile(
    r'-1==c\.asNumber\(a\.engine\.getGameAttribute\("WeeklyBoss"\)\.h\.d_(\d+)\)&&\(' + re.escape(ACS) + r'\[(\d+)\]\[(\d+)\]=0\)'
)
#: How far before a call its condition is looked for.
REACH = 700
STARTS = re.compile(r'(\d)==this\._DummyNumber(?:\?|&&)([^?]+)\?this\._dummyList\.push\(Math\.max\(0,')
OPENS = re.compile(
    r'\d>' + re.escape(ACS) + r'\.length\?' + re.escape(ACS) + r'\.push\(\[\]\):' + re.escape(ACS) + r'\[(\d)\]=\[\]([^}]*)'
)
SET = r'{acs}\[{tab}\]\[(\d+)\]=0'
SPAN = r'(\d+)>(\w);\)(\w)=\2\+\+,{acs}\[{tab}\]\[(\d+)\+\3\]=0'
CRAFTED = re.compile(r'(\d)==this\._ItemToCraftID\[0\]&&-1==c\.getCurrentSceneName\(\)\.indexOf\("Tutorial"\)&&\(')
NEXT = re.compile(r'(\d+)==this\._ItemToCraftID\[1\]&&\(')
RAISED = re.compile(re.escape(ACS) + r'\[(\d)\]\[(\d+)\]=Math\.max\(0,')
ACHIEVED = re.compile(r'(\d+)==e\?' + re.escape(ACS) + r'\[(\d)\]\[(\d+)\]=2')
INIT = re.compile(r'init:function\(\)\{')
#: A class's name, written before its methods: the last one before a method owns it.
OWNER = re.compile(r'__name__="scripts\.(Scene|Actor)Events_(\d+)"')
UNLOCKED = re.compile(re.escape(ACS) + r'\[(\d)\]\[(\d+)\]=0')
#: What the loader's condition may hold once its recipe is put in: digits, comparisons, ``&&``, ``||``, brackets.
CONDITION = re.compile(r'[\d\s()<>=!&|]*')
#: How far before a method its class's name is looked for.
OWNER_REACH = 200_000
#: Past the last recipe any tab has.
RECIPES = 200


def _giver(before: str) -> dict[str, object]:
    """The nearest condition before a drop: a quest, a monster, or an item."""
    found: list[tuple[int, dict[str, object]]] = []
    for m in QUEST.finditer(before):
        found.append((m.end(), {"by": "quest", "name": m.group(1), "quest": int(m.group(2))}))
    for m in MONSTER.finditer(before):
        found.append((m.end(), {"by": "monster", "name": m.group(1)}))
    for m in ITEM.finditer(before):
        found.append((m.end(), {"by": "item", "name": m.group(1), "chance": 1 / int(m.group(2))}))
    if not found:
        raise FactNotFound("a recipe drop with no quest, monster or item before it")
    return max(found, key=lambda one: one[0])[1]


def _holds(condition: str, name: str, value: int) -> bool:
    """Whether the loader's condition on its recipe variable holds for one recipe."""
    text = re.sub(rf"\b{name}\b", str(value), condition)
    if not CONDITION.fullmatch(text):
        raise FactNotFound(f"a start-of-tab condition the reader cannot evaluate: {condition!r}")
    python = text.replace("&&", " and ").replace("||", " or ")
    return bool(eval(python, {"__builtins__": {}}))  # noqa: S307 -- digits and comparisons only, checked above


def _balanced(text: str, start: int) -> str:
    """The bracketed group that opens just before ``start``."""
    depth = 1
    for at in range(start, len(text)):
        if text[at] == "(":
            depth += 1
        elif text[at] == ")":
            depth -= 1
            if depth == 0:
                return text[start:at]
    raise FactNotFound("an unbalanced bracket in the crafting chain")


def _starts(text: str) -> dict[int, set[int]]:
    """Each tab's recipes unlocked from the start: the loader's tabs and each opened tab."""
    found: dict[int, set[int]] = {}
    for m in STARTS.finditer(text):
        condition = m.group(2)
        names = set(re.findall(r"[a-z_]\w*", condition))
        if len(names) != 1:
            raise FactNotFound(f"a start-of-tab condition over {sorted(names)}: {condition!r}")
        name = names.pop()
        found.setdefault(int(m.group(1)), set()).update(d for d in range(RECIPES) if _holds(condition, name, d))
    acs = re.escape(ACS)
    for m in OPENS.finditer(text):
        tab, body = int(m.group(1)), m.group(2)
        recipes = {int(one) for one in re.findall(SET.format(acs=acs, tab=tab), body)}
        for span in re.finditer(SPAN.format(acs=acs, tab=tab), body):
            recipes.update(int(span.group(4)) + i for i in range(int(span.group(1))))
        found.setdefault(tab, set()).update(recipes)
    return found


def _crafted(text: str) -> list[dict[str, int]]:
    """Each recipe the anvil unlocks when the one named before it is crafted."""
    out: list[dict[str, int]] = []
    for m in CRAFTED.finditer(text):
        tab = int(m.group(1))
        chain = _balanced(text, m.end())
        steps = list(NEXT.finditer(chain))
        for at, step in enumerate(steps):
            end = steps[at + 1].start() if at + 1 < len(steps) else len(chain)
            out.extend({"tab": int(raised.group(1)), "recipe": int(raised.group(2)),
                        "after_tab": tab, "after": int(step.group(1))}
                       for raised in RAISED.finditer(chain, step.end(), end))
    return out


def _entered(text: str) -> list[dict[str, int]]:
    """Each recipe a scene's ``init`` unlocks, with the scene's id."""
    out: list[dict[str, int]] = []
    for m in INIT.finditer(text):
        nested = text.find("function(", m.end())
        body = text[m.end():nested if nested != -1 else len(text)]
        unlocks = list(UNLOCKED.finditer(body))
        if not unlocks:
            continue
        owners = list(OWNER.finditer(text, max(0, m.start() - OWNER_REACH), m.start()))
        owner = owners[-1] if owners else None
        if owner is None or owner.group(1) != "Scene":
            raise FactNotFound("an init that unlocks a recipe outside a scene")
        out.extend({"tab": int(one.group(1)), "recipe": int(one.group(2)), "scene": int(owner.group(2))}
                   for one in unlocks)
    return out


def read_anvil_recipe_unlocks(root: Node, source: bytes) -> Record:
    """``{"drops": [{tab, recipes, by, name, ...}], "merit": [{world, tab, recipes}], "dreams": [{tab, recipe, dream}],
    "starts": [{tab, recipes}], "crafted": [{tab, recipe, after_tab, after}],
    "achievements": [{tab, recipe, achievement}], "scenes": [{tab, recipe, scene}]}``.

    Tabs and recipes are from 0; a dream is numbered from 1, as the Equinox shows
    it; an achievement is its row in ``RegAchieves``.

    Raises:
        FactNotFound: If a drop's recipe or giver cannot be read, or no Merit Shop chain is found.
    """
    text = source.decode("utf-8", "replace")
    drops = []
    for m in DROP.finditer(text):
        before = text[max(0, m.start() - REACH):m.start()]
        if m.group(2) is not None:
            recipes = [int(m.group(2))]
        else:
            loop = LOOP.search(before)
            if loop is None:
                raise FactNotFound(f"recipe drop {m.group(0)!r} computes its recipe outside a loop")
            base = int(m.group(3))
            recipes = [round(base + s + math.floor(s / 3)) for s in range(int(loop.group(1)))]
        drops.append({"tab": int(m.group(1)) - 1, "recipes": recipes, **_giver(before)})
    merit: dict[tuple[int, int], list[int]] = {}
    for chain in re.finditer(r"5==this\._TriggerNUM&&\((?:[^()]|\([^()]*(?:\([^()]*\)[^()]*)*\))*\)", text):
        world_at = list(WORLD.finditer(text, max(0, chain.start() - 6000), chain.start()))
        world = int(world_at[-1].group(1)) if world_at else 0
        for m in MERIT.finditer(chain.group(0)):
            tab, recipe = (m.group(2), m.group(3)) if m.group(2) else (m.group(4), m.group(5))
            merit.setdefault((world, int(tab)), []).append(int(recipe))
    dreams = [{"tab": int(m.group(2)), "recipe": int(m.group(3)), "dream": int(m.group(1)) + 1} for m in DREAM.finditer(text)]
    starts = _starts(text)
    if not drops or not merit or not starts:
        raise FactNotFound(f"{len(drops)} recipe drops, {len(merit)} Merit Shop chains and {len(starts)} starting tabs")
    return {
        "drops": drops,
        "merit": [{"world": world, "tab": tab, "recipes": recipes} for (world, tab), recipes in sorted(merit.items())],
        "dreams": dreams,
        "starts": [{"tab": tab, "recipes": sorted(recipes)} for tab, recipes in sorted(starts.items())],
        "crafted": _crafted(text),
        "achievements": [{"tab": int(m.group(2)), "recipe": int(m.group(3)), "achievement": int(m.group(1))}
                         for m in ACHIEVED.finditer(text)],
        "scenes": _entered(text),
    }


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
    read=read_anvil_recipe_unlocks,
    gives=AnvilRecipeUnlocksRecord,
)
