"""A term's key read from the code it calls: the inputs indexing the list its repository reads.

``Holes("CosmoBonusQTY", t, i)`` runs a branch that reads ``CosmoUpgrades[t][i]``; ``CosmoUpgrades`` is
a section of the term's repository, so the row's key is arguments 1 and 2 (`code_lists.code_indexes`).
``overrides/names/bonus_terms.toml`` names the repository, which the code cannot choose where several
read one list; the key is the code's. A file entry leaves the key out where the code shows it, and one
that still writes it is reported, so the file only shrinks.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import replace

from idleonwikibot.core.bonuses.code_lists import code_indexes
from idleonwikibot.core.bonuses.resolve import Source
from idleonwikibot.facts.plumbing.bonus_index.stat_formulas import StatFormulasRecord


def code_key(record: StatFormulasRecord, call: str, dispatch: str, repository: str, slot: int | None,
             readers: Mapping[str, Iterable[str]]) -> int | list[int] | None:
    """The argument (or arguments, outermost first) holding the row's key, as the called branch reads a
    list of ``repository``; None where the branch is not read, reads no such list, or reads it two ways.

    A branch chosen by ``dispatch`` takes it as argument 0, so its inputs count from 1. A ``slot`` is the
    last index of the list, not part of the key.
    """
    rule = record.rule(call, dispatch or call)
    if rule is None:
        return None
    shift = 1 if dispatch else 0
    keys = {tuple(one + shift for one in key) for name, key in code_indexes(rule.code, rule.inputs).items()
            if repository in readers.get(name, ())}
    if slot is not None:
        keys = {key[:-1] for key in keys if len(key) > 1 and key[-1] == slot}
    if len(keys) != 1:
        return None
    (key,) = keys
    return key[0] if len(key) == 1 else list(key)


def keyed_from_code(sources: Iterable[Source], record: StatFormulasRecord,
                    readers: Mapping[str, Iterable[str]]) -> tuple[tuple[Source, ...], list[str]]:
    """``sources`` with each call's key from the code where the file leaves it out, and the problems.

    A source whose file writes the key the code shows is kept and reported. One with no key in the file
    and none in the code is left out and reported, unless it reads no key (a ``prefix`` dispatch, or
    ``#all`` rows): reading key 0 in its place would be a guess.
    """
    kept: list[Source] = []
    problems: list[str] = []
    for at, source in enumerate(sources):
        shown = code_key(record, source.call, source.dispatch, source.repository, source.slot, readers) \
            if source.call else None
        said = f"bonus_terms source {at} ({source.call}{'.' + source.dispatch if source.dispatch else ''})"
        if source.key is None and shown is not None:
            source = replace(source, key=shown)
        elif source.key is None and source.call and not source.prefix and source.match != "#all":
            problems.append(f"{said}: no key in the file, and the code shows none")
            continue
        elif source.key is not None and shown == source.key:
            problems.append(f"{said}: the code shows its key {shown}; leave it out of the file")
        elif source.key is not None and shown is not None:
            problems.append(f"{said}: the file's key {source.key} is not the code's {shown}")
        kept.append(source)
    return tuple(kept), problems
