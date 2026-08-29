"""One rock a tunnel can turn up."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, DisplayText, MaybeNumeric, Numeric


class SpelunkingDiscovery(Model):
    """One row of `SpelunkRocks`, plus the tunnel it was found under.

    The section groups its rows by tunnel and the group's position is the only
    thing that says which tunnel a rock belongs to, so `tunnel` is filled in by
    the repository rather than read from a column.

    Four of the eight columns are unnamed. Nothing in the bundle labels them and
    3.0 did not name them either, so they keep neutral names and are asked about
    in `reports/questions-for-the-developer.md` -- a minified position is not a name
    and a confident wrong one is worse (decision 22).
    """

    #: Which tunnel turns this rock up. The group's position in the section.
    tunnel: Count

    name: DisplayText = at(0)
    chance: Numeric = at(1)
    x1: Numeric = at(2)
    value: Numeric = at(3)
    x2: Numeric = at(4)
    x3: Numeric = at(5)
    x4: Numeric = at(6)
    #: A number on the *first* rock of each tunnel -- 1, 50, 1500, up to
    #: 1.75e28 -- and nothing on the other 105, so it is a per-tunnel value
    #: carried on a row. The game writes that nothing as `f`, which
    #: `types.BLANK_WORDS` now reads as blank.
    x5: MaybeNumeric = at(7)

    class Meta:
        width = 8
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
