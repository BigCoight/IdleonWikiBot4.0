"""``Module:Laboratory/data.json``: the Laboratory's mainframe nodes, jewels and chips.

- **Nodes** (`LabBonusRepo`): each node on the mainframe from the start, in the
  game's order, with its text.
- **Jewels** (`LabJewelRepo`, `JewelRulesFacts`): each jewel's text, its value,
  and its value with the node that multiplies jewels connected (its "on"
  bonus; a jewel the rule skips keeps its value), and its Jewel Spinner cost.
- **Chips** (`LabChipRepo`): each chip's text, its value and its Chip Repository
  cost.

- **The board** (`LabBoardSpotRepo`, `LabBoardFacts`): every node and jewel at
  its centre on the board with its connection range and whether it is fixed,
  its picture, the Prism, the ring the screen draws, and the board's width; see
  :mod:`core.wiki.lab_board` for the pictures.

A cost is an item by name, a meal by name (`CookingMealRepo`) and a spice by
its number with the fight of the territory that forages it (`CookingSpiceRepo`):
the game names no spice, the wiki names each after its territory.
"""

from __future__ import annotations

import json
import re
from typing import Any

from idleonwikibot.core.wiki import lab_board
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.facts.world4.jewel_rules import JEWEL_RULES
from idleonwikibot.facts.world4.lab_board import LAB_BOARD
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.misc.upgrades.tesseract_upgrade_repo import TesseractUpgradeRepo
from idleonwikibot.repos.published import published
from idleonwikibot.repos.world4.cooking_meal_repo import CookingMealRepo
from idleonwikibot.repos.world4.cooking_spice_repo import CookingSpiceRepo
from idleonwikibot.repos.world4.lab_board_repo import LabBoardSpotRepo
from idleonwikibot.repos.world4.lab_bonus_repo import LabBonusRepo
from idleonwikibot.repos.world4.lab_chip_repo import LabChipRepo
from idleonwikibot.repos.world4.lab_jewel_repo import LabJewelRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def _territory(source: Source, spice: int) -> str | None:
    found = source.repo(CookingSpiceRepo).get(str(spice))
    return str(found.fight) if found is not None else None


def _cost(source: Source, requirements: list[Any]) -> dict[str, Any]:
    """An item, a meal and a spice, in the game's order."""
    item, meal, spice = requirements
    meals = source.repo(CookingMealRepo).as_list
    return {
        "item": source.item_name(str(item.item)), "itemAmount": item.quantity,
        "meal": said(meals[int(meal.item)].name), "mealAmount": meal.quantity,
        "spice": int(spice.item), "spiceAmount": spice.quantity,
        "spiceTerritory": _territory(source, int(spice.item)),
    }


def _node(source: Source) -> int:
    rules = source.repo(published(JEWEL_RULES)).row()
    assert rules is not None, "the jewel_rules code fact is missing: run extract --facts-only"
    return int(rules.node)


#: A Tesseract upgrade's text when it unlocks a jewel; the upgrade is named
#: "Jewel of [the] <name>" for the jewel "<name> Jewel".
UNLOCKS_JEWEL = "Permanently unlocks a new Jewel in the Lab"


def _unlocked_by(source: Source) -> dict[str, str]:
    """The jewels a Tesseract upgrade unlocks (not sold at the Jewel Spinner), by the jewel's name."""
    out = {}
    for one in source.repo(TesseractUpgradeRepo).as_list:
        if said(one.description).strip() == UNLOCKS_JEWEL:
            name = said(one.name)
            out[re.sub(r"^Jewel of (?:the )?", "", name) + " Jewel"] = name
    return out


def _jewels(source: Source) -> list[dict[str, Any]]:
    """Each jewel; ``unlockedBy`` names the Tesseract upgrade that unlocks one the spinner does not sell."""
    unlocked = _unlocked_by(source)
    rules = source.repo(published(JEWEL_RULES)).row()
    assert rules is not None, "the jewel_rules code fact is missing: run extract --facts-only"
    node = source.repo(LabBonusRepo).as_list[rules.node]
    out = []
    for at, one in enumerate(source.repo(LabJewelRepo).as_list):
        value = float(one.bonus_given)
        out.append({
            "name": said(one.name), "text": said(one.effect), "value": value,
            "withNode": value if at in rules.exempt else value * float(node.bonus_on),
            "cost": _cost(source, one.requirements),
            **({"unlockedBy": unlocked[said(one.name)]} if said(one.name) in unlocked else {}),
        })
    return out


def _chips(source: Source) -> list[dict[str, Any]]:
    return [
        {"name": said(one.name), "text": said(one.bonus), "value": one.base_value, "cost": _cost(source, one.requirements)}
        for one in source.repo(LabChipRepo).as_list
    ]


#: The space the board leaves right of its furthest icon, and the step its width is rounded up to.
BOARD_MARGIN, BOARD_STEP = 24, 100


def board(source: Source) -> dict[str, Any]:
    """The mainframe board: every spot from `LabBoardSpotRepo`, its picture, and the board's own layout."""
    layout = source.repo(published(LAB_BOARD)).row()
    assert layout is not None, "the lab_board code fact is missing: run extract --facts-only"
    spots = source.repo(LabBoardSpotRepo).as_list
    files = {"node": lab_board.node_file, "jewel": lab_board.jewel_file}
    halves = {"node": layout.node_frame, "jewel": layout.jewel_offset}

    def drawn(kind: str) -> list[dict[str, Any]]:
        return [
            {"number": one.number, "name": said(one.name), "x": one.x, "y": one.y, "range": one.range,
             "fixed": one.fixed, "file": files[kind](said(one.name))}
            for one in spots if one.kind == kind
        ]

    right = max(one.x + halves[one.kind] for one in spots)
    ringed = next(one for one in spots if one.kind == "jewel" and one.number == layout.ring.jewel)
    return {
        "width": -(-(right + BOARD_MARGIN) // BOARD_STEP) * BOARD_STEP, "height": lab_board.HEIGHT,
        "background": lab_board.BACKGROUND_FILE, "nodeHalf": layout.node_frame, "jewelHalf": layout.jewel_offset,
        "prism": {"file": lab_board.PRISM_FILE, "x": 0, "y": layout.prism_y - layout.background_y},
        "ring": {"jewel": said(ringed.name), "radius": layout.ring.radius, "width": layout.ring.width,
                 "colour": layout.ring.colour},
        "nodes": drawn("node"), "jewels": drawn("jewel"),
    }


def laboratory_data(source: Source, version: str) -> DataPage:
    """The Laboratory's mainframe nodes, jewels and chips."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "nodes": [
            {"name": said(one.name), "text": said(one.description)}
            for one in source.repo(LabBonusRepo).as_list
        ],
        "nodeForJewels": said(source.repo(LabBonusRepo).as_list[_node(source)].name),
        "jewels": _jewels(source),
        "chips": _chips(source),
        "board": board(source),
    }
    return DataPage(
        title="Module:Laboratory/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Laboratory-data.json",
    )
