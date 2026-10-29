"""A rules fact's record as the extractor writes it: the block and each of its branches' rules."""

from __future__ import annotations

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.models._core.base import Model


class RuleBranches(Model):
    """``_customBlock_<block>``'s branches, each rule by its key, as the record holds them."""

    block: str
    rules: dict[str, Json]
