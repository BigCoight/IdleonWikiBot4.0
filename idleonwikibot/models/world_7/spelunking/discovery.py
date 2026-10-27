"""One rock a tunnel can turn up."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.types import Count, DisplayText, MaybeNumeric, Numeric


class SpelunkingDiscovery(Model):
    """One row of `SpelunkRocks`, plus the tunnel it was found under.

    The section groups its rows by tunnel and the group's position is the only
    thing that says which tunnel a rock belongs to, so `tunnel` is filled in by
    the repository rather than read from a column.

    **Six of the eight columns are named by the wiki's own table headers**, which
    is the test this project applies: the game or the wiki names a column, or it
    keeps a neutral one. `Spelunking` heads its per-tunnel tables *POW
    Requirement*, *POW Requirement Multi*, *Health*, *Amber Amount Multiplier*
    and *Minimum Depth To Spawn*, and every one of them agrees with a column
    here on all 89 rocks both sides carry -- 88 for the amber multiplier, where
    one row differs.

    The eighth is the developer's own, and it is the one the wiki had nothing
    to say about: a flag on 11 of the 115 rocks.
    """

    #: Which tunnel turns this rock up. The group's position in the section.
    tunnel: Count

    name: DisplayText = at(0)

    #: The POW requirement, before the two multiplications that make it the
    #: number a player sees: **`pow_base` x 100 x the tunnel's
    #: :attr:`tunnel_pow_factor`**, which reproduces the wiki's own figure on
    #: all 89 rocks. Not the requirement on its own, so it is not called that.
    pow_base: Numeric = at(1)

    health: Numeric = at(2)

    #: The wiki's *Amber Amount Multiplier*.
    amber_multiplier: Numeric = at(3)

    #: 0 on 104 rocks and 1 on 11. A flag, and nothing says what it selects.
    #: The developer's notes: `inf POW scaling?` -- their own shorthand, the
    #: question mark included. `0` on 104 of the 115 rocks and `1` on the
    #: other 11, which is the shape a yes-or-no column has.
    infinite_pow_scaling: Numeric = at(4)

    #: The wiki's *POW Requirement Multi*. 1 on 105 of the 115 rocks, and the
    #: page prints an em dash rather than a number where it is -- so the eight
    #: rows carrying anything else are the whole of the evidence, and all eight
    #: agree.
    pow_multi: Numeric = at(5)

    #: The wiki's *Minimum Depth To Spawn*. Counted as the game counts, from
    #: zero: the first rock of a tunnel spawns at 0.
    minimum_depth: Numeric = at(6)

    #: The tunnel's own POW factor, carried on its *first* rock and nothing on
    #: the other 105 -- 1, 50, 1500, up to 1.75e28, one per tunnel. It is what
    #: turns :attr:`pow_base` into the requirement a player is shown. The game
    #: writes the nothing as `f`, which `types.BLANK_WORDS` reads as blank.
    tunnel_pow_factor: MaybeNumeric = at(7)

    class Meta:
        width = 8
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
