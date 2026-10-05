"""Every stat the game computes, and the game rows its formula reads."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from idleonwikibot.core.bonuses.resolve import Resolver, Row, Rows, bonus_terms
from idleonwikibot.core.bonuses.terms import Formulas, Term
from idleonwikibot.models.misc.stat_bonus import StatBonus, StatBonusGrant, StatBonusTerm
from idleonwikibot.repos.base import Loader, Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.overrides import load
from idleonwikibot.repos.registry import all_repositories

#: A rule is a stat when this many of its own terms read game rows: the place
#: where bonuses meet. One such term is a lookup of one row, not a total.
LEAST_SOURCES = 2


def stat_names() -> dict[str, str]:
    """``rule -> what a player calls it``, from ``overrides/names/stat_names.toml``.

    Raises:
        ValueError: If two rules share a name. A list called by name must find
            one stat.
    """
    names: dict[str, str] = {}
    seen: dict[str, str] = {}
    for entry in load("stat_names").get("stat", []):
        rule, name = str(entry["rule"]), str(entry["name"])
        if name in seen:
            raise ValueError(f"stat_names: {name!r} names both {seen[name]} and {rule}")
        seen[name] = rule
        names[rule] = name
    return names


class StatBonusRepo(Repository[StatBonus]):
    """Each stat's formula, followed to the rows that feed it.

    The formulas are the game's code, stored by the ``stat_formulas`` fact;
    :mod:`core.bonuses.terms` reads their terms and :mod:`core.bonuses.resolve`
    finds the rows each term's key reads, by ``overrides/names/bonus_terms.toml``.
    **Nothing is matched by the words of a description.**

    **This declares no repository dependencies and sweeps the loader for the
    ones ``bonus_terms.toml`` names.** A build from before a system existed has
    no section for it; a declared dependency would raise on it, and the sweep
    asks ``sections_present`` and skips, so that system's terms report ``no row``.

    A term that reaches no row is kept on its stat under ``unresolved`` with
    the reason, never dropped: an empty list reads as "nothing feeds this".
    """

    sections = (FACTS,)
    category = "Misc"

    def build(self) -> None:
        record = code_fact(self, "stat_formulas")
        if record is None:
            return
        formulas = Formulas.from_record(record)
        sources, working = bonus_terms()
        resolver = Resolver(self._repositories({one.repository for one in sources}
                                               | {one.via_repository for one in sources}),
                            sources, working)
        for rule, reason in sorted(formulas.refused.items()):
            self.version.problem(f"stat_formulas: {rule} was not read: {reason}")
        names = stat_names()
        for rule in formulas.rules:
            stat = self._stat(rule, formulas, resolver, names.get(rule))
            if stat is not None:
                self.add(rule, stat)
        unnamed = sorted(set(names) - set(self.by_key))
        if unnamed:
            self.version.problem(
                f"stat_names.toml names {len(unnamed)} rule(s) that are not stats: "
                + ", ".join(unnamed)
            )

    def _stat(
        self, rule: str, formulas: Formulas, resolver: Resolver, name: str | None
    ) -> StatBonus | None:
        grants: list[StatBonusGrant] = []
        includes: list[str] = []
        unresolved: list[StatBonusTerm] = []
        percent = formulas.percent(rule)
        for term in formulas.terms(rule):
            source = resolver.source_of(term)
            target = formulas.reference(term)
            if source is None and target is not None:
                if target != rule and target not in includes:
                    includes.append(target)
                continue
            if term.kind == "save" or resolver.is_working(term):
                continue
            found, rows = resolver.rows(term)
            if found is None:
                unresolved.append(StatBonusTerm(term=str(term), reason="no source"))
            elif not rows:
                reason = "computed key" if found.key_of(term) is None else "no row"
                unresolved.append(StatBonusTerm(term=str(term), reason=reason))
            else:
                grants.extend(self._grant(term, row, resolver, term in percent) for row in rows)
        if len({one.term for one in grants}) < LEAST_SOURCES:
            return None
        return StatBonus(id=rule, name=name, grants=grants, includes=includes,
                         unresolved=unresolved)

    @staticmethod
    def _grant(term: Term, row: Row, resolver: Resolver, percent: bool) -> StatBonusGrant:
        held = resolver.repositories[row.repository][row.key]
        shown = held.get("displayName") or held.get("name") or row.key
        return StatBonusGrant(repository=row.repository, key=row.key, name=str(shown),
                              slot=row.slot, term=str(term), text=row.text, percent=percent)

    def _repositories(self, names: set[str]) -> dict[str, Rows]:
        """The rows of each named repository this build can build, as exported."""
        loader = Loader.for_version(self.version)
        found: dict[str, Rows] = {}
        for repo_cls in all_repositories():
            name = repo_cls.__name__
            if name not in names or not repo_cls(self.version).sections_present():
                continue
            repo: Repository[Any] = loader.get(repo_cls)
            rows: dict[str, Mapping[str, Any]] = {
                key: row.model_dump(by_alias=True, mode="json") for key, row in repo.items()
            }
            found[name] = rows
        missing = sorted(names - set(found) - {""})
        if missing:
            self.version.problem(
                "StatBonusRepo: bonus_terms.toml names repositories this build "
                "cannot build, whose terms resolve to no row: " + ", ".join(missing)
            )
        return found
