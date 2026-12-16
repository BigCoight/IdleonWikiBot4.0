"""Rules the game writes inline, at a site in a screen's or an event's code, stored to be run.

A rule the game computes where it uses it (a monument chest's level, rolled where a wave's rewards
are drawn) is no branch of a dispatch function. Its site is found as :class:`SiteRule` finds it,
the one match of a pattern in an anchor's scopes climbed out to its expression, and it is stored as
a rules fact stores a branch: the expression, what it reads by kind (:mod:`core.extract.rule_reads`)
and the terms a page sets. The branches it calls are stored with every rules fact's
(``facts/plumbing/rules/rule_calls.py``).
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from typing import TYPE_CHECKING

from tree_sitter import Node

from idleonwikibot.core.extract import rule_reads
from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.rule_expressions import checked_inputs
from idleonwikibot.facts._core.rules import Rules
from idleonwikibot.facts.shapes.rules import SiteRule

if TYPE_CHECKING:
    from idleonwikibot.facts.shapes.anchors import Anchor
    from idleonwikibot.repos._core.places import Place


def site_rules_fact(
    name: str,
    sites: Mapping[str, tuple[Anchor, str] | SiteRule],
    about: str,
    page_inputs: dict[str, dict[str, str]] | None = None,
    *,
    place: Place | tuple[Place, ...],
) -> Fact[Rules]:
    """A fact holding the rules written at ``sites``: per key, an anchor and the pattern of the
    rule's site, or the :class:`SiteRule` itself where it takes more. A site that matches no code,
    or more than one, refuses the fact.

    Args:
        page_inputs: Per key, the terms a page sets rather than the game, by the page's name for
            each, as :func:`~core.extract.rule_expressions.rules_fact` declares them.
        place: The system whose code the sites are (:attr:`Fact.place`).
    """
    declared = tuple(
        (key, input_name, term)
        for key, inputs in sorted((page_inputs or {}).items())
        for input_name, term in sorted(inputs.items())
    )
    read = SiteRulesRead(tuple((key, site if isinstance(site, SiteRule) else SiteRule(*site)) for key, site in sites.items()), declared)
    return Fact(name=name, about=about, at=WHOLE_FILE, read=read, gives=Rules, place=place)


@dataclass(frozen=True, slots=True)
class SiteRulesRead:
    """A site rules fact's reader: ``{"block": "", "rules": {key: rule}}``, each rule with what it
    reads and the page inputs declared for it."""

    sites: tuple[tuple[str, SiteRule], ...]
    #: ``(key, page input, term)`` for each term a page sets.
    page_inputs: tuple[tuple[str, str, str], ...] = ()

    def __call__(self, root: Node, source: bytes) -> Record:
        rules: dict[str, Json] = {}
        for key, node in self.nodes(root, source):
            found = rule_reads.rule_reads(node, ())
            rule: dict[str, Json] = {"inputs": [], "statements": [], "expression": text_of(node, source).strip(),
                                     "reads": found.record()}
            checked_inputs(key, as_written(self.page_inputs, found), found, rule)
            rules[key] = rule
        return {"block": "", "rules": rules}

    def nodes(self, root: Node, source: bytes) -> list[tuple[str, Node]]:
        """Each rule's expression in the tree, by key.

        Raises:
            FactNotFound: If a site matches no code, or more than one.
        """
        return [(key, site.node(root, source)) for key, site in self.sites]


def as_written(declared: tuple[tuple[str, str, str], ...], found: rule_reads.Reads) -> tuple[tuple[str, str, str], ...]:
    """``declared`` with each term on a local of the site's scope written as this build writes it.

    A site reads the locals of the code around it, which the minifier names afresh in each build
    (``l[1]`` in one, ``d[1]`` in the next). A declared term the site does not read is matched to the
    one term it reads on a local (:attr:`~core.extract.rule_reads.Reads.unknown`) that differs only
    in that local's name; with none or several, it stays as declared, and the check refuses it.
    """
    return tuple((key, name, _on_local(term, found)) for key, name, term in declared)


def _on_local(term: str, found: rule_reads.Reads) -> str:
    if term in found.terms:
        return term
    rest = term[len(_head(term)):]
    alike = [one for one in found.terms if _head(one) in found.unknown and one[len(_head(one)):] == rest]
    return alike[0] if len(alike) == 1 else term


def _head(term: str) -> str:
    """The name a term starts with: ``l`` of ``l[1]``."""
    end = next((at for at, one in enumerate(term) if not (one.isalnum() or one in "_$")), len(term))
    return term[:end]
