"""What one monster drops."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import ShippedName
from idleonwikibot.models.enemies.drop import Drop


class EnemyTable(Model):
    """One monster's own drop list, from ``MonsterDrops``.

    Separate from :class:`~idleonwikibot.models.enemies.drop_table.DropTable`
    because the two sections mean different things: this is what *this* monster
    drops, and a `DropTable` is a shared pool that any number of monsters roll
    on. A row here naming a drop table is the link between them.
    """

    monster: str
    drops: list[Drop]
    #: The monster's shipped name -- `frogP` is `Wood Mushroom`.
    display_name: ShippedName = None


    class Meta:
        match_on = "monster"

    def render(self) -> str:
        return f"{self.monster}: {len(self.drops)} drops"
