"""Draft the Pack Mule Crafter Guide section from the anvil recipes: read-only, writes a local file.

    python .claude/scratch/W60/pack_mule_guide.py <out.wiki>

Two lists of recipes in craft order, each stopping when the count of distinct items crafted
(a recipe and every recipe it takes as an ingredient) reaches the last tier. A name is linked
only where the wiki has that page.
"""

from __future__ import annotations

import sys

sys.path.insert(0, ".")

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.misc.pack_mule_resets import PACK_MULE_RESETS
from idleonwikibot.repos.item.anvil_recipe_repo import AnvilRecipeRepo
from idleonwikibot.repos.misc.task_repo import TaskRepo
from idleonwikibot.repos.published import published
from idleonwikibot.repos.version import Version

VERSION = "1.22"


def main(out: str) -> None:
    source = Source.for_version(Version(VERSION))
    recipes = dict(source.repo(AnvilRecipeRepo).items())
    tiers = [int(t) for t in task_tiers(source)]
    resets = source.repo(published(PACK_MULE_RESETS)).row()
    assert resets is not None

    def raw(key: str) -> list[tuple[str, int]]:
        one = recipes[key]
        parts = one.detailed_recipe.totals if one.detailed_recipe else one.components
        return [(c.item, c.quantity) for c in parts]

    def cost(key: str) -> int:
        return sum(q for _, q in raw(key))

    def made(key: str) -> list[str]:
        """The recipes ``key`` takes as ingredients, deepest first."""
        out: list[str] = []
        for c in recipes[key].components:
            if c.item in recipes and c.item != key:
                out += [x for x in made(c.item) + [c.item] if x not in out]
        return out

    def run(order: list[str]) -> list[str]:
        crafted: list[str] = []
        for key in order:
            for one in [*made(key), key]:
                if one not in crafted:
                    crafted.append(one)
            if len(crafted) >= tiers[-1]:
                break
        return crafted

    names = {key: str(one.display_name or key) for key, one in recipes.items()}
    wanted = sorted({names[k] for k in recipes} | {source.item_name(c) for k in recipes for c, _ in raw(k)})
    existing = pages_that_exist(wanted)
    lists = [
        ("Fewest Materials", "ordered by the number of raw materials each recipe takes in all, ",
         lambda k: (cost(k), recipes[k].level_req_to_craft, names[k])),
        ("Lowest Level First", "ordered by the Smithing level each recipe needs, ",
         lambda k: (recipes[k].level_req_to_craft, cost(k), names[k])),
    ]
    runs = [(title, how, run(sorted(recipes, key=key))) for title, how, key in lists]
    text = [header(tiers, [(title, needed(crafted, recipes, tiers)) for title, _how, crafted in runs])]
    for title, how, crafted in runs:
        text.append(table(title, how, crafted, recipes, names, raw, tiers, existing, source))
    open(out, "w", encoding="utf8").write("\n".join(text))
    print(f"{len(runs)} lists; resets: {resets.handlers}")


def task_tiers(source: Source) -> list[str]:
    row = source.repo(TaskRepo).get("Pack Mule Crafter")
    assert row is not None
    return [str(int(t)) for t in row.thresholds if t is not None]


def pages_that_exist(titles: list[str]) -> set[str]:
    wiki = Wiki(DEFAULT_API)
    found: set[str] = set()
    for at in range(0, len(titles), 50):
        chunk = titles[at:at + 50]
        got = wiki._call({"action": "query", "format": "json", "titles": "|".join(chunk)})
        for page in got["query"]["pages"].values():
            if "missing" not in page and "invalid" not in page:
                found.add(page["title"])
    return found


def link(name: str, existing: set[str]) -> str:
    return f"[[{name}]]" if name in existing else name


