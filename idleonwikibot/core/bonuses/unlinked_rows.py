"""The rows of the bonus systems that no stat formula reads as a term, with where the code may read them.

A system's rows are read by a call with the row's number, by their key in a table the game fills, or straight from the list that holds
their levels: Ender Pearl is ``min(6, save.Sailing[3][36])``, never ``ArtifactBonus``. The list is
read from the rule that works the system's values out: the one save list it indexes by the row's
own number (``save.Sailing[3][floor(i)]`` beside ``ArtifactInfo[floor(i)]``).
"""

from __future__ import annotations

import re
from collections.abc import Iterable, Mapping
from dataclasses import dataclass

from idleonwikibot.core.bonuses.formulas import Formulas
from idleonwikibot.core.bonuses.game_code import GameCode
from idleonwikibot.core.bonuses.resolve import Resolver, Source
from idleonwikibot.core.bonuses.terms import Argument, Term
from idleonwikibot.core.logic.blocks import group_of
from idleonwikibot.core.logic.report import RENAME

#: A save list read by one of the rule's inputs: ``save.Sailing[3][floor(i)]``.
_BY_INPUT = re.compile(r"save\.(\w+)((?:\[\d+\])*)\[(?:floor|round)?\(?([a-z])\)?\]")

_INDEX = re.compile(r"\d+")


@dataclass(frozen=True, slots=True)
class Unlinked:
    """One row no stat's grant names, and the terms the code would read it by."""

    repository: str
    key: str
    text: str
    terms: tuple[Term, ...]


def level_list(rule: str) -> tuple[str, tuple[int, ...]] | None:
    """The one save list ``rule`` indexes by an input of its own: its name and literal indexes; None where it
    reads none, or several."""
    found = {(group_of(one, 1), tuple(int(group_of(step, 0)) for step in _INDEX.finditer(group_of(one, 2))))
             for one in _BY_INPUT.finditer(rule)}
    return next(iter(found)) if len(found) == 1 else None


def _number(key: str) -> Argument:
    return int(key) if key.lstrip("-").isdigit() else key


def _terms(source: Source, key: str, slot: tuple[str, tuple[int, ...]] | None) -> tuple[Term, ...]:
    """The call by the row's number, and the level the row holds where the system's list is known."""
    if source.table:
        return (Term("table", source.table, (_number(key),)),)
    called = Term("call", source.call, (source.dispatch, _number(key)) if source.dispatch else (_number(key),))
    held = _number(key)
    return (called, Term("save", slot[0], (*slot[1], held))) if slot is not None and isinstance(held, int) else (called,)


def unlinked_rows(resolver: Resolver, linked: Iterable[tuple[str, str]], code: GameCode, formulas: Formulas) -> list[Unlinked]:
    """Every row a system read by one number or key holds that ``linked`` (repository and key) does not name."""
    known = set(linked)
    systems = {repository for repository, _ in known}
    found: dict[tuple[str, str], Unlinked] = {}
    for source in resolver.sources:
        plain = (source.call or source.table and not source.dispatch) and not (source.prefix or source.via_repository or source.key_divisor or source.key_offset
                                     or source.key_times != 1 or source.key_prefix or isinstance(source.key, list)
                                     or source.match == "#all")
        if not plain or source.repository not in systems:
            continue
        block = RENAME.get(source.call, source.call)
        rule = formulas.rule_of(source.call, source.dispatch) if source.dispatch else f"{block}.{block}"
        slot = level_list(code.texts[rule]) if source.call and rule is not None and rule in code.texts else None
        for key, numbers in resolver.keys_of(source).items():
            if (source.repository, key) in known or (source.repository, key) in found:
                continue
            words = resolver.words(source, key) or _name(resolver.repositories[source.repository][key])
            if words:
                found[(source.repository, key)] = Unlinked(source.repository, key, words, _terms(source, numbers[0], slot))
    return list(found.values())


def _name(row: Mapping[str, object]) -> str:
    name = row.get("name")
    return name if isinstance(name, str) else ""
