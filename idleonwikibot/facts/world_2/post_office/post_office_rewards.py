"""How a post office box picks its reward, read from ``_customBlock_OfficeboxOrders``.

A completed order hands out a reward picked by a loop::

    for (e = 0; 5 > e;) {
        var s = e++;
        if (i = DNSM, n = c.randomInt(1, Math.round(Math.min(start + shipped/(2*every), last))),
            i.h.PostOfficeDN = n, s >= Math.round(rewards[n][2])) break;
    }

so a reward is picked uniformly among those on offer and thrown back until the
attempt reaches the reward's own column 2, the last attempt standing whatever
it drew. The record keeps the loop as the game writes it, to be run by
:mod:`core.logic.run_statements`; the draw's upper bound, which is how many
rewards are on offer after a number of shipments; and the index the reward is
read back at.

**The minifier folds the statements before a loop into its initializer**, and
this loop's carries the order's reward quantities and their random spread,
which the pick never reads. The record keeps the loop with its initializer's
last assignment only, the one that starts the counter, and refuses a loop
whose initializer does not end in one.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import Block, Fact
from idleonwikibot.facts.shapes.holes import Raw
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.facts.shapes.rules import Parameters
from idleonwikibot.facts.shapes.written import Loop
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class PostOfficeRewardsRecord(Model):
    """The ``post_office_rewards`` record."""

    inputs: list[str]
    statements: list[str]
    picked: str
    offered: str


POST_OFFICE_REWARDS = Fact(
    name="post_office_rewards",
    at=Block("OfficeboxOrders"),
    about="how a post office box picks its reward, and how many are on offer",
    read=Join(
        {
            "inputs": Parameters(),
            "pick": Pieces(
                pieces=(
                    # The loop drawing a reward until one is accepted...
                    "for ($$$; $_; ) { $$$loop }",
                    # ...its draw's upper bound, the last reward on offer...
                    Same("DNSM.h.PostOfficeDN = random.randomInt(1, $offered)"),
                    # ...and the reward read back after it.
                    Same("DNSM.h.PostOfficeDL1 = CustomLists.h.PostOfficePossibleOrders[$_][1][$picked]"),
                ),
                holes={"loop": Loop(), "picked": Raw(uncast=True), "offered": Raw()},
                layout={"statements": ["loop"]},
            ),
        },
        flat=True,
    ),
    gives=PostOfficeRewardsRecord,
    place=Place("Post Office"),
)
