"""The expressions the game returns for its derived tables, stored to be run.

A table the game computes -- a cost per purchase, a chance per spawn -- has no
list behind it. What it has is a branch of a dispatch function whose value is
the table's formula::

    if ("NewCaptBoatSlot" == e) return 0 == t ? (60*i + 15*Math.pow(i,2.2)) ... : ...

This reads such a branch into a record: the expression as the bundle writes
it, the inputs it takes, and any statements that run before it. A repository
runs the expression through :mod:`core.logic.run_rule`; nothing here computes a
value.

**The branch is found by the logic corpus's own walker**
(:func:`core.logic.dispatch.scan`), so a branch that walker refuses -- one whose
key alone does not decide that it runs -- is refused here too.

**A branch that computes before it returns keeps what it computes.** The
Equinox bar sums fourteen save slots in a loop and returns a formula of the
sum; the loop is kept, as text, under ``statements``, so a patch that changes it
reaches the patch report, and the repository that runs the formula binds the
sum it names. A branch that returns nothing is refused.
"""

from __future__ import annotations

from collections.abc import Collection, Mapping, Sequence
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any

from tree_sitter import Node

from idleonwikibot.core.extract import rule_reads
from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import Block, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import Definition
from idleonwikibot.core.logic.dispatch import (
    Branch,
    returns_a_value,
    scan,
    whole_function,
)
from idleonwikibot.facts._core.rules import Rules

if TYPE_CHECKING:
    from idleonwikibot.repos._core.places import Place


def branch_rule(body: Node, source: bytes, key: str) -> dict[str, Any]:
    """``{"inputs", "statements", "expression"}`` for the branch ``key``.

    ``inputs`` are the function's parameters after the dispatch key, in order;
    ``statements`` what runs before the return, the minifier's folded prelude
    first.

    Raises:
        FactNotFound: If no branch has that key, or it ends in no ``return``.
    """
    return rule_of_branch(find_branch(body, source, key), source)


def rule_of_branch(branch: Branch, source: bytes) -> dict[str, Any]:
    """:func:`branch_rule` for a branch already found, so a reader taking every
    branch of a block scans it once rather than once per key.

    Raises:
        FactNotFound: If the branch ends in no ``return``.
    """
    key = branch.key
    statements = [text_of(one, source) for one in branch.prelude]
    node = branch.body
    if branch.returns_expression:
        return _rule(branch, statements, text_of(node, source))
    while node.type == "statement_block" and len(node.named_children) == 1:
        node = node.named_children[0]
    parts = node.named_children if node.type == "statement_block" else [node]
    last = parts[-1] if parts else None
    if last is None or last.type != "return_statement" or not last.named_children:
        raise FactNotFound(f"branch {key!r} does not end in a return of a value")
    statements.extend(text_of(one, source) for one in parts[:-1])
    return _rule(branch, statements, text_of(last.named_children[0], source))


def _rule(branch: Branch, statements: list[str], expression: str) -> dict[str, Any]:
    return {"inputs": list(branch.params), "statements": statements, "expression": expression}


def branch_node(body: Node, source: bytes, key: str) -> Node:
    """The code of the branch ``key``, for a reader that wants more than its return.

    Raises:
        FactNotFound: If no branch has that key.
    """
    return find_branch(body, source, key).body


def find_branch(body: Node, source: bytes, key: str, block: str = "") -> Branch:
    """The branch ``key`` of the dispatch function ``body`` belongs to; a function that is no dispatch is
    one branch, keyed by its ``block``.

    Raises:
        FactNotFound: If no branch has that key.
    """
    function = body.parent
    parameters = function.child_by_field_name("parameters") if function else None
    if parameters is None:
        raise FactNotFound("the block's body is not a function's")
    definition = Definition(
        name=block,
        owner="",
        body=body,
        parameters=tuple(text_of(one, source) for one in parameters.named_children),
        offset=body.start_byte,
    )
    taken = scan(definition, source).taken
    if not taken and block and returns_a_value(body):
        taken = [whole_function(definition)]
    for branch in taken:
        if branch.key == key:
            return branch
    raise FactNotFound(f"no branch {key!r}")


