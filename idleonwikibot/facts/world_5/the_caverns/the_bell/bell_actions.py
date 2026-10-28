"""What the Hole's bell says each of its four actions does, from the bell screen's text.

The screen draws the chosen action's title and text, each from a list by ``Holes[11][19]``::

    ["Ringing_the_Bell", "Pinging_the_Bell", ...][Holes[11][19]]
    ["Ring_the_bell_to_get_+{_LV_of_a_random_bonus!", "Ping_the_bell_...", ...][Holes[11][19]]

then writes the text's ``{`` as ``ring`` (the levels a ring gives) and its ``}``
as the clean's chance in percent (``bell_method_odds``). The text is the list
the ``{`` is written into; the title list is the other.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.composite import Strings
from idleonwikibot.facts.shapes.holes import Text
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class BellActionsRecord(Model):
    """The ``bell_actions`` record: each action's title and text, in the screen's order, and what ``{`` is written as."""

    titles: list[str]
    texts: list[str]
    ring: str


BELL_ACTIONS = Fact(
    name="bell_actions",
    at=WHOLE_FILE,
    about="what the Hole's bell says each of its four actions does",
    read=Pieces(
        anchor=Literal("BellMethodsNewODDS"),
        pieces=("$titles[0 | Holes[11][19]]", "$texts[0 | Holes[11][19]]", "$_.replace($_, $brace, $ring)"),
        holes={
            "titles": Strings(lacking="{"),
            "texts": Strings(holding="{"),
            "brace": Text(("{",)),
            "ring": Text(),
        },
        checks=("brace",),
        as_long=(("titles", "texts"),),
    ),
    gives=BellActionsRecord,
    place=Place("The Caverns", "The Bell"),
)
