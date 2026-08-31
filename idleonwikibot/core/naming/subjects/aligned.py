"""Naming a save slot from the shipped row the game reads beside it.

:mod:`extract.paired` finds that the game reads ``save.TowerInfo[9 + t]`` and
``CustomLists.TowerInfo[9 + t]`` in one expression, ninety times. That says the
container is indexed by that table's rows. This turns it into a name: row 9 of
``TowerInfo`` is ``Pulse_Mage``, so ``save.TowerInfo[9]`` is the Pulse Mage's
level, and rows 9 to 17 are the nine towers the maintainer set out to have named.

## Which column names a row, and which only describes one

**The table's rows must be lists.** ``MapAFKtarget`` is 327 single strings, and a
row that *is* one value has no column identifying it -- the value is its
contents. Naming ``save.MapBon[n]`` after it would call slot after slot
"Nothing", which is what ``MapAFKtarget[n]`` holds and not what row n is.

**Column 0, and only where it does not repeat.** A name standing against two rows
identifies neither: ``MapDispName`` has 161 repeats in 327 rows, so a name taken
from it would be right about which map only half the time. Rows whose column 0 is
unique are named and the rest are not, which is a decision per slot rather than
per table -- ``PrayerInfo`` names 20 of its 25 rows and refuses the five that
share a word.

## What a real save is worth here, and what it is not

**A value refutes on its own and supports only beside something the code already
said.** The code has said something -- the pairing -- so a save's *length* is
worth reading beside it: a container at least as long as the table it is aligned
to corroborates by a route that owes the bundle nothing, and one shorter refutes
the tail outright, which is why a slot past the end of the save is left unnamed
however clearly the table names its row.

**Decision 76 still binds.** It refuses a name taken because the names match, and
nothing here reads a name to find a pairing: ``save.AnvilPA`` is aligned to
``AnvilProductionInfo`` and ``save.UpgVault`` to ``UpgradeVault`` on the index
expression alone. ``save.Research[1]`` against ``Research[1]`` -- 76's own
failure -- is refused before it reaches this module, because a literal index is
evidence of nothing.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.paired import Alignment
from idleonwikibot.core.naming.verdicts import Route, Strength
from idleonwikibot.core.save.evidence import Corpus

#: What a shipped row is called, where anything is: the first column, which is
#: the one the game draws on screen for every table this route reaches.
NAME_COLUMN = 0


def named_rows(rows: Any) -> dict[int, str]:
    """Which rows of a shipped table carry a name, and what it is.

    Args:
        rows: The section as extracted -- a list of rows, or anything else, in
            which case nothing is named.

    Returns:
        Row index to name, for the rows whose first column is text that does not
        repeat anywhere else in the column. Empty where the table has no column
        of names at all.
    """
    if not isinstance(rows, list):
        return {}
    spelled: dict[int, str] = {}
    for index, row in enumerate(rows):
        if not isinstance(row, list) or not row:
            continue
        first = row[NAME_COLUMN]
        if not isinstance(first, str) or _is_a_number(first):
            continue
        spelled[index] = first
    seen: dict[str, int] = {}
    for name in spelled.values():
        seen[name] = seen.get(name, 0) + 1
    return {index: name for index, name in spelled.items() if seen[name] == 1}


def _is_a_number(text: str) -> bool:
    """Whether this column holds a figure rather than a word.

    ``StarQuests`` opens with ``"0"``, and a slot called "0" is worse than a slot
    called nothing: the bare index at least admits it is unidentified.
    """
    stripped = text.replace(".", "").replace("-", "").replace("_", "").strip()
    return not stripped or stripped.isdigit()


def readable(name: str) -> str:
    """A shipped name as a person writes it.

    The game stores every name with underscores for spaces, because its own text
    format splits on whitespace. Storing ``Pulse_Mage`` in a file a person reads
    and edits would carry the game's encoding into the atlas for no reason.
    """
    return " ".join(name.replace("_", " ").split())


def route_for(alignment: Alignment, name: str) -> Route:
    """That the game reads this slot beside the row this name belongs to."""
    return Route(
        origin="paired index",
        strength=Strength.STRONG,
        name=readable(name),
        evidence=alignment.evidence,
    )


def corroboration(
    corpus: Corpus | None, container: str, rows: int
) -> tuple[Route | None, int | None]:
    """What four real saves say about an alignment's shape.

    Returns:
        The corroborating route, where a save holds a list at least as long as
        the table, and how many entries the newest save holds -- ``None`` where
        no save reaches the container at all, which is neither support nor
        refutation. A save *shorter* than the table refutes the tail, and the
        length comes back so the caller can leave those slots alone.
    """
    if corpus is None:
        return None, None
    newest = corpus.evidence(container, ()).newest
    if not newest.reached or not isinstance(newest.value, list):
        return None, None
    held = len(newest.value)
    if held < rows:
        return None, held
    return (
        Route(
            origin="saves",
            strength=Strength.STRONG,
            name=None,
            evidence=f"a real save holds {held} entries in `{container}`, "
            f"which is long enough for all {rows} rows of the table",
            names_alone=False,
        ),
        held,
    )
