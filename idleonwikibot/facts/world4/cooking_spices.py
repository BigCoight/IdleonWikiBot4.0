"""Which Breeding territory forages each Cooking spice, as the game's code assigns them.

A territory's trek gives ``"CookingSpice" + i``, ``i`` the territory's place in
the save's list, and ``_customBlock_Breeding("TerritoryID")`` maps that place to
the territory table's row::

    Math.round(i + Math.floor((i + offset) / per))

so from the place where ``i + offset`` reaches ``per`` the row is one further on:
the territory table holds a row no spice comes from (``BRuh``, a boss fight).
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model


def read_cooking_spices(root: Node, source: bytes) -> Record:
    """``{"offset", "per"}`` of ``TerritoryID``, once the spice is shown to be the place.

    Raises:
        FactNotFound: If the trek does not give ``CookingSpice`` by place, or
            ``TerritoryID`` is not the shape above.
    """
    text = text_of(root, source).replace("c.asNumber", "")
    if not re.search(r'getGameAttribute\("Territory"\)\[i\]\[3\]="CookingSpice"\+i', text):
        raise FactNotFound("a territory's trek does not give CookingSpice by its place")
    found = set(re.findall(r'"TerritoryID"==e\)return [^;]*?Math\.round\(i\+Math\.floor\(\(i\+(\d+(?:\.\d+)?)\)/(\d+)\)\)',
                           text))
    if len(found) != 1:
        raise FactNotFound(f"TerritoryID: {len(found)} matches of the known shape")
    offset, per = found.pop()
    return {"offset": float(offset), "per": int(per)}


class CookingSpicesRecord(Model):
    """The ``cooking_spices`` record."""

    offset: float
    per: int


COOKING_SPICES = Fact(
    name="cooking_spices",
    at=WHOLE_FILE,
    about="which Breeding territory forages each Cooking spice",
    read=read_cooking_spices,
    gives=CookingSpicesRecord,
)
