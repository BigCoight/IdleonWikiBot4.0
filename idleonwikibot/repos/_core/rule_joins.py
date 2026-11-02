"""A rule joined straight onto a combined repository's rows: ``Join(Rule(..., mode=Mode.SUMMED), rename={"total": "cost_to_max"})``.

A rule run on each row of the primary (a :class:`~idleonwikibot.repos._core.rule_declaration.Rule` in any
:class:`~idleonwikibot.repos._core.rule_declaration.Mode`, or an ``Answered``) needs a repository of its own
to be built, exported and joined. Written as a join, the combined repository makes that repository when it is
made: named for it and the field the rule fills (``ArcadeShop`` + ``cost_to_max`` -> ``ArcadeShopCostToMax``),
filed at its place, and set in its module, where the registry finds it. Nothing else declares it.
"""

from __future__ import annotations

import sys
import types
from typing import TypeIs

from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.declared import (
    Answered,
    AnsweredRepo,
    PricedRepo,
    SteppedRepo,
)
from idleonwikibot.repos._core.levelled import AtRepo, SummedRepo, TestedRepo
from idleonwikibot.repos._core.rule_declaration import Mode, Rule

#: A rule a join may name in place of a repository.
type RuleDeclaration = Rule | Answered

#: Each mode's repository kind.
_KINDS: dict[Mode, type[AnyRepository]] = {
    Mode.PRICED: PricedRepo, Mode.STEPPED: SteppedRepo, Mode.SUMMED: SummedRepo, Mode.AT: AtRepo, Mode.TESTED: TestedRepo,
}


#: Every repository a rule join made, for the place indexes to leave out: their modules hold no name to import.
_MADE: set[type[AnyRepository]] = set()


def is_rule(source: object) -> TypeIs[RuleDeclaration]:
    """Whether a join's source is a rule declaration, its repository still to be made."""
    return isinstance(source, (Rule, Answered))


def made_by_a_join(repository: type[AnyRepository]) -> bool:
    """Whether ``repository`` was made by a combined repository's rule join."""
    return repository in _MADE


def rule_repository(owner: type[AnyRepository], field: str, declared: RuleDeclaration) -> type[AnyRepository]:
    """The repository running ``declared`` for ``owner``'s field ``field``, made and set in ``owner``'s module.

    Raises:
        TypeError: If the made class is not a repository (a kind missing from :data:`_KINDS`).
    """
    kind, attribute = (AnsweredRepo, "answered") if isinstance(declared, Answered) else (_KINDS[declared.mode], "declared")
    name = owner.__name__.removesuffix("Repo") + "".join(part.capitalize() for part in field.split("_"))

    def body(namespace: dict[str, object]) -> None:
        namespace.update({attribute: declared, "place": owner.place, "__module__": owner.__module__,
                          "__qualname__": name,
                          "__doc__": f"``{declared.rule}`` for {owner.__name__}'s ``{field}``, joined there."})

    made = types.new_class(name, (kind,), exec_body=body)
    if not issubclass(made, AnyRepository):
        raise TypeError(f"{name} is not a repository")
    setattr(sys.modules[owner.__module__], name, made)
    _MADE.add(made)
    return made
