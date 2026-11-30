"""The card a trap gives for its critter, and the card a Worship battle gives for its totem.

Neither card is the critter's or the soul's own drop list: those lists hold a
card the game never gives from them. Opening a trap rolls for a card and
picks it by the critter's number, the critter's id with its prefix cut::

    pow(hours * 4, .62) * ArbitraryCode("CardChanceMulti") > 100 * random.randomFloat()
        && (DummyNumber = round(replace(critter, "Critter", "")),
            4 > DummyNumber ? DummyText2 = "CardsD" + (DummyNumber + 18)
            : 8 > DummyNumber ? DummyText2 = "CardsF" + DummyNumber : ...
            : DummyText2 = "Blank", ...)

A Worship battle's end rolls for one and picks it by the map's totem
(``WorshipStuff("TrialType", CurrentMap)``) in a chain of the same kinds.

Each chain is read arm by arm: a test ``n > number`` (``below``) or
``number == n`` (``only``), none for the last, and the card it gives: one id
(``card``), or a prefix and the number (with ``offset`` added). The record:
``{"trap": {"prefix": ..., "arms": [...]}, "worship": {"arms": [...]}}``.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.composite import OneOf, Within
from idleonwikibot.facts.shapes.holes import Int, Text
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.facts.shapes.ladder import AllOf, Ladder
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.models.cards.card_choice import CardChoicesRecord
from idleonwikibot.repos._core.places import Place

#: The scratch text the card's id is written to, then dropped.
PICKED = "DummyText2"

#: One chain of tests on a number, each arm writing the card it gives.
CHAIN = Ladder(
    AllOf((("$below > $_", {"below": Int()}), ("$_ == $only", {"only": Int()}))),
    OneOf((
        # A pattern's ``a + (b + c)`` is read as one sum: the number and its offset are one hole.
        ("offset", f"{PICKED} = $prefix + $sum", {"prefix": Text(), "sum": Within("$_ + $offset", {"offset": Int()})}),
        ("number", f"{PICKED} = $prefix + $_", {"prefix": Text()}),
        ("one", f"{PICKED} = $card", {"card": Text()}),
    ), spread=("sum",)),
    closing=(("below", None), ("only", None)),
)

CARD_CHOICES = Fact(
    name="card_choices",
    at=WHOLE_FILE,
    about="the card a trap gives for its critter and a Worship battle for its totem",
    read=Join(
        {
            # The trap's roll, then the critter's number, then the chain.
            "trap": Pieces(
                (Same('ArbitraryCode("CardChanceMulti") * $_ > $_'
                      ' && (DummyNumber = round(engine.replace("" + $_, $prefix, "")), $arms, $$$)'),),
                {"prefix": Text(), "arms": CHAIN},
                anchor=Literal("RareBonusOnOpen"),
            ),
            # The battle's roll, then the chain on the map's totem.
            "worship": Pieces(
                (Same('$_ > $_ / ArbitraryCode("CardChanceMulti") && ($arms, $$$)'),),
                {"arms": CHAIN},
                anchor=Literal("TrialType"),
            ),
        },
    ),
    gives=CardChoicesRecord,
    place=Place("Cards"),
)
