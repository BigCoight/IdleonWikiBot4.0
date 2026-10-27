"""What a Breeding upgrade does per level, and when it opens."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class BreedingUpgradeEffect(Model):
    """One upgrade's bonus formula (``PetUpgBONUS``), ``L`` its level.

    ``kind`` is ``linear`` (``scale * L``), ``one_plus`` (``1 + scale * L``) or
    ``power`` (``ceil(scale * L ** power)``). An ``achievement`` multiplies the
    bonus by ``1 + step`` once earned (at most ``most``). ``unlock_level`` is
    the Breeding level the upgrade screen opens it at; ``minehead_max`` is true
    where a Minehead bonus raises its max level.
    """

    index: Count
    kind: str
    scale: float
    power: float | None = None
    achievement: int | None = None
    step: float | None = None
    most: float | None = None
    unlock_level: Count
    minehead_max: bool = False

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return f"Upgrade {self.index}: {self.kind} {self.scale:g}"
