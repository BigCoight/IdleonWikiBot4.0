"""How the Cards screen counts a card set's tier.

The set's tier is its cards' levels added up, over the cards it holds, rounded down. A slot named ``Blank``
is no card. The screen shows the levels the next tier needs::

    floor(cards * (min(round(5 + Spelunk("6starCards", 0, 0)), floor(levels / max(cards, 1))) + 1))

``6starCards`` answers 1 once six-star cards are unlocked, 0 before.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Code, Int
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models.cards.card_sets.card_set_tier import CardSetTierCount
from idleonwikibot.repos._core.places import Place

CARD_SET_TIERS = Fact(
    name="card_set_tiers",
    at=WHOLE_FILE,
    about="how many tiers the Cards screen counts a card set up to, each as many card levels as the set holds cards",
    read=Pieces(
        anchor=Literal("6starCards"),
        pieces=(
            '$cards * (min(round($held + Spelunk("6starCards", 0, 0)), floor($levels / max($cards, 1))) + $next)',
        ),
        holes={"cards": Code(), "levels": Code(), "held": Int(), "next": Int()},
        record=lambda found: {"held": found["held"], "next": found["next"]},
    ),
    gives=CardSetTierCount,
    place=Place("Card Sets"),
)
