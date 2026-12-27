"""A monster the Rift spawns."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, ShippedName


class RiftMonster(Model):
    """The monster at one rung of the Rift, and the hue it is drawn in.

    The game picks both from the same index::

        Mob = save.Rift[0] % 70
        CreateMonster( RiftStuff[2][Mob] )
        setFilter( createHueFilter( RiftStuff[3][Mob] ) )

    ``monster`` is the registration key. Its shipped name is resolved here
    rather than copied from the monster table by hand, and is ``None`` where the
    game ships none.
    """

    #: Position in the ladder. The rift is at this rung when
    #: ``save.Rift[0] % 70`` equals it.
    index: Count
    monster: str
    #: Degrees of hue rotation applied to the sprite. 0 leaves it as drawn. None
    #: where the build ships no hue for the rung.
    hue: Count | None = None
    display_name: ShippedName = None

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return f"{self.index}: {self.display_name or self.monster}"
