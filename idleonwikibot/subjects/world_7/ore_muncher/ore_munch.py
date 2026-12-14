"""``Module:OreMunch/data.json``: the Ore Munchers' foods.

- **Foods** (`OreMunchFoods`): each Ore Muncher's foods, with the bonus a level gives, the price of
  the next level as a formula on ``L`` (before the cost reductions a player owns), the rank the bonus
  needs and the item it is paid in. A food the game gives nothing yet is left out.
"""

from __future__ import annotations

from idleonwikibot.core.wiki.subject import Subject, Values
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_7.ore_muncher.ore_munch_food_rows import OreMunchFoods


class OreMunch(Subject):
    """The Ore Munchers' foods, data only: ``Module:OreMunch`` lays them out."""

    place = Place("Ore Muncher")
    table_notes = False

    foods = Values(OreMunchFoods, group="muncher")
