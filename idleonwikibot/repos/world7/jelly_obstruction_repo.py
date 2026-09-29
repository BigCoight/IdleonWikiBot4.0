"""An obstruction of the Jelly operation, and the bonus clearing it gives."""

from __future__ import annotations

from idleonwikibot.models.world7.jelly_obstruction import JellyObstruction
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.entries import in_step

#: The entries of `Research` read in step.
NAME, DESCRIPTION, BONUS = 45, 46, 47


class JellyObstructionRepo(Repository[JellyObstruction]):
    """`Research[45..47]`, keyed by the obstruction's position.

    One table stored as three entries: `JellyOperation("RoG_BonusQTY", t)`
    returns `Research[47][t]` once the operation has passed obstruction `t`,
    and the screen fills the `{` of `Research[46][t]` with it; `Research[45][t]`
    is the name drawn for obstruction `t`.
    """

    sections = ("Research",)
    category = "Worlds/7"

    def build(self) -> None:
        found = in_step(self, "Research", NAME, DESCRIPTION, BONUS)
        if found is None:
            return
        for index, (name, description, bonus) in enumerate(zip(*found, strict=True)):
            try:
                row = JellyObstruction(
                    index=index,
                    name=name,
                    description=description,
                    bonus=bonus,
                )
            except ValueError as error:
                self.version.problem(f"Research[{NAME}][{index}]: {error}")
                continue
            self.add(str(index), row)
