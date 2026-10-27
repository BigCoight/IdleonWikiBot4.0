"""A repository holding one code fact's record as its only row.

A fact read as one record (a table of rules, a fill, a board) is published by a
class in its place: ``source_fact`` names the fact, ``key`` the row's key, and
``place`` the system it is filed under. Read the row with :meth:`OneRowFacts.row`.
"""

from __future__ import annotations

from typing import Any, ClassVar

from idleonwikibot.core.extract.facts import FACTS_SECTION, Fact
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.base import Repository


class OneRowFacts[M: Model](Repository[M]):
    """A repository holding one fact's record as its only row."""

    #: The fact whose record is the row.
    source_fact: ClassVar[Fact[Any]]
    #: The row's key.
    key: str = ""
    sections = (FACTS_SECTION,)

    def row(self) -> M | None:
        """The row, or None for a build that predates the fact."""
        return self.get(self.key)

    def build(self) -> None:
        fact = type(self).source_fact
        found = self.fact(fact)
        if found is None:
            self.version.problem(f"{type(self).__name__}: {FACTS_SECTION} holds no {fact.name} record on this build")
            return
        self.add(self.key, found)
