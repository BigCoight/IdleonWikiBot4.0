"""One stage of Grandfrog's cauldron."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class FrogIngredient(Model):
    """A count of one frog part."""

    part: Count
    item: str
    count: Count


class FrogCauldronStage(Model):
    """The frog parts a stage's cauldron needs to summon its Grandfrogger.

    Stage ``n`` is ``_DungINFO[0]`` of the dungeon's behaviour.
    """

    stage: Count
    ingredients: list[FrogIngredient] = []

    class Meta:
        match_on = "stage"

    def render(self) -> str:
        return f"stage {self.stage}: " + ", ".join(
            f"{one.item} x{one.count}" for one in self.ingredients
        )
