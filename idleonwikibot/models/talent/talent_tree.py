"""One class's talent tab."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count


class TalentTree(Model):
    """The talents one class or special tab offers, in the order shown.

    The talents themselves stay in `TalentRepo` and the attack moves in
    `ActiveTalentRepo`; this carries the *arrangement*, which exists nowhere
    else. Embedding a whole copy of each talent in every tab that shows it makes
    a talent on two tabs two copies to keep in step.
    """

    name: str
    #: Which tab this is: a class tab or one of the special ones.
    special: bool = False
    #: Talent ids in the order the tab lays them out. A slot the game leaves
    #: empty is left out rather than carried as a talent that does not exist.
    talents: list[Count] = []

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return f"{self.name}: {len(self.talents)} talents"
