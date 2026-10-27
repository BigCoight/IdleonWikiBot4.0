"""A monster the Death Note counts kills for."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, ShippedName


class DeathNoteMob(Model):
    """One monster on one world's Death Note page.

    The section is seven parallel lists, one per world, so the world and the
    position within it are assembled by the repository rather than read from a
    column.

    ``monster`` is the registration key the rest of the game uses, not a display
    name: ``MonsterRepo`` already holds the names, and a second copy of a name
    is a second copy to drift. ``display_name`` is the game's own word for this
    monster, filled in from ``MonsterDefinitions``, and is ``None`` where the
    game ships none.
    """

    #: World this page belongs to, counting from 1.
    world: Count
    #: Position on the page. The order is the game's and is significant: the
    #: Death Note lists its monsters in this order.
    position: Count
    monster: str
    display_name: ShippedName = None

    class Meta:
        match_on = "monster"
        hide = ("position",)

    def render(self) -> str:
        return f"W{self.world} {self.position}: {self.display_name or self.monster}"
