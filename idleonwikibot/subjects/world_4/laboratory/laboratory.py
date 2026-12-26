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

The nodes, jewels and chips are declared tables; the board stays drawn by
``Module:Laboratory``, which reads ``board``. The keys the unconverted module
reads are published beside the declared tables until nothing reads them.
"""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.core.wiki import lab_board
from idleonwikibot.core.wiki.numbers import figure
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table, needs
from idleonwikibot.core.wiki.table_heads import first_row_line
from idleonwikibot.models._core.types import spaced
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_4.cooking.cooking_spice_repo import CookingSpiceRepo
from idleonwikibot.repos.world_4.cooking.meals.cooking_meal_repo import CookingMealRepo
from idleonwikibot.repos.world_4.laboratory.jewel_rules_facts import JewelRulesFacts
from idleonwikibot.repos.world_4.laboratory.lab_board_facts import LabBoardFacts
from idleonwikibot.repos.world_4.laboratory.lab_board_repo import LabBoardSpotRepo
from idleonwikibot.repos.world_4.laboratory.lab_bonus_repo import LabBonusRepo
from idleonwikibot.repos.world_4.laboratory.lab_bubble_levels_record_facts import (
    LabBubbleLevelsRecordFacts,
)
from idleonwikibot.repos.world_4.laboratory.lab_chips.lab_chip_repo import LabChipRepo
from idleonwikibot.repos.world_4.laboratory.lab_jewels.lab_jewel_repo import LabJewelRepo
from idleonwikibot.repos.world_4.laboratory.laboratory_rules import LaboratoryRules
from idleonwikibot.repos.world_6.tesseract.tesseract_upgrade_repo import (
    TesseractUpgradeRepo,
)


def _territory(source: Source, spice: int) -> str | None:
    found = source.repo(CookingSpiceRepo).get(str(spice))
    return str(found.fight) if found is not None else None


def _cost(source: Source, requirements: list[Any]) -> dict[str, Any]:
    """An item, a meal and a spice, in the game's order."""
    item, meal, spice = requirements
    meals = source.repo(CookingMealRepo).as_list
    return {
        "item": source.item_name(str(item.item)), "itemAmount": item.quantity,
        "meal": spaced(meals[int(meal.item)].name), "mealAmount": meal.quantity,
        "spice": int(spice.item), "spiceAmount": spice.quantity,
        "spiceTerritory": _territory(source, int(spice.item)),
    }


def _node(source: Source) -> int:
    rules = needs(source.repo(LaboratoryRules).only(JewelRulesFacts), "the jewel_rules code fact")
    return int(rules.node)


#: A Tesseract upgrade's text when it unlocks a jewel; the upgrade is named
#: "Jewel of [the] <name>" for the jewel "<name> Jewel".
UNLOCKS_JEWEL = "Permanently unlocks a new Jewel in the Lab"


def _unlocked_by(source: Source) -> dict[str, str]:
    """The jewels a Tesseract upgrade unlocks (not sold at the Jewel Spinner), by the jewel's name."""
    out = {}
    for one in source.repo(TesseractUpgradeRepo).as_list:
        if spaced(one.description).strip() == UNLOCKS_JEWEL:
            name = spaced(one.name)
            out[re.sub(r"^Jewel of (?:the )?", "", name) + " Jewel"] = name
    return out


def _jewels(source: Source) -> list[dict[str, Any]]:
    """Each jewel; ``unlockedBy`` names the Tesseract upgrade that unlocks one the spinner does not sell."""
    unlocked = _unlocked_by(source)
    rules = needs(source.repo(LaboratoryRules).only(JewelRulesFacts), "the jewel_rules code fact")
    node = source.repo(LabBonusRepo).as_list[rules.node]
    out = []
    for at, one in enumerate(source.repo(LabJewelRepo).as_list):
        value = float(one.bonus_given)
        out.append({
            "name": spaced(one.name), "text": spaced(one.effect), "value": value,
            "withNode": value if at in rules.exempt else value * float(node.bonus_on),
            "cost": _cost(source, one.requirements),
            **({"unlockedBy": unlocked[spaced(one.name)]} if spaced(one.name) in unlocked else {}),
        })
    return out


def _chips(source: Source) -> list[dict[str, Any]]:
    return [
        {"name": spaced(one.name), "text": spaced(one.bonus), "value": one.base_value, "cost": _cost(source, one.requirements)}
        for one in source.repo(LabChipRepo).as_list
    ]


#: The space the board leaves right of its furthest icon, and the step its width is rounded up to.
BOARD_MARGIN = bot_parameter(24, why="a bound, step or probe of the bot's own search, not a value of the game")
BOARD_STEP = bot_parameter(100, why="the pixel step the drawn board widths round to")


