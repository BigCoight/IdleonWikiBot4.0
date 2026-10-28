"""When a mob drops an Omega Arcade Ball."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class OmegaBallDrop(Model):
    """The game's rule (``facts.enemies.omega_ball_drop``): a kill drops a ball when the Menagerie
    unlock ``unlock`` is owned and ``OmegaArcBallChance`` times Drop Rarity is above a random
    draw, anywhere but the tutorial, the Lava Ahole and map ``map``. Each ball dropped adds one to
    ``OptionsListAccount[found]``, the count the chance falls with."""

    unlock: Count
    found: Count
    map: Count

    def render(self) -> str:
        return f"Omega Arcade Ball: unlock {self.unlock}, counted in OptionsListAccount[{self.found}]"
