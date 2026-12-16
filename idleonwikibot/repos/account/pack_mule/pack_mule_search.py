"""Choosing the anvil recipes of a Pack Mule Crafter list that needs the fewest materials.

A list is a set of recipes, closed under the recipes they take as ingredients, whose crafted items
number at least the task's last threshold. Of the lists that can be made it is chosen to need the
fewest different raw materials and, among those, the smallest quantity of any one material (the
largest stack to carry). The search is a heuristic, not a proof: the materials are dropped one at a
time, each the one that costs the fewest craftable recipes, from several random orders, and the
recipes of what remains are thinned from the largest stack.
"""

from __future__ import annotations

import random
from collections.abc import Callable
from dataclasses import dataclass


@dataclass(frozen=True)
class Recipe:
    """A recipe as the search sees it: its tab (from 1), and the items it takes with their quantities."""

    tab: int
    level: int
    components: tuple[tuple[str, int], ...]


@dataclass(frozen=True)
class Choice:
    """A list's recipes, and what it takes."""

    recipes: frozenset[str]
    totals: dict[str, int]

    @property
    def materials(self) -> int:
        return len(self.totals)

    @property
    def stack(self) -> int:
        return max(self.totals.values(), default=0)


def available(recipes: dict[str, Recipe], max_tab: int, hard: frozenset[str]) -> frozenset[str]:
    """The recipes that can be crafted: on a tab up to ``max_tab``, not hard, and taking nothing hard
    nor a recipe that cannot be crafted."""
    ok = {key for key, one in recipes.items() if one.tab <= max_tab and key not in hard}
    changed = True
    while changed:
        changed = False
        for key in sorted(ok):
            for item, _quantity in recipes[key].components:
                if item in hard or (item in recipes and item not in ok):
                    ok.discard(key)
                    changed = True
                    break
    return frozenset(ok)


def made(recipes: dict[str, Recipe], key: str) -> frozenset[str]:
    """Every recipe ``key`` takes as an ingredient, however deep."""
    out: set[str] = set()
    for item, _quantity in recipes[key].components:
        if item in recipes and item != key and item not in out:
            out.add(item)
            out |= made(recipes, item)
    return frozenset(out)


def leaves(recipes: dict[str, Recipe], key: str) -> frozenset[str]:
    """The raw materials ``key`` and the recipes it needs take."""
    out = {item for item, _quantity in recipes[key].components if item not in recipes}
    for inner in made(recipes, key):
        out |= {item for item, _quantity in recipes[inner].components if item not in recipes}
    return frozenset(out)


def totals(recipes: dict[str, Recipe], crafted: frozenset[str]) -> dict[str, int]:
    """The raw materials of crafting every recipe of ``crafted`` once, and again for each time a
    recipe after it takes one: a recipe is crafted as many times as the others take it, and at least once.

    ``crafted`` is closed under ingredients, so a recipe's takers are all in it.
    """
    def deepest_first(key: str) -> tuple[int, str]:
        return -len(made(recipes, key)), key

    order = sorted(crafted, key=deepest_first)
    demand: dict[str, int] = {}
    raw: dict[str, int] = {}
    for key in order:
        crafts = max(1, demand.get(key, 0))
        for item, quantity in recipes[key].components:
            if item in recipes:
                demand[item] = demand.get(item, 0) + crafts * quantity
            else:
                raw[item] = raw.get(item, 0) + crafts * quantity
    return raw


def choose(
    recipes: dict[str, Recipe], max_tab: int, hard: frozenset[str], target: int, tries: int = 40
) -> Choice | None:
    """The list of ``target`` crafted items that needs the fewest materials, then the smallest stack.

    Returns:
        ``None`` where fewer than ``target`` items can be crafted at all.
    """
    pool = available(recipes, max_tab, hard)
    if len(pool) < target:
        return None
    reads = {key: leaves(recipes, key) for key in pool}
    needs = {key: made(recipes, key) for key in pool}
    best: Choice | None = None
    rng = random.Random(0)
    for attempt in range(tries):
        kept = _fewest_materials(pool, reads, target, rng if attempt else None)
        feasible = frozenset(key for key in pool if reads[key] <= kept)
        picked = _thinned(recipes, feasible, needs, target)
        found = Choice(picked, totals(recipes, picked))
        if best is None or (found.materials, found.stack) < (best.materials, best.stack):
            best = found
    return best


def _fewest_materials(
    pool: frozenset[str], reads: dict[str, frozenset[str]], target: int, rng: random.Random | None
) -> frozenset[str]:
    """The materials left after dropping each one whose loss costs the fewest craftable recipes, while
    ``target`` recipes stay craftable. ``rng`` breaks ties in a random order; none, by name."""
    kept: set[str] = set()
    for one in reads.values():
        kept |= one
    feasible = set(pool)
    while True:
        loss = dict.fromkeys(kept, 0)
        for key in feasible:
            for item in reads[key]:
                loss[item] += 1
        choices = [item for item in kept if len(feasible) - loss[item] >= target]
        if not choices:
            return frozenset(kept)
        least = min(loss[item] for item in choices)
        ties = sorted(item for item in choices if loss[item] == least)
        drop = rng.choice(ties) if rng is not None else ties[0]
        kept.discard(drop)
        feasible = {key for key in feasible if drop not in reads[key]}


def _thinned(
    recipes: dict[str, Recipe], feasible: frozenset[str], needs: dict[str, frozenset[str]], target: int
) -> frozenset[str]:
    """``feasible`` thinned to ``target`` recipes, removing from the largest stack first; a recipe another
    recipe takes as an ingredient stays."""
    chosen = set(feasible)
    while len(chosen) > target:
        taken = {inner for key in chosen for inner in needs[key]}
        current = totals(recipes, frozenset(chosen))
        removable = [key for key in chosen if key not in taken]
        for item in sorted(current, key=_largest_first(current)):
            using = [key for key in removable if any(name == item for name, _quantity in recipes[key].components)]
            if using:
                chosen.discard(max(using, key=_most_of(recipes, item)))
                break
        else:
            chosen.discard(sorted(removable)[0])
    return frozenset(chosen)


def _quantity_of(recipe: Recipe, item: str) -> int:
    return sum(quantity for name, quantity in recipe.components if name == item)


def _most_of(recipes: dict[str, Recipe], item: str) -> Callable[[str], tuple[int, str]]:
    """A sort key: the recipe taking the most of ``item``, then by name."""

    def key(name: str) -> tuple[int, str]:
        return _quantity_of(recipes[name], item), name

    return key


def _largest_first(totals: dict[str, int]) -> Callable[[str], tuple[int, str]]:
    """A sort key: the largest stack first, then by name."""

    def key(item: str) -> tuple[int, str]:
        return -totals[item], item

    return key