def board(source: Source) -> dict[str, Any]:
    """The mainframe board: every spot from `LabBoardSpotRepo`, its picture, and the board's own layout."""
    layout = needs(source.repo(LaboratoryRules).only(LabBoardFacts), "the lab_board code fact")
    spots = source.repo(LabBoardSpotRepo).as_list
    files = {"node": lab_board.mainframe_file, "jewel": lab_board.mainframe_file}
    halves = {"node": layout.node_frame, "jewel": layout.jewel_offset}

    def drawn(kind: str) -> list[dict[str, Any]]:
        return [
            {"number": one.number, "name": spaced(one.name), "x": one.x, "y": one.y, "range": one.range,
             "fixed": one.fixed, "file": files[kind](spaced(one.name))}
            for one in spots if one.kind == kind
        ]

    right = max(one.x + halves[one.kind] for one in spots)
    ringed = next(one for one in spots if one.kind == "jewel" and one.number == layout.ring.jewel)
    return {
        "width": -(-(right + BOARD_MARGIN) // BOARD_STEP) * BOARD_STEP, "height": lab_board.HEIGHT,
        "background": lab_board.BACKGROUND_FILE, "nodeHalf": layout.node_frame, "jewelHalf": layout.jewel_offset,
        "prism": {"file": lab_board.PRISM_FILE, "x": 0, "y": layout.prism_y - layout.background_y},
        "ring": {"jewel": spaced(ringed.name), "radius": layout.ring.radius, "width": layout.ring.width,
                 "colour": layout.ring.colour},
        "nodes": drawn("node"), "jewels": drawn("jewel"),
    }


def _payload(source: Source) -> dict[str, Any]:
    return {
        "nodes": [
            {"name": spaced(one.name), "text": spaced(one.description)}
            for one in source.repo(LabBonusRepo).as_list
        ],
        "nodeForJewels": spaced(source.repo(LabBonusRepo).as_list[_node(source)].name),
        "jewels": _jewels(source),
        "chips": _chips(source),
        "board": board(source),
    }


def _without_totals(text: str) -> str:
    """The game's text without its running-total lines (``T.withoutTotals``)."""
    return "@".join(line for line in text.split("@")
                    if not line.strip().lower().startswith(("total bonus", "cost resets in")))


def both(text: str, value: float, with_node: float) -> str:
    """A jewel's effect with both its values where the game writes one: ``}x`` is
    ``(1.5x/2.25x)``, ``{%`` is ``(40%/60%)``, and ``1.}x`` (a multiplier written
    as its hundredths) ``(1.10x/1.15x)``. The player's running total is left out."""
    said_ = re.sub(r"1\.([{}])x", lambda _: f"({1 + value / 100:.2f}x/{1 + with_node / 100:.2f}x)",
                   _without_totals(text))
    return re.sub(r"([{}])([x%]?)",
                  lambda found: f"({figure(value)}{found.group(2)}/{figure(with_node)}{found.group(2)})", said_)



def _bubble_picks(source: Source) -> dict[str, dict[str, Any]]:
    """The node that levels bubbles each day, by name: how many and which (`lab_bubble_levels`)."""
    picks = source.repo(LaboratoryRules).only(LabBubbleLevelsRecordFacts)
    if picks is None:
        return {}
    node = spaced(source.repo(LabBonusRepo).as_list[picks.node].name)
    return {node: {"bubbles_least": picks.least_bubbles, "bubbles_most": picks.most_bubbles,
                   "first_bubbles": picks.first_bubbles, "wide_bubbles": picks.wide_bubbles,
                   "wide_chance": picks.wide_chance, "least_level": picks.least_level,
                   "below_level": picks.below_level}}

class Laboratory(Subject):
    """The Laboratory's mainframe nodes, jewels and chips; the board stays drawn by ``Module:Laboratory``."""

    place = Place("Laboratory")

    # Other pages link to a node by its anchor (Laboratory#Animal_Farm). A note's
    # after= is a line under the game's text.
    nodes = Table("node_rows", key="name", files={"image_file": "{name} Lab Bonus.png"})
    jewels = Table(
        "jewel_rows",
        key="name",
        values={"effect_head": first_row_line("Effect (Base/{node_for_jewels} Node)")},
    )
    chips = Table("chip_rows", key="name", caps=(LabChipRepo, "name"))
    board = Table("_no_rows", key="key", notes=False, values="board_values")

    def node_rows(self) -> list[dict[str, Any]]:
        # The wiki writes an id's spaces as underscores (Laboratory#Animal_Farm).
        picks = _bubble_picks(self.source)
        return [one | {"anchor": f'id="{one["name"]}"'} | picks.get(one["name"], {})
                for one in _payload(self.source)["nodes"]]

    def _priced(self, one: dict[str, Any]) -> dict[str, Any]:
        cost = one["cost"]
        return {
            "name": one["name"], "anchor": f'id="{one["name"]}"',
            "cost_kind": "unlocked" if one.get("unlockedBy") else "cost", "unlocked_by": one.get("unlockedBy"),
            "no_date": "&mdash;", "item": cost["item"], "item_amount": cost["itemAmount"], "meal": cost["meal"],
            "meal_amount": cost["mealAmount"], "spice_amount": cost["spiceAmount"],
            "spice_territory": cost["spiceTerritory"], "spice_default": f"Spice {int(cost['spice']) + 1}",
        }

    def jewel_rows(self) -> list[dict[str, Any]]:
        node = _payload(self.source)["nodeForJewels"]
        return [self._priced(one) | {"effect_text": both(one["text"], float(one["value"]), float(one["withNode"])),
                                     "node_for_jewels": node}
                for one in _jewels(self.source)]

    def chip_rows(self) -> list[dict[str, Any]]:
        return [self._priced(one) | {"text": one["text"], "value": one["value"]} for one in _chips(self.source)]

    def _no_rows(self) -> list[dict[str, Any]]:
        return []

    def board_values(self) -> dict[str, Any]:
        """The board, which `Module:Laboratory` draws."""
        return dict(_payload(self.source)["board"])
