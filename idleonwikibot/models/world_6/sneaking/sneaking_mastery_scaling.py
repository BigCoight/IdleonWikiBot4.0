"""How a Sneak Mastery rank rescales one per-floor sneaking figure."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class SneakingMasteryScaling(Model):
    """One ``NinjaInfo`` per-floor list and the rule a mastery rank applies to it,
    from the ``sneaking_mastery_scaling`` code fact.
    """

    #: The ``NinjaInfo`` entry holding the figure, one value per floor.
    entry: Count
    #: The figure, as `SneakingFloor` names it (``door_hp``, ``detection``,
    #: ``coins``, ``exp``), or ``None`` for a list it does not model.
    figure: str | None = None
    factor: Numeric
    #: The floor (from 0) whose value is raised to the rank.
    base: Count
    #: The literal the first floor is set to after the list is rescaled, or ``None``.
    first_floor: Numeric | None = None

    class Meta:
        whole = True
        match_on = "entry"

    def rescaled(self, values: list[float], rank: int) -> list[float]:
        """The list at ``rank``, as the game computes it.

        Floor ``i`` becomes ``factor * value * list[base] ** rank``, in floor
        order and in place: the base floor is rescaled at its own turn, and the
        floors after it are raised to its rescaled value.
        """
        out: list[float] = [float(value) for value in values]
        for at in range(len(out)):
            out[at] = self.factor * out[at] * out[self.base] ** rank
        if self.first_floor is not None and out:
            out[0] = self.first_floor
        return out

    def render(self) -> str:
        return f"NinjaInfo[{self.entry}] ({self.figure or '?'})"
