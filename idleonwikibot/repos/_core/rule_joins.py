"""A rule joined straight onto a combined repository's rows: ``Join(Summed(...), rename={"total": "cost_to_max"})``.

A rule run on each row of the primary (:class:`~idleonwikibot.repos._core.declared.Priced`,
:class:`~idleonwikibot.repos._core.levelled.Summed`, ``At``, ``Tested``, ``Stepped``, ``Answered``) needs a repository of its own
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
    Priced,
    PricedRepo,
    Stepped,
    SteppedRepo,
)
from idleonwikibot.repos._core.levelled import (
    At,
    AtRepo,
    Summed,
    SummedRepo,
    Tested,
    TestedRepo,
)

#: A rule a join may name in place of a repository.
type RuleDeclaration = Priced | Stepped | Summed | At | Tested | Answered

#: Each declaration's repository kind, and the attribute the kind reads it from.
_KINDS: dict[type, tuple[type[AnyRepository], str]] = {
    Priced: (PricedRepo, "priced"), Stepped: (SteppedRepo, "stepped"), Summed: (SummedRepo, "summed"),
    At: (AtRepo, "at_level"), Tested: (TestedRepo, "tested"), Answered: (AnsweredRepo, "answered"),
}


#: Every repository a rule join made, for the place indexes to leave out: their modules hold no name to import.
_MADE: set[type[AnyRepository]] = set()


def is_rule(source: type[AnyRepository] | RuleDeclaration) -> TypeIs[RuleDeclaration]:
    """Whether a join's source is a rule declaration, its repository still to be made."""
    return isinstance(source, (Priced, Stepped, Summed, At, Tested, Answered))


def made_by_a_join(repository: type[AnyRepository]) -> bool:
    """Whether ``repository`` was made by a combined repository's rule join."""
    return repository in _MADE


def rule_repository(owner: type[AnyRepository], field: str, declared: RuleDeclaration) -> type[AnyRepository]:
    """The repository running ``declared`` for ``owner``'s field ``field``, made and set in ``owner``'s module.

    Raises:
        TypeError: If the made class is not a repository (a kind missing from :data:`_KINDS`).
    """
    kind, attribute = _KINDS[type(declared)]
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
