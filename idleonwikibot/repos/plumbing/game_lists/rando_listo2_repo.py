"""The second positional list-of-lists, ``RandoListo2``.

Fifteen unlabelled arrays with the same problem and the same guard as
``RANDOlist``: the names live outside the game, in
``overrides/tables/randolisto2.toml``, and each carries a sample of the contents
it was assigned to so a row that moves is reported rather than mislabelled.

**Exactly one entry is read by a named rule** -- row 8, by ``BonusAmountcook``
-- so for the other fourteen a reader's name is not available the way it usually
is for ``RANDOlist``. What names an entry here is its own contents, which are
unusually explicit: whole sentences describing what a thing does, and two
families of equal-width rows that line up name against description.
"""

from __future__ import annotations

import typing

from idleonwikibot.models.overrides.tables.randolisto2 import Randolisto2File
from idleonwikibot.models.plumbing.game_lists.rando_list import RandoListNames
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import RandoListRepo


class RandoListo2Repo(RandoListRepo):
    """Named access to ``RandoListo2``.

    Everything it does is :class:`RandoListRepo`'s; only the section it reads and
    the file naming that section differ.
    """

    sections = ("RandoListo2",)
    place = Place("Game Lists")
    names_file: typing.ClassVar[type[RandoListNames]] = Randolisto2File
