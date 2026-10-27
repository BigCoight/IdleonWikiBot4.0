"""Sushi: each sushi with its knowledge bonus."""

from __future__ import annotations

from idleonwikibot.models.world7.sushi import Sushi as SushiModel
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.world7.sushi_knowledge_bonus_repo import SushiKnowledgeBonusRepo
from idleonwikibot.repos.world7.sushi_repo import SushiRepo


class Sushi(Combined[SushiModel]):
    """Each sushi with its knowledge bonus."""

    primary = SushiRepo
    joins = (Join(SushiKnowledgeBonusRepo, to="position", drop=("index",)),)
