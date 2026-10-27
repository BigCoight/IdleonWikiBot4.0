"""What the Breeding Arena's Crucible Mode needs and where its bonus rounds are listed."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class CrucibleRules(Model):
    """The Crucible Mode: a second set of the Arena's bonuses.

    The Arena unlocks bonuses by the best round fought (``RANDOlist[arena_list]``
    holds the round of each); the Crucible Mode, owned by the Menagerie unlock
    ``unlock`` (its place in the game's order from 0), unlocks a second set by
    the best Crucible round (``RANDOlist[crucible_list]``).
    """

    unlock: Count
    arena_list: Count
    crucible_list: Count