def rules_fact(
    name: str,
    block: str,
    keys: tuple[str, ...],
    about: str,
    page_inputs: dict[str, dict[str, str]] | None = None,
    *,
    place: Place | tuple[Place, ...],
) -> Fact[Rules]:
    """A fact holding the branches ``keys`` of ``_customBlock_<block>``.

    The record is ``{"block": block, "rules": {key: branch_rule}}``: each branch with what it reads
    by kind (:mod:`core.extract.rule_reads`). The branches the rules call are stored once per build
    (``facts/plumbing/rules/rule_calls.py``). A key that is missing refuses the whole fact: a table computed from
    half its rules would be published as whole.

    Args:
        page_inputs: Per key, the terms a page sets rather than the game, by the name the page
            calls them (``{"Cost_FountainUPG": {"L": "Holes[31][t][i]"}}``: the upgrade's level is
            the page's ``L``). A term may be one a branch of this fact the rule calls reads, in that
            branch's own names (``TomePTS`` reads ``DNSM.h.TomeQTY[t]`` through ``TomePCT``). A
            declared term no branch reaching it reads refuses the fact.
        place: The system whose code the branches are (:attr:`Fact.place`).
    """

    declared = tuple(
        (key, input_name, term)
        for key, inputs in sorted((page_inputs or {}).items())
        for input_name, term in sorted(inputs.items())
    )
    return Fact(name=name, about=about, at=Block(block), read=RulesRead(block, keys, declared), gives=Rules, place=place)


@dataclass(frozen=True, slots=True)
class RulesRead:
    """A rules fact's reader: the branches ``keys`` of ``_customBlock_<block>``,
    each as :func:`branch_rule` reads it, with what it reads and what it calls."""

    block: str
    keys: tuple[str, ...]
    #: ``(key, page input, term)`` for each term a page sets.
    page_inputs: tuple[tuple[str, str, str], ...] = ()

    def __call__(self, body: Node, source: bytes) -> Record:
        rules: dict[str, Json] = {}
        branches = self.branches(body, source)
        reads: dict[str, rule_reads.Reads] = {}
        for branch in branches:
            reads[branch.key] = rule_reads.branch_reads(branch)
        for branch in branches:
            rule: dict[str, Json] = {**rule_of_branch(branch, source), "reads": reads[branch.key].record()}
            self._check_inputs(branch.key, self._reached(branch.key, reads), rule, frozenset(branch.params))
            rules[branch.key] = rule
        return {"block": self.block, "rules": rules}

    def _reached(self, key: str, reads: Mapping[str, rule_reads.Reads]) -> set[str]:
        """The terms the branch ``key`` reads, with those of the fact's own branches it calls, and theirs."""
        terms: set[str] = set()
        todo: list[str] = [key]
        seen: set[str] = set()
        while todo:
            one = todo.pop()
            if one in seen or one not in reads:
                continue
            seen.add(one)
            terms |= reads[one].terms
            todo.extend(call.removeprefix(f"{self.block}.") for call in reads[one].calls)
        return terms

    def set_by_page(self, key: str) -> set[str]:
        """The terms a page sets for the branch ``key``."""
        return {term for at, _name, term in self.page_inputs if at == key}

    def _check_inputs(self, key: str, terms: set[str], rule: dict[str, Json], params: frozenset[str]) -> None:
        """Store the page inputs declared for ``key``, refusing one neither it nor a branch of this fact it calls reads.

        A declared term is matched to the one the branch reads in this build's names for its inputs
        (:func:`as_read`): the minifier names a function's parameters afresh in each build.
        """
        inputs = {name: as_read(term, terms, params) for at, name, term in self.page_inputs if at == key}
        unread = sorted(term for term in inputs.values() if term not in terms)
        if unread:
            raise FactNotFound(f"branch {key!r} no longer reads its page input {', '.join(unread)}")
        if inputs:
            stored: dict[str, Json] = {**inputs}
            rule["page_inputs"] = stored

    def branches(self, body: Node, source: bytes) -> list[Branch]:
        """Each branch the fact captures, in the order of ``keys``.

        Raises:
            FactNotFound: If a key has no branch.
        """
        return [find_branch(body, source, key, self.block) for key in self.keys]


def checked_inputs(
    key: str, declared: tuple[tuple[str, str, str], ...], found: rule_reads.Reads, rule: dict[str, Json]
) -> None:
    """Store in ``rule`` the page inputs ``declared`` for ``key``, refusing one the rule does not read.

    Raises:
        FactNotFound: If a declared term is not one the rule reads.
    """
    inputs = {name: term for at, name, term in declared if at == key}
    unread = sorted(term for term in inputs.values() if term not in found.terms)
    if unread:
        raise FactNotFound(f"rule {key!r} no longer reads its page input {', '.join(unread)}")
    if inputs:
        stored: dict[str, Json] = {**inputs}
        rule["page_inputs"] = stored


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


def set_by_page(declared: tuple[tuple[str, str, str], ...], key: str) -> set[str]:
    """The terms a page sets for the rule ``key``, of the ``(key, page input, term)`` ``declared``."""
    return {term for at, _name, term in declared if at == key}


def function_body(statements: Sequence[str], expression: str | None) -> str:
    """A rule's statements and expression joined as the bundle runs them, as one function's source."""
    returned = [] if expression is None else [f"return {expression}"]
    return "function _(){" + ";".join([*statements, *returned]) + "}"
