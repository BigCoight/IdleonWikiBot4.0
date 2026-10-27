"""What each Arcade bucket reward hands out, read from the code that grants it.

The Arcade screen's ``_customEvent_PachiStuff2`` draws a number per bucket and,
by threshold, runs one branch. Each branch grants its reward and then names it
by setting the reward's id::

    .583 > this._DN3 ? (OptionsListAccount[75] = ... + Math.round(3 + ...), this._TRIGGEREDtext = "a7") : ...
    .88 > this._DN3 ? (givReward("Gfoodcoupon", 1, "arcade"), this._TRIGGEREDtext = "a15") : ...

so a reward id's grant is what its branch does before naming it: an item
(``givReward``), an account slot raised, a currency, gems, money, a picture
placed on the board (the dice), or a portal (the branch first sets
``_TRIGGEREDtext`` to ``d<n>`` and opens it). The Pachinko holes, handled in
the same event, reuse some ids; their grants agree with the buckets'. A reward granted in
several buckets is granted the same way in each; the amounts are the reward
list's (``ArcadeRewardPossibilities``).

**A reward that hands out one of several items picks it by a draw**: the
bucket's own (``.35>this._DN3``, each item ``below`` a threshold, the last
taking the rest up to the branch's ``upper`` bound) or a fresh one
(``.08>c.randomFloat()``, each item at a ``chance`` of what is left).

**Each bucket's draw** (``buckets``): a ball landing in bucket ``n`` runs the
branch ``if ("a<n>" == this._TRIGGEREDtext)``, which draws once and walks a
chain of thresholds, an ``if``/``else`` chain or a conditional chain::

    this._DN3 = c.randomFloat(), .25 > this._DN3 ? (... "a7") : .31 > this._DN3 ? (... "a18") : ...

Each reward named in the chain takes the draw from the threshold before it to
its own (the last to 1), so its chance in that bucket is the code's, whatever
the bucket's panel (``ArcadeRewardPossibilities``) says. A branch that only
proceeds when a further condition holds (``.82 > this._DN3 && -1 == ...``) is
read at its threshold. A bucket with no draw grants its reward outright, from
0 to 1.

What a branch does is read on its canonical tree: each grant is an assignment
or a call a pattern matches.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.one.arcade_grants import ArcadeGrants
from idleonwikibot.models._core.base import Model


class GrantedItem(Model):
    """An item a reward hands out, and its quantity; ``below`` or ``chance`` where a roll picks it."""

    item: str
    qty: int
    below: float | None = None
    chance: float | None = None


class Grant(Model):
    """What one reward hands out: items, slots, currencies, gems, money, a placed
    item or a portal, as the grant event's branch for it does."""

    items: list[GrantedItem] | None = None
    #: The roll's upper bound, where the items are picked by one.
    upper: float | None = None
    portal: str | None = None
    slots: list[int] | None = None
    placed: str | None = None
    money: bool | None = None
    currencies: list[str] | None = None
    gems: bool | None = None


class Draw(Model):
    """One reward of a bucket's draw: it is granted when the draw falls from ``lower`` to ``upper``."""

    reward: str
    lower: float
    upper: float


class ArcadeGrantsRecord(Model):
    """The ``arcade_grants`` record: each reward's grant, by reward id, and each bucket's draw, by tier."""

    grants: dict[str, Grant]
    #: None on a record read before the draws were.
    buckets: dict[str, list[Draw]] | None = None


ARCADE_GRANTS = Fact(
    name="arcade_grants",
    at=WHOLE_FILE,
    about="what each Arcade bucket reward hands out, from the code that grants it",
    read=ArcadeGrants(),
    gives=ArcadeGrantsRecord,
)
