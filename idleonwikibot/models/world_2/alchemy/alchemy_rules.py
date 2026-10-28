"""Alchemy's code-held rules: bubble requirements, vial rolls, shop rewards, the Level Up Gift."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric


class AlchemyRules(Model):
    """Constants of the game's code (``facts.world_2.alchemy.alchemy_rules``).

    A cauldron's next bubble needs ``unlock_fixed[N]`` of its bar while ``N``,
    the bubbles it has unlocked, is below their count, and
    ``1 + (unlock_scale * (N - unlock_shift)) ** unlock_power *
    unlock_growth ** (N - unlock_shift)`` after. A vial's upgrade from level
    ``LV`` takes ``vial_liquid_per_level * LV`` of its liquid, up to level
    ``vial_max_level``; an item finds its
    vial on a roll of 1 to ``vial_dice`` at or above ``vial_dice - chance``.
    """

    unlock_fixed: list[float]
    unlock_scale: Numeric
    unlock_shift: Numeric
    unlock_power: Numeric
    unlock_growth: Numeric
    vial_liquid_per_level: Numeric
    vial_dice: Numeric
    vial_max_level: Numeric

    def requirement(self, unlocked: int) -> float:
        """What the next bubble needs with ``unlocked`` bubbles unlocked."""
        if unlocked < len(self.unlock_fixed):
            return self.unlock_fixed[unlocked]
        past = unlocked - self.unlock_shift
        return float(1 + (self.unlock_scale * past) ** self.unlock_power * self.unlock_growth**past)

    def render(self) -> str:
        return f"bubble requirements {self.unlock_fixed}"


class AlchemyShopStep(Model):
    """A random purchase's items below ``below`` of its roll (None for the last), alike."""

    below: float | None = None
    items: list[str] = []


class AlchemyShopReward(Model):
    """What one Liquid Shop purchase gives (``facts.world_2.alchemy.alchemy_shop_rewards``).

    A random purchase has ``steps``: the items below each threshold of one roll
    (``below`` None for the last), alike among a step's items. A fixed one has
    ``item`` and ``quantity`` (None where the code computes it).
    """

    index: int
    steps: list[AlchemyShopStep] | None = None
    item: str | None = None
    quantity: float | None = None

    def odds(self) -> list[tuple[str, float]]:
        """Each item of a random purchase and its chance, in the game's order."""
        found: list[tuple[str, float]] = []
        floor = 0.0
        for step in self.steps or []:
            top = 1.0 if step.below is None else step.below
            for item in step.items:
                found.append((item, (top - floor) / len(step.items)))
            floor = top
        return found

    def render(self) -> str:
        return f"purchase {self.index}: {self.item or len(self.steps or [])}"

    class Meta:
        hide = ("index",)


class AlchemyGiftBand(Model):
    """One band of the Level Up Gift's roll (``facts.world_2.alchemy.level_up_gift``): its
    items below ``below``, how one is picked, the bands it splits into, and its
    named conditions."""

    below: float | None = None
    items: list[str] = []
    pick: str | None = None
    per: int | None = None
    bands: list[AlchemyGiftBand] | None = None
    otherwise: list[str] | None = None
    below_then: float | None = None
    class_level_above: float | None = None
    skill_level_below: float | None = None
    skill: float | None = None
    stamp_unowned: list[float] | None = None
    gifts_below: float | None = None


class AlchemyLevelUpGift(Model):
    """The Level Up Gift bubble's drops (``facts.world_2.alchemy.level_up_gift``).

    ``bands`` in the order the roll meets them: each gives its ``items`` below
    its threshold and above the band before, under its named conditions (see
    the fact's module); ``bands`` inside one split it further. Every gift also
    drops ``also`` while the quest ``while_quest`` is unfinished.
    """

    bands: list[AlchemyGiftBand]
    while_quest: str
    also: str

    def render(self) -> str:
        return f"{len(self.bands)} gift bands"
