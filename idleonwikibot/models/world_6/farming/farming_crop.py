"""Farming crops."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class FarmingCrop(Model):
    """One crop: its place among the seeds, and what the game's code makes of it.

    **The game names no crop.** A crop is its id, ``FarmCrop<id>`` for its
    picture, and its place in the seed that grows it; the names on the wiki are
    the wiki's.

    ``evolve_chance`` is the chance before any bonus that a grown crop becomes
    the next one of its seed: the base every seed shares times the seed's
    decay to the power of ``place``. The seed's last crop does not evolve, and
    holds 0. ``grow_seconds`` is the time a crop takes before speed bonuses (the
    medal seed's is not shortened by them), and ``base_exp`` the Farming EXP a
    harvest pays before bonuses.
    """

    crop_id: Count
    seed: str
    seed_id: Count
    #: The crop's place in its seed, from 0.
    place: Count
    last: bool
    evolve_chance: Numeric
    grow_seconds: Numeric
    base_exp: Numeric

    class Meta:
        match_on = "crop_id"
        hide = ("crop_id", "seed_id")

    def render(self) -> str:
        return f"{self.seed} crop {self.place + 1}"
