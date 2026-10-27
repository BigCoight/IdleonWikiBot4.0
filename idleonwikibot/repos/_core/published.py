"""The repositories a fact publishes itself, with no class written for them.

A fact declared with ``publish=OneRow(key, place=…)`` is a repository of one
row: its record, as its model, under ``key``. The class is made here, once per
fact, named ``<Model>Facts`` (or the ``OneRow``'s ``name``), and the registry
lists it beside the written ones. Code that needs the class asks
:func:`published` for it with the declaration, and reads the row with
:meth:`OneRowFacts.row`.
"""

from __future__ import annotations

import types
from functools import cache
from typing import Any

from idleonwikibot.core.extract.facts import FACTS_SECTION, Fact
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.base import Repository


class OneRowFacts[M: Model](Repository[M]):
    """A repository holding one fact's record as its only row."""

    #: The row's key.
    key: str = ""

    def row(self) -> M | None:
        """The row, or None for a build that predates the fact."""
        return self.get(self.key)

    def build(self) -> None:
        raise NotImplementedError


@cache
def published[M: Model](fact: Fact[M]) -> type[OneRowFacts[M]]:
    """The repository ``fact`` publishes.

    Raises:
        TypeError: If the fact is not declared with ``publish=``.
    """
    one = fact.publish
    if one is None:
        raise TypeError(f"{fact.name} is not declared with publish=")
    key = one.key

    def build(self: OneRowFacts[M]) -> None:
        found = self.fact(fact)
        if found is not None:
            self.add(key, found)

    def body(namespace: dict[str, Any]) -> None:
        namespace.update(
            {
                "__module__": fact.read.__module__,
                "__doc__": f"``{fact.name}``, published as one row, ``{key}``: {fact.about}.",
                "place": one.place,
                "sections": (FACTS_SECTION,),
                "key": key,
                "build": build,
            }
        )

    # Subscripted at run time with the declaration's model, which mypy cannot
    # see through; the return type states what the subscription makes.
    base: Any = OneRowFacts
    made: type[OneRowFacts[M]] = types.new_class(
        one.name or f"{fact.gives.__name__}Facts", (base[fact.gives],), {}, body
    )
    return made


def published_repositories(facts: tuple[Fact[Any], ...]) -> tuple[type[Repository[Any]], ...]:
    """The repositories those of ``facts`` declared with ``publish=`` make."""
    return tuple(published(fact) for fact in facts if fact.publish is not None)
