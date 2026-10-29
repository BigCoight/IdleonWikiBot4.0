"""Sushi: each sushi with its knowledge bonus."""

from __future__ import annotations

from idleonwikibot.models._core.types import Numeric
from idleonwikibot.models.world_7.sushi import Sushi as SushiModel
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.world_7.sushi_station.sushi_knowledge_bonus_repo import (
    SushiKnowledgeBonusRepo,
)
from idleonwikibot.repos.world_7.sushi_station.sushi_repo import SushiRepo


class SushiRow(SushiModel):
    """A Sushi row joined with SushiKnowledgeBonusRepo."""

    per_level: Numeric | None = None
    perfected_per_level: Numeric | None = None


class Sushi(Combined[SushiRow]):
    """Each sushi with its knowledge bonus."""

    row = SushiRow

    primary = SushiRepo
    joins = (Join(SushiKnowledgeBonusRepo, to="position", drop=("index",)),)
