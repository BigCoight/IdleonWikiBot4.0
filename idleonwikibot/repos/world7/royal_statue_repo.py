"""A Royal Statue of the Armory: what it boosts and how its bonus grows."""

from __future__ import annotations

from idleonwikibot.models.world7.royal_statue import RoyalStatue
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.entries import in_step

#: The entries of `Research` read in step.
DESCRIPTION, BASE_BONUS, BONUS_PER_LEVEL = 40, 41, 42


class RoyalStatueRepo(Repository[RoyalStatue]):
    """`Research[40..42]`, keyed by the statue's position.

    `RoyalG("StatueBon", t)` is `Research[41][t] + Research[42][t] * (level - 1)`
    (times the Armory's own boost), and the screen fills the `{` and `}` of
    `Research[40][t]` with it. The game's placeholder statues, whose text is a
    bare number, are its own rows and are kept.
    """

    sections = ("Research",)
    category = "Worlds/7"

    def build(self) -> None:
        found = in_step(self, "Research", DESCRIPTION, BASE_BONUS, BONUS_PER_LEVEL)
        if found is None:
            return
        for index, (description, base_bonus, bonus_per_level) in enumerate(zip(*found, strict=True)):
            try:
                row = RoyalStatue(
                    index=index,
                    description=description,
                    base_bonus=base_bonus,
                    bonus_per_level=bonus_per_level,
                )
            except ValueError as error:
                self.version.problem(f"Research[{DESCRIPTION}][{index}]: {error}")
                continue
            self.add(str(index), row)
