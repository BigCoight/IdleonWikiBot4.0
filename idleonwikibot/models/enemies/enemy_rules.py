"""What the game's code decides about monsters that its tables do not say."""

from __future__ import annotations

import math

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric


class DamageRule(Model):
    """The damage a monster with attack ``A`` deals a player with defence ``D``::

        (A - defence_times * D ** defence_power) / max(1 + D / max(A, 1) * D ** scale_power / scale_divide, 1)

    and none below ``zero_below``.
    """

    defence_times: Numeric
    defence_power: Numeric
    scale_power: Numeric
    scale_divide: Numeric
    zero_below: Numeric

    def damage(self, attack: float, defence: float) -> float:
        """The damage before rounding and before the player's own bonuses."""
        raw = attack - float(self.defence_times) * defence ** float(self.defence_power)
        spread = 1 + defence / max(attack, 1) * defence ** float(self.scale_power) / float(self.scale_divide)
        return float(raw / max(spread, 1))

    def defence_for_no_damage(self, attack: float) -> float:
        """The least defence at which the monster's hit does nothing, to two places.

        The damage falls as defence rises, and is below zero once
        ``defence_times * D ** defence_power`` passes the attack, so the answer
        lies between 0 and that point and is found by halving.
        """
        zero = float(self.zero_below)
        if self.damage(attack, 0.0) < zero:
            return 0.0
        low, high = 0.0, (attack / float(self.defence_times)) ** (1 / float(self.defence_power))
        for _ in range(200):
            middle = (low + high) / 2
            if self.damage(attack, middle) < zero:
                high = middle
            else:
                low = middle
        return float(round(high, 2))


class CrystalRule(Model):
    """A crystal's stats, copied from the monster that spawned it.

    The crystal is ``prefix + floor(map / maps_per_world)``; each field is the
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

    ``HP = floor(Lv ** hp_power)``, ``EXP = floor(exp_times * Lv ** exp_power)``.
    """

    monsters: list[str]
    hp_power: Numeric
    exp_times: Numeric
    exp_power: Numeric


class HatChanceOverride(Model):
    """A hat whose chance is written out rather than drawn from the ratio."""

    index: int
    chance: Numeric

    class Meta:
        hide = ("index",)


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

    class Meta:
        hide = ("owned_slot",)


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
    """The five rules ``facts.enemies.enemy_rules`` reads."""

    damage: DamageRule
    crystal: CrystalRule
    player_scaled: PlayerScaledRule
    ninja_hats: NinjaHatRule
    code_drops: list[CodeDrop]

    class Meta:
        hide = ("code_drops",)
