"""The bonuses the game scales by Divinity's God Rank."""

from __future__ import annotations

from idleonwikibot.facts.world_5.divinity.god_rank_terms import (
    GOD_RANK_TERMS,
    GodRankTerm,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


def flow_term(term: GodRankTerm) -> str:
    """``term``'s bonus as the bonus flow writes its grant terms: single quotes, and
    a power's base without the ``/ 100 + 1`` that turns its percent into a factor."""
    said = term.by.replace('"', "'")
    return said.removesuffix(" / 100 + 1") if term.form == "power" else said


def stat_of(term: GodRankTerm) -> str:
    """The bonus flow's stat id for ``term``'s rule: ``<block>.<key>``, the block twice where it has no key."""
    return f"{term.block}.{term.key or term.block}"


class GodRankTermRepo(Repository[GodRankTerm]):
    """One row per bonus a rule scales by God Rank (the ``god_rank_terms`` code
    fact), keyed by its order in the code."""

    place = Place("Divinity", plumbing=True)

    def build(self) -> None:
        fact = self.fact(GOD_RANK_TERMS)
        for at, term in enumerate(fact.terms if fact is not None else []):
            self.add(str(at), term)
