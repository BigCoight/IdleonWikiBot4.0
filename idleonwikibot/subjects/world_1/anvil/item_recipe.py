"""``Module:ItemRecipe/data.json``: every anvil recipe and what it takes."""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.cargo_fields import item_field
from idleonwikibot.core.wiki.data_page import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_1.anvil.anvil_recipe_repo import AnvilRecipeRepo

#: The place this page is filed under: ``places.toml``'s system.
PLACE = Place("Anvil")


def item_recipe_data(source: Source, version: str) -> DataPage:
    """Every anvil recipe: its header, and the tree of what it takes.

    Two tables from one page. `recipes` is 410 rows, one per craftable item;
    `steps` is 3,404, one per line of the expanded tree, carrying the `indent`
    that makes it a tree rather than a list.

    **Neither the totals nor the components are stored, because both are the
    steps read differently** -- checked on all 410, not assumed. The components
    are the steps at indent 0, and the totals are the leaf steps summed. Storing
    either would be a second copy to keep true.

    `levelRequired` is the recipe's own requirement and is **not**
    `ItemData.LevelReqToCraft`, which comes off the item. They disagree on 267
    of the 410, so they are two quantities that happen to share a name in the
    game's files, and giving them one column would merge them.
    """
    recipes: list[dict[str, Any]] = []
    steps: list[dict[str, Any]] = []
    for item, held in source.repo(AnvilRecipeRepo).items():
        if not held.defined:
            continue
        said = held.model_dump(by_alias=True)
        header: dict[str, Any] = {"item": item}
        for field, column in (
            ("levelReqToCraft", "levelRequired"),
            ("expGiven", "expGiven"),
            ("craftNumber", "craftNumber"),
            ("tab", "tab"),
        ):
            header.update(item_field(column, said.get(field)))
        recipes.append(header)
        detailed = said.get("detailedRecipe") or {}
        for at, one in enumerate(detailed.get("steps") or [], start=1):
            row: dict[str, Any] = {"recipe": item, "ordering": at}
            for field in ("indent", "item", "quantity"):
                row.update(item_field(field, one.get(field)))
            steps.append(row)
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "recipes": len(recipes),
            "steps": len(steps),
        },
        "recipes": recipes,
        "steps": steps,
    }
    return DataPage(
        title="Module:ItemRecipe/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="ItemRecipe-data.json",
    )
