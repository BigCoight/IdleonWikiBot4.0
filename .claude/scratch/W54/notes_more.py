"""The notes edits read off the notes inventory (notes.json): every Worlds and Post Office picture, the Skilling
nest names and Equinox Valley areas, the Area names; and the exact-text ones (see notes_set.py)."""

from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
T = "TableNote"
_values = json.loads((HERE / "notes.json").read_text(encoding="utf-8"))


def _rows(page: str, field: str, table: str | None = None) -> list[tuple[str, str]]:
    return [(one["template"], one["row"]) for one in _values
            if one["page"] == page and one["field"] == field and (table is None or one["template"] == table)]


MORE: dict[str, list] = {
    "Data:Worlds Notes": [
        *[("arg", T, keys, "img") for keys in _rows("Data:Worlds Notes", "img")],
        ("call", T, ("features", "Forest Outskirts/Goblin Gorfest")),
        ("arg", T, ("features", "Doodle Reef/Ancient Seaweed"), "name"),
        ("arg", T, ("features", "Balloon Bay/Prehistrium"), "name"),
        ("edit", T, ("features", "KattleKruk's Volcano/Kattlekruk"), "name=[[Kattlecruk]]",
         "name=[[Kattlecruk|Kattlekruk]]"),
        ("edit", T, ("features", "Plastic Basin/Litterbug"), "Litterbug Nest (Catching)", "Litter Nest (Catching)"),
    ],
    "Data:Skilling Notes": [
        *[("arg", T, keys, "wikiName") for keys in _rows("Data:Skilling Notes", "wikiName", "catching")],
        *[("arg", T, keys, "area") for keys in _rows("Data:Skilling Notes", "area")],
    ],
    "Data:Area Notes": [("arg", T, keys, "name") for keys in _rows("Data:Area Notes", "name")],
    "Data:Post Office Notes": [("arg", T, keys, "picture") for keys in _rows("Data:Post Office Notes", "picture")],
    "Data:Tasks Notes": [("text", "{{TasksNote|Blunder Hills|Merit Shop|5|note=4-40% To drop 1 Key, depending on "
                                  "Purchase LVL}}\n")],
    "Woodsman": [("swap", "'''Requirement of Lv. 5 [[Choppin]] on first character for the NPC to appear.'''\n\n", "")],
    "Nebulyte": [("swap", "Nebulyte's quest line requires a level 100 [[Maestro]] to start. Until then, his name appears",
                  "Below the class level he talks from, his name appears")],
}
