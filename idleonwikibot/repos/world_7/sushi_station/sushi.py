"""Sushi: each sushi with its knowledge bonus."""

from __future__ import annotations

from idleonwikibot.models._core.bonus_face import BonusFace
from idleonwikibot.models._core.types import Numeric
from idleonwikibot.models.world_7.sushi import Sushi as SushiModel
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos.world_7.sushi_station.sushi_knowledge_bonus_repo import (
    SushiKnowledgeBonusRepo,
)
from idleonwikibot.repos.world_7.sushi_station.sushi_repo import SushiRepo


class SushiRow(SushiModel):
    """A sushi with its knowledge bonus."""

    per_level: Numeric | None = None
    perfected_per_level: Numeric | None = None

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """The sushi's unlock bonus, fixed."""
        return BonusFace(text=text, fixed=self.unlock_bonus)


class Sushi(Combined[SushiRow]):
    """Each sushi with its knowledge bonus."""

    primary = SushiRepo
    joins = (Join(SushiKnowledgeBonusRepo, to="position", drop=("index",)),)
