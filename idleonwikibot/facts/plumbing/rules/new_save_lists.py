"""The save lists a new account holds once loaded: each the rows the game fills it with when the save has none.

A save without ``Sushi`` is given 120 undiscovered tiers (-1) in rows 0 and 1, the rarities and slots after them,
and 100 undiscovered sushi (-1) in row 5, which ``SushiStuff("UniqueSushi")`` counts until the first it meets.
Read by :func:`core.extract.initialised_lists.initialised_rows`.
"""

from __future__ import annotations

from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import Literal
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.initialised_lists import initialised_rows
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The save lists a rule reads that a new save fills only when it loads none.
FILLED_ON_LOAD = ("Sushi",)


@dataclass(frozen=True, eq=False)
class NewSaveLists:
    """``{"lists": {name: rows}}`` for each of ``names`` the code fills; a build before a list leaves it out."""

    names: tuple[str, ...]

    def __call__(self, root: Node, source: bytes) -> Record:
        lists: dict[str, Json] = {}
        for name in self.names:
            rows = initialised_rows(root, source, name)
            if rows is not None:
                lists[name] = [list[Json](row) for row in rows]
        return {"lists": lists}


class NewSaveListsRecord(Model):
    """The ``new_save_lists`` record: each list's rows, by the attribute's name."""

    lists: dict[str, list[list[Literal]]]


NEW_SAVE_LISTS = Fact(
    name="new_save_lists",
    at=WHOLE_FILE,
    about="the rows the game fills a new save's empty lists with when it loads",
    read=NewSaveLists(FILLED_ON_LOAD),
    gives=NewSaveListsRecord,
    place=Place("Rules"),
)
