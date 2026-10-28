"""The Coral Kid's and the Dancing Coral's code-held rules."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models._core.types import Numeric


class KidBonus(BonusCurved):
    """A Coral Kid upgrade's bonus: ``per * level`` (``linear``) or
    ``most * level / (half + level)`` (``curve``)."""

    kind: str
    per: float | None = None
    most: float | None = None
    half: float | None = None

    def own_curve(self) -> LevelCurve | None:
        """``per`` a level, or ``most × level ÷ (half + level)``."""
        return LevelCurve.per_level(self.per) if self.kind == "linear" else LevelCurve.decayed(self.most, self.half or 0)


class CoralRules(Model):
    """Constants of the game's code (``facts.world_7.coral_reef.coral_rules``).

    Coral Kid upgrade ``t`` costs ``kid_cost_bases[t]`` (or ``kid_base *
    kid_position_growth ** t``), growing by ``kid_level_growth[t]`` per level; its bonus is
    ``kid_bonuses[t]``: ``per * level`` (``linear``) or
    ``most * level / (half + level)`` (``curve``); it unlocks at total Divinity
    level ``kid_unlock_levels[t]``. The first unlock costs ``kid_first_cost``
    Divinity points with a ``kid_first_chance`` chance a try. Each Dancing Coral
    raises its shrine's max level by ``shrine_levels``; its bonus counts shrine
    levels above ``bonus_from``; dance ``s`` is bought with
    ``dancing_currencies[s]``.
    """

    kid_base: Numeric
    kid_position_growth: Numeric
    kid_level_growth: list[float]
    #: Each upgrade's cost at level 0; absent before the Menagerie, when it was
    #: ``kid_base * kid_position_growth ** t``.
    kid_cost_bases: list[float] | None = None
    kid_bonuses: list[KidBonus]
    kid_unlock_levels: list[float]
    kid_first_cost: Numeric
    kid_first_chance: Numeric
    #: The first Singularity Mode upgrade: it and those after it cost Singularity Spirals.
    kid_singularity_from: int | None = None
    shrine_levels: Numeric
    bonus_from: Numeric
    dancing_currencies: list[str]

    def render(self) -> str:
        return f"Coral Kid base cost {self.kid_base}"

    class Meta:
        show = ("kid_position_growth",)
