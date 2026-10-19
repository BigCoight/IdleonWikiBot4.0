"""The max levels the game raises past their default, and what raises each."""

from __future__ import annotations

from idleonwikibot.models.base import Model


class MaxLevelSource(Model):
    """One source of a rule: ``times * Block("bonus", number, 0)``."""

    block: str
    bonus: str
    number: int
    times: int


class MaxLevelExempt(Model):
    """Upgrades a rule does not raise: ``upgrade`` of ``market`` (every market where None)."""

    market: int | None = None
    upgrade: int


class MaxLevelRule(Model):
    """A max level: its base and what raises it.

    ``base`` is None where each row holds its own (a market upgrade's); ``exempt``
    lists the rows the sources do not reach; ``every`` is the step of the rows the
    rule caps, where it caps only some (every fifth land rank upgrade), or the
    upgrades to a market where its rows are numbered by market.
    """

    base: int | None
    sources: list[MaxLevelSource]
    exempt: list[MaxLevelExempt] = []
    every: int | None = None


class MaxLevelRules(Model):
    """The ``max_level_rules`` record."""

    rules: dict[str, MaxLevelRule]
