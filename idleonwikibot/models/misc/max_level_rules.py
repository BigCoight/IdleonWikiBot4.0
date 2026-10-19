"""The max levels the game raises past their default, and what raises each."""

from __future__ import annotations

from idleonwikibot.models.base import Model


class MaxLevelSource(Model):
    """One source of a rule: ``times * Block("bonus", number, 0)``."""

    block: str
    bonus: str
    number: int
    times: int


class MaxLevelRule(Model):
    """A max level: its base and what raises it."""

    base: int
    sources: list[MaxLevelSource]


class MaxLevelRules(Model):
    """The ``max_level_rules`` record."""

    rules: dict[str, MaxLevelRule]
