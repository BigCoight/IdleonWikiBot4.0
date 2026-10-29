"""Reading several entries of one ragged section as the columns of one table.

`Research`, `Spelunky`, `SummonEnemies` and their like are lists of unrelated
lists read by position. Where the game's code reads entries ``a``, ``b`` and
``c`` at the same index -- one names a thing, the next describes it, the third
fills the description -- they are one table stored as columns, and a repository
reads them through :func:`in_step`.

**In step is proved by the code, never by equal lengths.** Two entries of the
same length are a coincidence until a rule reads both at one index; the caller
cites that rule. What this checks is the other direction: entries that are one
table and have come apart are reported rather than zipped short.
"""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.declared_sections import rows_of


def in_step(
    repo: AnyRepository, section: str, *indexes: int
) -> list[list[str]] | None:
    """The entries of ``section`` at ``indexes``, cut to the rows all of them hold.

    Returns ``None``, with a problem recorded against the version, when the
    section does not reach the highest index: its layout has changed, and the
    entries now there are another table's. Entries of different lengths are
    reported and read as far as the shortest.
    """
    found = rows_of(repo.version, Texts, section)
    if max(indexes) not in found:
        repo.version.problem(
            f"{type(repo).__name__}: {section} has {len(found)} entries and this "
            f"reads {sorted(indexes)}. The list's layout may have changed."
        )
        return None
    columns = [list(found[index].values) for index in indexes]
    lengths = [len(column) for column in columns]
    if len(set(lengths)) > 1:
        repo.version.problem(
            f"{type(repo).__name__}: {section} entries {list(indexes)} hold "
            f"{lengths} values; only the first {min(lengths)} are read together"
        )
    reach = min(lengths)
    return [column[:reach] for column in columns]
