"""What the Hole's bell says each of its four actions does, from the bell screen's text.

The screen draws the chosen action's title and text, each from a list by ``Holes[11][19]``::

    ["Ringing_the_Bell", "Pinging_the_Bell", ...][Holes[11][19]]
    ["Ring_the_bell_to_get_+{_LV_of_a_random_bonus!", "Ping_the_bell_...", ...][Holes[11][19]]

then writes the text's ``{`` as ``ring`` (the levels a ring gives) and its ``}``
as the clean's chance in percent (``bell_method_odds``). The text is the list
the ``{`` is written into; the title list is the other.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.composite import Strings
from idleonwikibot.facts.shapes.holes import Text
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.models._core.base import Model


class BellActionsRecord(Model):
    """The ``bell_actions`` record: each action's title and text, in the screen's order, and what ``{`` is written as."""

    titles: list[str]
    texts: list[str]
    ring: str


_LISTS = Pieces(
    anchor=Literal("BellMethodsNewODDS"),
    pieces=(Each("$lists[0 | Holes[11][19]]"), "$_.replace($_, $brace, $ring)"),
    holes={"lists": Strings(), "brace": Text(("{",)), "ring": Text()},
)


def read_bell_actions(root: Node, source: bytes) -> Record:
    """The two lists, told apart by the ``{`` only the texts hold.

    Raises:
        FactNotFound: If the lists are not one of titles and one of texts, each an action apiece.
    """
    parts = _LISTS(root, source)
    lists = [list(one) for one in parts["lists"]]
    texts = [one for one in lists if any("{" in line for line in one)]
    titles = [one for one in lists if one not in texts]
    if len(texts) != 1 or len(titles) != 1 or len(texts[0]) != len(titles[0]):
        raise FactNotFound(f"bell actions: {len(lists)} lists, not one of titles and one of texts as long")
    return {"titles": titles[0], "texts": texts[0], "ring": parts["ring"]}


BELL_ACTIONS = Fact(
    name="bell_actions",
    at=WHOLE_FILE,
    about="what the Hole's bell says each of its four actions does",
    read=read_bell_actions,
    gives=BellActionsRecord,
)
