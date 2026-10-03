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
"""

from __future__ import annotations

import math
import re

from tree_sitter import Node

from idleonwikibot.core.extract.facts import Fact, FactNotFound, Record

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


def read_anvil_recipe_unlocks(root: Node, source: bytes) -> Record:
    """``{"drops": [{tab, recipes, by, name, ...}], "merit": [{world, tab, recipes}], "dreams": [{tab, recipe, dream}]}``.

    Tabs and recipes are from 0; a dream is numbered from 1, as the Equinox shows it.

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
    if not drops or not merit:
        raise FactNotFound(f"{len(drops)} recipe drops and {len(merit)} Merit Shop chains")
    return {
        "drops": drops,
        "merit": [{"world": world, "tab": tab, "recipes": recipes} for (world, tab), recipes in sorted(merit.items())],
        "dreams": dreams,
    }


ANVIL_RECIPE_UNLOCKS = Fact(
    name="anvil_recipe_unlocks",
    block=None,
    about="the anvil recipes the code unlocks: dropped by a quest, monster or item, or bought in a Merit Shop",
    read=read_anvil_recipe_unlocks,
)
