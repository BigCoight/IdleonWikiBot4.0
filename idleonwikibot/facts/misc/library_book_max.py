"""The Talent Book Library's highest book level: its base and what adds to it.

``"maxBookLv" == e ? Math.round(125 + Sailing("ArtifactBonus", 21, 0) + Summoning("WinBonus", 19, 0)
+ 10 * Math.min(Atoms[7], 1) + (Math.min(5, Math.max(0, 5 * AchieveStatus(145))) + SaltLick(4)
+ TaskShopDesc[2][2][11] * Tasks[2][2][2])) : ...`` -- a sum, read term by term:

- a number: the base;
- ``Sailing("ArtifactBonus", n, 0)``: sailing artifact ``n``'s main bonus;
- ``Summoning("WinBonus", n, 0)``: summoning win bonus ``n``, which grows with wins;
- ``k * Math.min(Atoms[n], 1)``: ``k`` once atom ``n`` has a level;
- ``Math.min(m, Math.max(0, k * AchieveStatus(n)))``: up to ``m`` for achievement ``n``;
- ``SaltLick(n)``: Salt Lick upgrade ``n``'s bonus;
- ``TaskShopDesc[s][r][11] * Tasks[2][s][r]``: merit row ``r`` of shop ``s``, its amount per level times its level.
"""

from __future__ import annotations

from collections.abc import Mapping

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.composite import Terms
from idleonwikibot.facts.shapes.holes import HoleType, Int
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.values import dug, rows, table, whole
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The branch that gives the highest book level.
BRANCH = "maxBookLv"

INDEX = {"index": Int()}
LEVELS = {"levels": Int(), "index": Int()}

#: Each kind of term, by the name the record gives it.
KINDS: tuple[tuple[str, str, Mapping[str, HoleType]], ...] = (
    ("artifact", 'Sailing("ArtifactBonus", $index, 0)', INDEX),
    ("win_bonus", 'Summoning("WinBonus", $index, 0)', INDEX),
    ("atom", "min(Atoms[$index], 1) * $levels", LEVELS),
    ("achievement", "min($levels, max(0, AchieveStatus($index) * $_))", LEVELS),
    ("salt_lick", "SaltLick($index)", INDEX),
    ("merit", "CustomLists.h.TaskShopDesc[$shop][$row][11] * Tasks[2][$_][$_]", {"shop": Int(), "row": Int()}),
)

#: ``"maxBookLv" == e ? Math.round(<base> + <terms>) : ...``.
SUM = Terms(kinds=tuple((pattern, holes) for _name, pattern, holes in KINDS))


def _record(values: dict[str, Json]) -> Record:
    """The base, and each term with what it reads.

    Raises:
        FactNotFound: If the sum has no base.
    """
    read = table(values["sum"])
    if read["base"] is None:
        raise FactNotFound(f"{BRANCH} has no base")
    terms: list[Json] = []
    for term in rows(read, "terms"):
        kind = KINDS[dug(term, int, "kind")][0]
        fields = ("shop", "row") if kind == "merit" else ("levels", "index") if kind in {"atom", "achievement"} else ("index",)
        terms.append({"kind": kind, **{name: term[name] for name in fields}})
    return {"base": whole(read, "base"), "terms": terms}


class LibraryBookMaxRecord(Model):
    """The ``library_book_max`` record: the base and each term."""

    base: int
    terms: list[dict[str, int | str]]


#: The Talent Book Library's highest book level.
LIBRARY_BOOK_MAX = Fact(
    name="library_book_max",
    at=WHOLE_FILE,
    about="the Talent Book Library's highest book level: its base and what adds to it",
    read=Pieces(
        (f'$_ == "{BRANCH}" ? round($sum) : $_',), holes={"sum": SUM}, anchor=Literal(BRANCH), record=_record,
    ),
    gives=LibraryBookMaxRecord,
    place=Place("Talent Book Library"),
)
