"""A rules fact's record as the extractor writes it: the block and each of its branches' rules."""

from __future__ import annotations

from pydantic import ConfigDict

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.models._core.base import Model


class RuleBranches(Model):
    """``_customBlock_<block>``'s branches, each rule by its key, as the record holds them.

    A rules fact may carry fields of its own beside its branches (``anvil_rules``' ``cap``,
    ``beanstalk_bonus``' ``list``); only the branches are read here.
    """

    model_config = ConfigDict(frozen=True, extra="ignore")

    block: str
    rules: dict[str, Json]
