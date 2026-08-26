"""Where a monster sits in the wiki's walk through its world."""

from __future__ import annotations

from idleonwikibot.models.base import Model


class EnemyNav(Model):
    """The previous and next monster, and whether this one has a crystal.

    Derived rather than read: the order comes from the card sets, because the
    cards are the only place the game states an order for the monsters of a
    world. A monster with no card is therefore not in the walk at all, which is
    why every entry here has ``has_card`` true -- it is kept as a field because
    the wiki template reads it.

    ``prev`` and ``next`` are internal names, not display names. 3.0 resolved
    them to display names inside the model by reaching into a repository, which
    is the model-touches-repository coupling 4.0's stage boundaries exist to
    stop; resolving a name is the consumer's job and it already has the monster
    table.
    """

    internal_name: str
    prev: str | None = None
    next: str | None = None
    has_crystal: bool = False
    crystal_name: str | None = None
    has_card: bool = False

    class Meta:
        match_on = "internal_name"

    def render(self) -> str:
        return f"{self.prev or '--'} < {self.internal_name} > {self.next or '--'}"
