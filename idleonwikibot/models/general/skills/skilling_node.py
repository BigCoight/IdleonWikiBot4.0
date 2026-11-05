"""A skilling node -- a vein, a tree, a bug nest -- and the efficiency each yield needs."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric, spaced


class SkillingNode(Model):
    """One node a Mining, Choppin, Catching or Spelunking character works, by its monster id.

    The game's ``ChanceToHarvest`` turns the skill's efficiency over the node's
    defence into the chance a hit yields, and ``<Skill>OreValue`` into how many
    items a yielding hit gives. Each efficiency here is the least whole
    efficiency that reaches it with no other bonus: the first chance at all,
    every hit, and two, three and four items a hit.
    """

    #: The node's monster id, which is also the id of the item it yields.
    id: str
    #: The game's ``afkType``: MINING, CHOPPIN, CATCHING or SPELUNKING.
    skill: str
    name: str
    defence: Numeric
    exp: Numeric
    first_chance: Count | None
    every_hit: Count | None
    #: The efficiency for 2, 3 and 4 items a hit.
    more_items: list[Count | None]
    #: The maps whose characters work this node, by name.
    areas: list[str]
    #: A catching node's nest: the monster the game draws it as (``BugNest<n>`` for ``Bug<n>``), by name.
    nest: str = ""

    class Meta:
        match_on = "id"
        hide = ("id",)

    def works_in(self, area: str) -> bool:
        """Whether a character in ``area`` (`Map.area`) works this node."""
        return area in (spaced(one).strip() for one in self.areas)

    def render(self) -> str:
        return f"{self.skill} {self.name}"
