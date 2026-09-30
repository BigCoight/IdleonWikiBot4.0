"""What the game's code decides about monsters that its tables do not say."""

from __future__ import annotations

import math

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Numeric


class CrystalRule(Model):
    """A crystal's stats, copied from the monster that spawned it.

    The crystal is ``prefix + ⌊map / maps_per_world⌋``; each field is the
    multiplier on the spawner's value. ``exp`` is before the player's
    ``exp_bonus`` (``CrystalEmbiggener``), which multiplies it further.
    """

    prefix: str
    maps_per_world: int
    coins: Numeric
    hp: Numeric
    exp: Numeric
    exp_bonus: str
    defence: Numeric
    damage: Numeric


class PlayerScaledRule(Model):
    """Monsters spawned from an item with HP and EXP set from the player's level.

    ``HP = ⌊Lv ** hp_power⌋``, ``EXP = ⌊exp_times * Lv ** exp_power⌋``.
    """

    monsters: list[str]
    hp_power: Numeric
    exp_times: Numeric
    exp_power: Numeric


class HatChanceOverride(Model):
    """A hat whose chance is written out rather than drawn from the ratio."""

    index: int
    chance: Numeric


class NinjaHatRule(Model):
    """The Ninja Castle hats World 6 monsters drop once Jade Emporium upgrade
    ``emporium_bonus`` is bought.

    Hat ``e`` (0 to ``count`` - 1) is ``item_prefix + (first + e)``, dropped by
    ``RANDOlist[monster_list][e]`` at ``base * ratio ** e`` unless an override
    names it, and only once ``owned_prefix + e`` has been found in the castle.
    """

    emporium_bonus: int
    count: int
    owned_slot: int
    owned_prefix: str
    item_prefix: str
    first: int
    base: Numeric
    ratio: Numeric
    overrides: list[HatChanceOverride]
    quantity: Numeric
    monster_list: int

    def item(self, index: int) -> str:
        """Hat ``index``'s item id."""
        return f"{self.item_prefix}{self.first + index}"

    def owned(self, index: int) -> str:
        """The Ninja Castle find that unlocks hat ``index``."""
        return f"{self.owned_prefix}{index}"

    def chance(self, index: int) -> float:
        """Hat ``index``'s chance before the player's drop rate."""
        for one in self.overrides:
            if one.index == index:
                return float(one.chance)
        return float(self.base) * math.pow(float(self.ratio), index)


class CodeDrop(Model):
    """An item the game's code hands over rather than a drop table.

    ``condition`` is ``none_held`` (dropped only while the player holds none)
    or ``first_meeting`` (given at the first meeting, when the player stands on
    platform ``node``).
    """

    monster: str
    item: str
    quantity: Numeric
    chance: Numeric
    condition: str
    node: int | None = None


class EnemyRules(Model):
    """The four rules ``core.extract.enemy_rules`` reads."""

    crystal: CrystalRule
    player_scaled: PlayerScaledRule
    ninja_hats: NinjaHatRule
    code_drops: list[CodeDrop]
