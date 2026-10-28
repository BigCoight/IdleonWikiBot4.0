"""What Orion's upgrade texts are filled with, from the game's code."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric


class OrionFills(Model):
    """Constants of Orion's screen (``facts.world_1.orion.orion_fills``).

    Upgrade ``i``'s ``}`` is ``per_level[i]`` per level; its ``@`` a discount of
    ``discount_per_level`` per level; ``{`` the restart multiplier,
    ``restart_base`` to the power of the resets made plus one.
    """

    per_level: list[float]
    discount_per_level: Numeric
    restart_base: Numeric

    def render(self) -> str:
        return f"Orion fills {self.per_level}"
