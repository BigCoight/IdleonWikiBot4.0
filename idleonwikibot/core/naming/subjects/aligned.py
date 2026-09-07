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

**And only where every row is the same width.** A table of rows has one shape per
row, and its first column is the row's name. A table whose rows differ in width is
not that -- it is a table of *groups*, and column 0 of a group is the group's
first member. ``StampDescriptions`` is three rows of 27, 44 and 57, one per stamp
book, and reading column 0 off it called ``save.StampLevelMAX[0]`` "+{ Base
Damage" -- the first stamp of book A, on a slot holding the whole book. That is
the shape of wrong name this route can produce and a reader cannot spot: it is a
real string from the right table, at the right index, and it is not what the slot
holds.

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
from idleonwikibot.repos.misc.display_name_repo import DisplayNameRepo
from idleonwikibot.repos.names import NameSource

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
    if not isinstance(rows, list) or _grouped(rows):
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


def _grouped(rows: list[Any]) -> bool:
    """Whether this table's rows are groups rather than rows with a name column.

    Measured on the width alone: a table of rows has one shape for all of them,
    and one that does not is a table of bags. Refused wholesale rather than per
    row, because the first member of a bag is a real string from the right table
    and nothing about the row itself says it is not a name.
    """
    widths = {len(row) for row in rows if isinstance(row, list)}
    return len(widths) > 1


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


def spoken(name: str, names: DisplayNameRepo | None) -> tuple[str, str]:
    """A row's first column as a person reads it, and how it got there.

    Most tables open with a name. Some open with an **internal id** --
    ``AnvilProductionInfo`` opens with ``CraftMat1`` -- and an atlas printing
    that has named the slot with a token nobody reads. The game already ships
    the word, so it is asked for.

    **An id that means something in both namespaces keeps its id.** 52 do:
    ``Copper`` is an ore node as a monster and Copper Ore as an item, and
    nothing about an alignment says which namespace this table's column is in.
    :mod:`repos.names` refuses to guess between them and so does this; the id is
    honest and the display name would be confidently wrong one time in two.

    Returns:
        The name to use, and a clause for the evidence saying where it came
        from -- empty where the column was already a name.
    """
    if names is None:
        return readable(name), ""
    found = {
        source: names.resolved(source, name)
        for source in (NameSource.ITEM, NameSource.MONSTER)
    }
    resolved = {source: text for source, text in found.items() if text}
    if len(resolved) != 1:
        return readable(name), ""
    source, text = next(iter(resolved.items()))
    return readable(text), (
        f"the table's column is the internal id `{name}`, which the game ships "
        f"as `{readable(text)}` in its {source.value} names"
    )


def route_for(alignment: Alignment, name: str, said: str = "") -> Route:
    """That the game reads this slot beside the row this name belongs to."""
    return Route(
        origin="paired index",
        strength=Strength.STRONG,
        name=name,
        evidence=f"{alignment.evidence} · {said}" if said else alignment.evidence,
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
            evidence=_length_said(container, held, rows),
            names_alone=False,
        ),
        held,
    )


def _length_said(container: str, held: int, rows: int) -> str:
    """What a save's length is worth against a table, said so a reader can weigh it.

    **A length that merely clears the table corroborates almost nothing**, and
    saying "long enough" of both cases hid that: `AchieveReg` holds exactly the
    420 the table has, while `TowerInfo` holds 93 against 27 rows and would have
    cleared any table under 93. Both used to read the same in the review queue,
    and the second is a refutation test that never fires rather than support.
    """
    if held == rows:
        return (
            f"a real save holds exactly {rows} entries in `{container}`, one for "
            f"every row of the table"
        )
    return (
        f"a real save holds {held} entries in `{container}` against the table's "
        f"{rows}: long enough to leave the alignment standing, with {held - rows} "
        f"spare, and worth nothing beyond that"
    )
