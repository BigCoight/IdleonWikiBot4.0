"""The Cooking time each Ladle the Blue Jellyfish holds gives every day."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric


class MenagerieLadles(Model):
    """``facts.world_7.luminous_menagerie.menagerie_ladles``: each Ladle held gives ``seconds`` of Cooking a day."""

    seconds: Numeric

    def render(self) -> str:
        return f"{self.seconds} seconds a Ladle a day"
