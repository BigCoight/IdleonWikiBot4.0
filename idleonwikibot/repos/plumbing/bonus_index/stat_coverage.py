"""Every factor of every stat, and of the functions that consume a named stat, sorted.

A stat's list shows the rows its own formula reads and those of the unnamed rules it
reads (its pieces). The game can multiply a stat's result by more in the function
that consumes it: a sprout's Bits are ``SproutValueNonPlantMulti`` times the base, the
sprout's roll and evolution and a superbit, all in ``SproutValueTOTAL``. A factor read
there reaches no list unless that function is the named stat or a piece of one.

Each factor is one of three:

``source``       a term that reads a bonus row, in a stat or a piece of a named one;
``not a bonus``  a ``[[working]]`` term of ``overrides/names/bonus_terms.toml`` (arithmetic,
                 the player's state, a progress count) or a guard's place;
``unmapped``     a term that reaches no row, or a row read in a consumer of a named stat
                 that no named stat lists.

The consumers walked are the unnamed rules that read a named stat, and those that read
them, up to a named stat or a piece of one, whose own list is where its rows are.
"""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Mapping
from dataclasses import dataclass

from idleonwikibot.core.bonuses.resolve import bonus_terms
from idleonwikibot.core.bonuses.vocabulary import GUARD_CALLS
from idleonwikibot.core.bonuses.working import Working
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.plumbing.bonus_index.stat_lists import stat_names

SOURCE, NOT_A_BONUS, UNMAPPED = "source", "not a bonus", "unmapped"
#: Why a row read in a consumer is unmapped.
ON_NO_LIST = "a row read in a function that consumes the stat; no named stat lists it"


@dataclass(frozen=True, slots=True)
class Factor:
    """One term of one rule, sorted."""

    #: The rule the term is read in.
    rule: str
    term: str
    kind: str
    #: The row's name for a source, the reason otherwise.
    why: str
    #: The named stats the rule is a piece or a consumer of; the rule itself for a stat of its own.
    stats: tuple[str, ...]
    #: Whether the rule consumes the stat rather than being read by it.
    consumer: bool = False

    @property
    def key(self) -> str:
        """``<rule>: <term>``, as the exception list names an unmapped factor."""
        return f"{self.rule}: {self.term}"


def stat_coverage(repo: StatBonusRepo) -> list[Factor]:
    """Every factor of every stat the repository built, and of every consumer of a named stat."""
    names = {rule for rule in stat_names() if rule in repo.own_reads}
    reads = {rule: {one[0] for one in own.includes} - {rule} for rule, own in repo.own_reads.items()}
    pieces = {stat: _pieces(stat, reads, names) for stat in names}
    claimed: dict[str, set[str]] = defaultdict(set)
    for stat, held in pieces.items():
        for rule in held | {stat}:
            claimed[rule].add(stat)
    consumers = _consumers(names, reads, claimed)
    alone = {rule for rule in repo.by_key if rule in repo.own_reads} - set(claimed) - set(consumers)
    _, working = bonus_terms()
    out: list[Factor] = []
    for rule in sorted(set(claimed) | set(consumers) | alone):
        stats = tuple(sorted(claimed.get(rule) or consumers.get(rule) or {rule}))
        out.extend(_factors(repo, rule, stats, rule in consumers, working))
    return out


def _pieces(stat: str, reads: Mapping[str, set[str]], names: set[str]) -> set[str]:
    """The unnamed rules ``stat`` reads, and those they read, up to a named stat."""
    found: set[str] = set()
    queue = [stat]
    while queue:
        for one in reads.get(queue.pop(), set()):
            if one not in names and one not in found:
                found.add(one)
                queue.append(one)
    return found


def _consumers(names: set[str], reads: Mapping[str, set[str]],
               claimed: Mapping[str, set[str]]) -> dict[str, set[str]]:
    """Each unclaimed rule that reads a named stat, or such a rule, with the named stats beneath it."""
    readers: dict[str, set[str]] = defaultdict(set)
    for rule, held in reads.items():
        for one in held:
            readers[one].add(rule)
    found: dict[str, set[str]] = defaultdict(set)
    for stat in names:
        queue, seen = [stat], {stat}
        while queue:
            for up in readers.get(queue.pop(), set()):
                if up in seen or up in claimed:
                    continue
                seen.add(up)
                found[up].add(stat)
                queue.append(up)
    return found


def _factors(repo: StatBonusRepo, rule: str, stats: tuple[str, ...], consumer: bool,
             working: tuple[Working, ...]) -> list[Factor]:
    own = repo.own_reads[rule]
    out: dict[str, Factor] = {}
    for grant in own.grants:
        kind, why = (UNMAPPED, ON_NO_LIST) if consumer else (SOURCE, grant.name)
        out.setdefault(grant.term, Factor(rule, grant.term, kind, why, stats, consumer))
    for missing in own.unresolved:
        out.setdefault(missing.term, Factor(rule, missing.term, UNMAPPED, missing.reason, stats, consumer))
    for term in repo.formulas.terms(rule):
        reason = "a guard's place" if term.name in GUARD_CALLS else next(
            (one.reason for one in working if one.reads(term, rule)), None)
        if reason is not None:
            out.setdefault(str(term), Factor(rule, str(term), NOT_A_BONUS, reason, stats, consumer))
    return list(out.values())


def unmapped(factors: list[Factor]) -> dict[str, set[str]]:
    """Each rule's unmapped factors, by ``Factor.key``."""
    found: dict[str, set[str]] = defaultdict(set)
    for one in factors:
        if one.kind == UNMAPPED:
            found[one.rule].add(one.key)
    return dict(found)
