"""The layered caverns: the efficiency and the resource each layer takes.

Four caverns are dug through in layers, one per skill, numbered as the rules
number them: 0 the Motherlode (mining), 1 the Undying Hive (catching), 2 the
Evertree (choppin'), 3 the fishing cavern (``HolesInfo[25]`` labels them;
``HolesInfo[26]`` names the monster each layer is). Two rules give the numbers,
ported here and checked against their text by the suite
(``tests/test_wiki_caverns.py``):

- ``Holes.MotherlodeEffBase(t)``: ``20000 * (1 + 99 * floor(t / 3)) * 1.8 **
  (1 + layers cleared)``. **The screen shows a quarter of it**
  (``NotateNumber(.25 * MotherlodeEffBase)`` beside "Mining Efficency needed"),
  and the quarter is what is published;
- ``Holes.TotalOreREQ(t)``: ``(1 + 99 * floor(t / 3)) * 200 * 2.2 ** (1 +
  layers cleared)``, divided by the Jar collectible and Bolaia study bonuses,
  which read a save and are left out.

Layer *n* is the one reached after clearing *n - 1*.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.overrides.constants import bot_parameter, pending

#: The caverns the rules have a layer for.
CAVERNS = pending(4)

#: How many layers are published for each.
MOST_LAYER = bot_parameter(40, why="a bound, step or probe of the bot's own search, not a value of the game")


def _scale(cavern: int) -> int:
    """The rules' factor for a cavern: 1 for the first three, 100 from the fourth."""
    return 1 + 99 * (cavern // 3)


def efficiency_shown(cavern: int, layer: int) -> float:
    """The efficiency the screen says layer ``layer`` needs."""
    return 0.25 * 20000 * _scale(cavern) * 1.8**layer


def resource_required(cavern: int, layer: int) -> float:
    """What layer ``layer`` takes to clear, before the Jar and Bolaia bonuses."""
    return _scale(cavern) * 200 * 2.2**layer


def layer_rows() -> list[dict[str, Any]]:
    """One entry per cavern, a row per layer, both amounts to the nearest whole."""
    return [
        {
            "cavern": cavern,
            "layers": [
                {
                    "layer": layer,
                    "efficiency": round(efficiency_shown(cavern, layer)),
                    "required": round(resource_required(cavern, layer)),
                }
                for layer in range(1, MOST_LAYER + 1)
            ],
        }
        for cavern in range(CAVERNS)
    ]
