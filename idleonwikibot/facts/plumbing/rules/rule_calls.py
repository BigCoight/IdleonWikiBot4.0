"""Every branch a rules fact calls, stored once per build.

A rule reads other rules: ``Cglunko_upgCost`` calls ``Holes2("Cglunko_upgBon",7,0)``, ``GambitBonuses``
calls ``Log2``. Each such branch is stored here once, with what it reads, keyed by how the call names
it, and so are those it calls in turn; the runner runs a call from here
(:mod:`core.logic.rule_environment`). A rules fact keeps only its own branches, so a change to a
branch many rules reach shows once.

A call a page sets (a declared page input, ``Holes("GambitPts",777,0)``) is not followed. A call no
branch answers (a key worked out at run time, a function that returns nothing) is listed, and refused
where a run reaches it.
"""

from __future__ import annotations

from collections.abc import Callable, Iterable
from dataclasses import dataclass
from typing import TypeGuard

from pydantic import BaseModel
from tree_sitter import Node

from idleonwikibot.core.extract import rule_reads
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.rule_expressions import (
    RulesRead,
    rule_of_branch,
    set_by_page,
)
from idleonwikibot.facts._core.rules import RuleCalls, Rules
from idleonwikibot.facts.shapes.site_rules import SiteRulesRead
from idleonwikibot.repos._core.places import Place


def _is_rules(fact: Fact[BaseModel]) -> TypeGuard[Fact[Rules]]:
    """Whether ``fact`` reads rules and gives them as :class:`Rules`."""
    return isinstance(fact.read, RulesRead | SiteRulesRead) and issubclass(fact.gives, Rules)


def every_rules_fact() -> list[Fact[Rules]]:
    """The rules facts the package declares (:mod:`facts._core.registry`)."""
    # Imported here: the registry imports this module.
    from idleonwikibot.facts._core.registry import all_facts

    return [fact for fact in all_facts() if _is_rules(fact)]


@dataclass(frozen=True, slots=True)
class CalledRules:
    """The reader: every branch the rules facts ``facts()`` lists call, and those those call."""

    facts: Callable[[], Iterable[Fact[Rules]]] = every_rules_fact

    def __call__(self, root: Node, source: bytes) -> Record:
        bundle = rule_reads.bundle_of(root, source)
        roots: set[str] = set()
        for fact in self.facts():
            read = fact.read
            if isinstance(read, SiteRulesRead):
                roots |= _site_calls(read, root, source)
            if not isinstance(read, RulesRead):
                continue
            for key in read.keys:
                branch = bundle.find(f"{read.block}.{key}")
                if branch is not None:
                    roots |= rule_reads.branch_reads(branch).followed(read.set_by_page(key))
        calls, unanswered = rule_reads.called_branches(roots, bundle, lambda one: rule_of_branch(one, source))
        return {"calls": calls, "unanswered": [*unanswered]}


def _site_calls(read: SiteRulesRead, root: Node, source: bytes) -> set[str]:
    """The calls the site rules make; none of a site this build no longer holds (its fact refuses)."""
    try:
        return {call for key, node in read.nodes(root, source)
                for call in rule_reads.rule_reads(node, ()).followed(set_by_page(read.page_inputs, key))}
    except FactNotFound:
        return set()


RULE_CALLS = Fact(
    name="rule_calls",
    at=WHOLE_FILE,
    about="every branch a rules fact calls, once, with what it reads",
    read=CalledRules(),
    gives=RuleCalls,
    place=Place("Rules"),
)
