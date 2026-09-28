"""``Module:Alchemy/data.json``: the four cauldrons' bubbles.

- **Bubbles** (`BubbleRepo`, `ItemRepo`): each bubble of the Power, Quicc,
  High-IQ and Kazam cauldrons in the game's order, with its text, its growth
  (the game's function and two coefficients), and its materials: each one's
  kind, id, name where it is an item, and base quantity (the game's cost at
  level 0; ``CauldronCosts`` raises it by the bubble's level).
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.item.item_repo import ItemRepo
from idleonwikibot.repos.world2.bubble_repo import BubbleRepo

#: The cauldrons whose bubbles the cauldron pages draw.
CAULDRONS = ("Power Cauldron", "Quicc Cauldron", "High-IQ Cauldron", "Kazam Cauldron")


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def alchemy_data(source: Source, version: str) -> DataPage:
    """The four cauldrons' bubbles."""
    items = source.repo(ItemRepo)
    cauldrons: dict[str, list[dict[str, Any]]] = {name: [] for name in CAULDRONS}
    for one in source.repo(BubbleRepo).as_list:
        if one.cauldron not in cauldrons:
            continue
        scaling = one.scaling
        materials = []
        for need in one.requirements:
            item = items.get(need.item) if need.kind.value == "Item" else None
            materials.append(
                {
                    "kind": need.kind.value,
                    "id": need.item,
                    "name": said(item.display_name) if item is not None else None,
                    "quantity": need.quantity,
                }
            )
        cauldrons[one.cauldron].append(
            {
                "number": one.index + 1,
                "name": said(one.name),
                "text": said(one.description),
                "x1": scaling.x1 if scaling is not None else None,
                "x2": scaling.x2 if scaling is not None else None,
                "func": scaling.func if scaling is not None else None,
                "materials": materials,
            }
        )
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "cauldrons": cauldrons,
    }
    return DataPage(
        title="Module:Alchemy/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Alchemy-data.json",
    )
