"""How a repository reads a fact the extract stage took from the game's code.

The facts pass writes the values the game keeps in its code rather than in a
table to one section, ``_customblocks``, each under its own name (see
:mod:`core.extract.facts_pass`). A repository built on one reads it here.

**A build extracted before a fact existed has no record of it**, and is not
wrong for that; a build whose code moved has the section without the record,
which is. The first answers ``None`` quietly, the second records a problem --
so a table short of its code-held column is always either explained by the
build's age or reported.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.repos.base import Repository

#: The section the facts pass writes.
FACTS = "_customblocks"


def code_fact(repo: Repository[Any], name: str) -> Any | None:
    """The record ``name`` of ``_customblocks``, or ``None``.

    ``None`` with no problem where the build has no ``_customblocks`` at all;
    ``None`` with a problem recorded where it has one without this record.
    """
    if not repo.version.has_section(FACTS):
        return None
    found = repo.version.section(FACTS).get(name)
    if found is None:
        repo.version.problem(
            f"{type(repo).__name__}: {name} is not in {FACTS}; the extract stage "
            f"could not read it from this build's code"
        )
    return found
