"""An item whose shop purchase counts toward a task."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class ShopTaskPurchase(Model):
    """Buying ``item`` in a shop adds the quantity bought to task ``task`` of world ``world``."""

    #: The item's internal name.
    item: str
    world: Count
    #: The task's place in its world's list.
    task: Count

    def render(self) -> str:
        return f"{self.item}: world {self.world} task {self.task}"
