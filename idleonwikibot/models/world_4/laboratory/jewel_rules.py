"""Which mainframe node multiplies the Laboratory's jewels."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class JewelRules(Model):
    """Every jewel's value is multiplied by node ``node``'s bonus, except the jewels in ``exempt``."""

    node: Count
    #: Jewel numbers, from 0.
    exempt: list[Count] = []

    def render(self) -> str:
        return f"node {self.node}, except {self.exempt}"
