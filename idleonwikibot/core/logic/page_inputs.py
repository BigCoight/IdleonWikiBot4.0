"""A page's inputs in a run: the scratch maps they sit under, and which reach the rules a run calls.

A rule tests a scratch map for an input's entry (``hasOwnProperty``) before it reads the input, and the game
fills the entry before the rule runs. An input a rule reads in its own code is its own: a rule it calls that
reads a term of the same name reads it for another argument (``UpgVault[t]`` for another upgrade). One it does
not read is passed on, to the called rule that reads it (``TomePTS`` to ``TomePCT``)."""

from __future__ import annotations

from collections.abc import Collection, Mapping, Sequence

from idleonwikibot.core.extract.evaluated import Evaluated
from idleonwikibot.core.extract.rule_reads import rule_reads
from idleonwikibot.core.logic.run_rule import parsed_expression, parsed_statements


def held_inputs(scratch: dict[str, Evaluated], inputs: Mapping[str, Evaluated], attributes: frozenset[str]) -> None:
    """Give ``scratch`` each map entry a page input sits under (``TomeQTY`` for ``DNSM.h.TomeQTY[t]``): the game
    fills the entry before a rule reads it, and a rule tests for it (``hasOwnProperty``)."""
    for term in inputs:
        attribute, _, rest = term.partition(".h.")
        key = rest.split("[", 1)[0].split(".", 1)[0]
        if attribute not in attributes or not key:
            continue
        held: dict[str, Evaluated] = dict(_entries(scratch.get(attribute)))
        if key not in held:
            # The map is new, or a run before held it without the entry: it is rebuilt with it.
            scratch[attribute] = {"h": {**held, key: {}}}


def _entries(found: Evaluated) -> Mapping[str, Evaluated]:
    """A scratch map's entries (its ``h``); none where it holds none."""
    held = next((value for key, value in found.items() if key == "h"), None) if isinstance(found, Mapping) else None
    return {str(key): value for key, value in held.items()} if isinstance(held, Mapping) else {}


def passed_on(inputs: Mapping[str, Evaluated], expression: str, statements: Sequence[str], arguments: Sequence[str]) -> dict[str, Evaluated]:
    """The inputs a rule passes on to the rules it calls: those its own code does not read."""
    own = own_terms(expression, tuple(statements), tuple(arguments))
    return {term: value for term, value in inputs.items() if term not in own}


#: Each rule's own terms, by its code and arguments: a run asks for them once per call.
_OWN: dict[tuple[str, tuple[str, ...], tuple[str, ...]], frozenset[str]] = {}


def own_terms(expression: str, statements: tuple[str, ...], arguments: tuple[str, ...]) -> frozenset[str]:
    """Every term a rule's own code reads, by the runner's names."""
    key = (expression, statements, arguments)
    if key in _OWN:
        return _OWN[key]
    _tree, code = parsed_expression(expression)
    prelude = (parsed_statements(statements)[1],) if statements else ()
    _OWN[key] = frozenset(rule_reads(code, arguments, prelude).terms)
    return _OWN[key]


def as_read(term: str, terms: Collection[str], renamable: Collection[str]) -> str:
    """``term`` as a rule of this build reads it, where the build names some of its names afresh.

    A declared term the rule does not read is matched to the one term of ``terms`` that differs from it
    only in names of ``renamable`` (a rule's parameters, the locals of a site's scope), each declared
    name standing for one of them throughout: ``ArcadeUpg[t]`` is ``ArcadeUpg[i]`` where the build names
    the parameter ``i``. With none or several, it stays as declared, and the check refuses it.
    """
    if term in terms:
        return term
    alike = [one for one in terms if _renamed(term, one, renamable)]
    return alike[0] if len(alike) == 1 else term


def _renamed(declared: str, found: str, renamable: Collection[str]) -> bool:
    """Whether ``found`` is ``declared`` with some names written as names of ``renamable``, one for one."""
    ours, theirs = _tokens(declared), _tokens(found)
    if len(ours) != len(theirs):
        return False
    names: dict[str, str] = {}
    for one, other in zip(ours, theirs, strict=True):
        if other in renamable and _is_name(one):
            if names.setdefault(one, other) != other:
                return False
        elif one != other:
            return False
    return len(set(names.values())) == len(names)


def _tokens(term: str) -> list[str]:
    """``term``'s names and numbers whole, and each other character on its own, spaces dropped."""
    tokens: list[str] = []
    for one in term:
        if one.isspace():
            continue
        if (one.isalnum() or one in "_$") and tokens and _is_word(tokens[-1]):
            tokens[-1] += one
        else:
            tokens.append(one)
    return tokens


def _is_word(token: str) -> bool:
    return token[-1].isalnum() or token[-1] in "_$"


def _is_name(token: str) -> bool:
    return _is_word(token) and not token[0].isdigit()
