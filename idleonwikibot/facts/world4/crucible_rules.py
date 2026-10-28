"""The Breeding Arena's Crucible Mode: its Menagerie unlock and the lists of rounds that open bonuses.

The talent scan counts the bonuses open for each of the Arena's two modes::

    arena = 0 ... for (s < 16 && best >= RANDOlist[53][r]) arena = r + 1
    arenaCruc = 0, 1 == MenagerieStuff("UnlockOwned", 8, 0) ... RANDOlist[115][r]

No table says which unlock the second mode needs or which list holds its rounds.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.facts.shapes.values import entries
from idleonwikibot.models._core.crucible_rules import CrucibleRules
from idleonwikibot.repos._core.places import Place


def _record(holes: dict[str, Json]) -> Record:
    """The arena's list is the first the scan reads, the Crucible's the second.

    Raises:
        FactNotFound: If the scan reads other than two lists.
    """
    lists = entries(holes, "list")
    if len(lists) != 2:
        raise FactNotFound(f"the arena scan reads {len(lists)} round lists, not the arena's and the Crucible's")
    return {"unlock": holes["unlock"], "arena_list": lists[0], "crucible_list": lists[1]}


CRUCIBLE_RULES = Fact(
    name="crucible_rules",
    at=WHOLE_FILE,
    about="the Arena's Crucible Mode: its Menagerie unlock and the lists of rounds that open each mode's bonuses",
    read=Pieces(
        anchor=Name("arenaCruc"),
        pieces=(
            "$_.arenaCruc = 0, 1 == MenagerieStuff(\"UnlockOwned\", $unlock, 0)",
            Each("OptionsListAccount[$_] >= CustomLists.h.RANDOlist[$list][$_]"),
        ),
        holes={"unlock": Int(), "list": Int()},
        record=_record,
    ),
    gives=CrucibleRules,
    place=Place("Breeding", "Pet Arena"),
)