def needed(crafted: list[str], recipes: dict, tiers: list[int]) -> list[int]:  # type: ignore[type-arg]
    """The Smithing level the recipes up to each tier need."""
    out, level = [], 0
    for count, key in enumerate(crafted, 1):
        level = max(level, recipes[key].level_req_to_craft)
        if count in tiers:
            out.append(level)
    return out


def header(tiers: list[int], levels: list[tuple[str, list[int]]]) -> str:
    lines = [
        "==Pack Mule Crafter Guide==",
        "''Worked out from the game's anvil recipes; the game does not list these.''",
        "",
        "The [[#Pack Mule Crafter|Pack Mule Crafter]] task counts the different items crafted. Its ten levels need "
        + ", ".join(str(t) for t in tiers[:-1]) + f" and {tiers[-1]} of them. The task's text adds that the "
        "Storage Chest, leaving town and dropping items are not allowed. In the game's code the count goes back to "
        "zero when the Storage Chest is opened and when an item is crafted with Quick Craft, and it shows 0 after "
        "any item that is not a card is picked up, until the next new item is crafted. An ingredient that is itself "
        "an anvil recipe is crafted first, and counts as an item.",
        "",
        "Each list below is in the order to craft, and stops at the last level's count.",
        "",
        '{| class="wikitable"',
        "! Level !! Items !! " + " !! ".join(f"Smithing Level, {title}" for title, _ in levels),
    ]
    for at, tier in enumerate(tiers):
        lines += ["|-", f"| {at + 1} || {tier} || " + " || ".join(str(lv[at]) for _t, lv in levels)]
    lines.append("|}")
    return "\n".join(lines)


def table(title, how, crafted, recipes, names, raw, tiers, existing, source):  # type: ignore[no-untyped-def]
    lines = [f"==={title}===", f"Recipes {how}stopping when the count reaches {tiers[-1]}.",
             '{| class="wikitable"', "! # !! Item !! Smithing Level !! Materials"]
    level_needed, tier = 0, 0
    for count, key in enumerate(crafted[: tiers[-1]], 1):
        level_needed = max(level_needed, recipes[key].level_req_to_craft)
        mats = ", ".join(f"{{{{Numdisplay|{q}}}}}x {link(source.item_name(m), existing)}" for m, q in raw(key))
        lines += ["|-", f"| {count} || {link(names[key], existing)} || {recipes[key].level_req_to_craft} || {mats}"]
        while tier < len(tiers) and count >= tiers[tier]:
            lines += ["|- style=\"font-weight:bold\"",
                      f"| colspan=\"4\" | Level {tier + 1}: {tiers[tier]} items, Smithing level {level_needed}"]
            tier += 1
    lines.append("|}")
    lines += totals(crafted[: tiers[-1]], recipes, source, existing, title)
    return "\n".join(lines)


def totals(crafted, recipes, source, existing, title):  # type: ignore[no-untyped-def]
    """The raw materials the whole list takes, each summed once over the crafts.

    A recipe is crafted as many times as its parents ask for it (at least once, to count it); an
    ingredient that is not a recipe is a raw material. The list is deepest first, so walking it
    backwards meets every recipe before the recipes it takes.
    """
    demand: dict[str, int] = {}
    raw: dict[str, int] = {}
    for key in reversed(crafted):
        crafts = max(1, demand.get(key, 0))
        for c in recipes[key].components:
            if c.item in recipes:
                demand[c.item] = demand.get(c.item, 0) + crafts * c.quantity
            else:
                raw[c.item] = raw.get(c.item, 0) + crafts * c.quantity
    lines = [f"====Materials, {title}====", '{| class="wikitable sortable"', "! Material !! Quantity"]
    for item, quantity in sorted(raw.items(), key=lambda one: (-one[1], source.item_name(one[0]))):
        lines += ["|-", f"| {link(source.item_name(item), existing)} || {quantity:,}"]
    lines.append("|}")
    print(f"  {len(crafted)} items, {len(raw)} materials, {sum(raw.values()):,} units")
    return lines


if __name__ == "__main__":
    main(sys.argv[1])
