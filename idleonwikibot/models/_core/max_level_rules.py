"""The max levels the game raises past their default, and what raises each."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class MaxLevelSource(Model):
    """One source of a rule: ``times * Block("bonus", number, 0)``."""

    block: str
    bonus: str
    number: int
    times: int
    #: The most the code lets this source add, where it writes ``min(cap, ...)``.
    cap: int | None = None

    class Meta:
        #: The code call a source reads (its block, bonus key, index and
        #: multiplier) is the game's code, not a value a player reads.
        hide = ("block", "bonus", "number", "times")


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
    #: The one row the rule raises, where it raises one (a coral).
    row: int | None = None

    class Meta:
        hide = ("row", "sources")


class VaultMax(Model):
    """The Upgrade Vault's max levels: see ``facts/plumbing/rules/max_level_rules.py``."""

    grid: int
    shop: int
    bundle: str
    bundle_adds: int
    least: int



class VaultMost(Model):
    """The levels an Event Shop item adds to the vault upgrades a list names: see
    ``facts/plumbing/rules/max_level_rules.py``'s ``VAULT_MOST_RULE``."""

    #: The index of ``CustomLists.Research`` listing the upgrades it reaches.
    list: int
    #: Levels for each of the item owned.
    adds: int
    #: The Event Shop item.
    shop: int

class TowerMax(Model):
    """A Construction tower base max and what raises it: see ``facts/plumbing/rules/max_level_rules.py``."""

    base: int
    #: Each a block call (``block``, ``bonus``, ``number``, ``times``), an atom's levels
    #: (``atom``, ``times``), a Construct Mastery line (``mastery``, ``line``, ``adds``) or the
    #: later towers' more (``later``, ``from``, ``store``, ``currency``).
    sources: list[dict[str, str | int | float]]

    class Meta:
        hide = ("sources",)


class MaxLevelRules(Model):
    """The ``max_level_rules`` record."""

    rules: dict[str, MaxLevelRule]
    vault: VaultMax | None = None
    towers: list[TowerMax] = []


class MenagerieMaxLevels(MaxLevelRules):
    """The ``menagerie_max_levels`` record: the max levels a Luminous Menagerie unlock raises."""
