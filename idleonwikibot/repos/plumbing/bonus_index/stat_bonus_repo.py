"""Every stat the game computes, and the game rows its formula reads."""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass
from typing import Any

from idleonwikibot.core.bonuses.places import (
    RulePlaces,
    cavern_names,
    rule_places,
)
from idleonwikibot.core.bonuses.resolve import (
    POSITION,
    Resolver,
    Row,
    Rows,
    Total,
    bonus_terms,
    equipment_totals,
)
from idleonwikibot.core.bonuses.stacking import Stacking, field_stacking, term_stacking
from idleonwikibot.core.bonuses.terms import Formulas, Term, rule_code
from idleonwikibot.core.bonuses.vocabulary import GUARD_CALLS
from idleonwikibot.facts.misc.screen_formulas import SCREEN_FORMULAS
from idleonwikibot.facts.misc.stat_formulas import STAT_FORMULAS
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import (
    StatBonus,
    StatBonusGrant,
    StatBonusPlace,
    StatBonusTarget,
    StatBonusTerm,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.overrides import load
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.registry import all_repositories
from idleonwikibot.repos.general.maps.map_name_repo import MapNameRepo

#: A rule is a stat when this many of its own terms read game rows. One is
#: enough: Gaming's evolution chance reads one row (a crop scientist bonus)
#: besides the save's upgrade levels, and is still a stat a player looks up.
LEAST_SOURCES = 1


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


@dataclass(frozen=True, slots=True)
class StatView:
    """A list of one stat's grants that count against some monsters only:
    "Boss Damage" is the damage code's terms read for a hit on a boss."""

    rule: str
    target: str
    name: str


def stat_views() -> list[StatView]:
    """The ``[[view]]`` entries of ``overrides/names/stat_names.toml``.

    Raises:
        ValueError: If an entry has no evidence or its name is a stat's.
    """
    names = set(stat_names().values())
    views: list[StatView] = []
    for entry in load("stat_names").get("view", []):
        if not entry.get("evidence"):
            raise ValueError(f"stat_names view {entry}: needs evidence")
        if entry["name"] in names:
            raise ValueError(f"stat_names view {entry['name']!r} is also a stat's name")
        views.append(StatView(str(entry["rule"]), str(entry["target"]), str(entry["name"])))
    return views


@dataclass(frozen=True, slots=True)
class StatStore:
    """A list of what a rule stores rather than returns: Talent Points also writes
    each talent's max level, and the terms that raise it are a stat of their own."""

    rule: str
    #: The game attribute the rule writes (``SkillLevelsMAX``).
    into: str
    name: str
    #: The repository whose keys the written entries are indexed by (a talent's
    #: id), so a row can say what it raises; "" for none.
    labels: str

    @property
    def id(self) -> str:
        return f"{self.rule}#{self.into}"


def stat_stores() -> list[StatStore]:
    """The ``[[store]]`` entries of ``overrides/names/stat_names.toml``.

    Raises:
        ValueError: If an entry has no evidence or its name is a stat's.
    """
    names = set(stat_names().values())
    stores: list[StatStore] = []
    for entry in load("stat_names").get("store", []):
        if not entry.get("evidence"):
            raise ValueError(f"stat_names store {entry}: needs evidence")
        if entry["name"] in names:
            raise ValueError(f"stat_names store {entry['name']!r} is also a stat's name")
        stores.append(StatStore(str(entry["rule"]), str(entry["into"]), str(entry["name"]),
                                str(entry.get("labels", ""))))
    return stores


@dataclass(frozen=True, slots=True)
class _Direct:
    """What one rule's own formula reads, before other rules are followed."""

    grants: list[StatBonusGrant]
    #: The rules it reads, each with whether it reads it inside a percentage,
    #: the place it reads it in ("" wherever the stat counts), and the monsters
    #: it counts against ("" any), and the argument it is read with (``via_argument``).
    includes: list[tuple[str, bool, str, str, str]]
    unresolved: list[StatBonusTerm]
    places: RulePlaces
    #: The grants whose value the rule only stores, each with where.
    stored: list[StatBonusGrant]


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
    A term the rule only stores where it never reads it back (``stored``) is
    not the stat's and is left out: Talent Points also writes each talent's
    max level, and those bonuses add no points.
    """
    place = Place("Bonus Index")
    #: It reaches other repositories through the loader.
    source = "derived"

    def build(self) -> None:
        record = self.fact(STAT_FORMULAS)
        if record is None:
            return
        # The stats a screen or an event computes inline are read like the stat blocks' own.
        merged = record.model_dump()
        screens = self.fact(SCREEN_FORMULAS)
        if screens is not None:
            merged["blocks"].update(screens.model_dump()["blocks"])
            merged["refused"].update(screens.refused)
        formulas = Formulas.from_record(merged)
        sources, working = bonus_terms()
        totals = equipment_totals()
        resolver = Resolver(self._repositories({one.repository for one in sources}
                                               | {one.via_repository for one in sources}
                                               | {one.repository for one in totals}),
                            sources, working)
        for rule, reason in sorted(formulas.refused.items()):
            self.version.problem(f"stat_formulas: {rule} was not read: {reason}")
        names = stat_names()
        direct: dict[str, _Direct] = {}

        def own(rule: str) -> _Direct:
            if rule not in direct:
                direct[rule] = self._direct(rule, formulas, resolver, totals)
            return direct[rule]

        place_names = self._place_names()
        for rule in formulas.rules:
            mine = own(rule)
            # A named rule is a stat whatever it reads of its own: a total made of other rules (the
            # anvil's speed is a bonus rule times Town Skill Production) has no game row of its own.
            if len({one.term for one in mine.grants}) < LEAST_SOURCES and rule not in names:
                continue
            grants, includes, unresolved, held, aimed = self._expanded(rule, own, names)
            targets = sorted({one.target for one in grants if one.target} | set(aimed))
            self.add(rule, StatBonus(id=rule, name=names.get(rule), grants=grants,
                                     includes=includes, unresolved=unresolved,
                                     places=self._places(mine.places, grants, held, place_names),
                                     targets=[StatBonusTarget(id=one, includes=aimed.get(one, []))
                                              for one in targets]))
        for store in stat_stores():
            if store.rule not in formulas.rules:
                self.version.problem(f"stat_names.toml: store rule {store.rule} is not read")
                continue
            self._add_store(store, own(store.rule).stored, self._store_labels(store))
        unnamed = sorted(set(names) - set(self.by_key))
        if unnamed:
            self.version.problem(
                f"stat_names.toml names {len(unnamed)} rule(s) that are not stats: "
                + ", ".join(unnamed)
            )

    def _store_labels(self, store: StatStore) -> dict[str, str]:
        """The game's name for each entry the store writes, by the entry's index."""
        if not store.labels:
            return {}
        by_name = {cls.__name__: cls for cls in all_repositories()}
        repo_cls = by_name.get(store.labels)
        if repo_cls is None or not repo_cls(self.version).sections_present():
            self.version.problem(f"stat_names.toml: store labels {store.labels} cannot be built")
            return {}
        loaded = Loader.for_version(self.version).get(repo_cls)
        return {key: str(row.model_dump(by_alias=True).get("name", key)) for key, row in loaded.items()}

    def _add_store(self, store: StatStore, stored: list[StatBonusGrant], labels: Mapping[str, str]) -> None:
        """The stat that lists what ``store.rule`` writes into ``store.into``."""
        prefix = f"{store.into}["
        grants: list[StatBonusGrant] = []
        for one in stored:
            if not one.into.startswith(prefix):
                continue
            index = one.into[len(prefix):].rstrip("]")
            grants.append(one.model_copy(update={"into_name": labels.get(index, "")}))
        if grants:
            self.add(store.id, StatBonus(id=store.id, name=store.name, grants=grants, includes=[],
                                         unresolved=[], places=[], targets=[]))

    @staticmethod
    def _expanded(
        rule: str, own: Callable[[str], _Direct], names: Mapping[str, str]
    ) -> tuple[list[StatBonusGrant], list[str], list[StatBonusTerm], dict[str, list[str]],
               dict[str, list[str]]]:
        """The stat's grants with those of every unnamed rule it reads.

        A rule with a name is a stat of its own (LUK in Drop Rate) and stays an
        include. A rule without one is a piece of this stat's formula (Drop
        Rate's Glunko multiplier) and its rows are this stat's, each saying the
        rule it came through. A row read inside a percentage factor of this
        formula is a percentage here, whatever it is inside its own rule; a row
        of a piece read in a place counts in that place.

        Returns:
            The grants, the named stats read wherever the stat counts, the
            unresolved terms, the named stats read in each place, and those
            read only against some monsters.
        """
        mine = own(rule)
        grants = list(mine.grants)
        unresolved = list(mine.unresolved)
        includes: list[str] = []
        held: dict[str, list[str]] = {}
        aimed: dict[str, list[str]] = {}
        seen = {(rule, "", "", "")}
        queue = list(mine.includes)
        while queue:
            target, inside, where, against, argument = queue.pop(0)
            if (target, where, against, argument) in seen:
                continue
            seen.add((target, where, against, argument))
            if target in names:
                if against:
                    kept = aimed.setdefault(against, [])
                elif where:
                    kept = held.setdefault(where, [])
                else:
                    kept = includes
                if target not in kept:
                    kept.append(target)
                continue
            theirs = own(target)
            grants.extend(one.model_copy(update={"via": target, "via_argument": argument,
                                                 "percent": one.percent or inside,
                                                 "where": where or one.where,
                                                 "target": against or one.target})
                          for one in theirs.grants)
            unresolved.extend(theirs.unresolved)
            queue.extend((deeper, inside or deeper_inside, where or deeper_where, against or deeper_against,
                          deeper_argument)
                         for deeper, deeper_inside, deeper_where, deeper_against, deeper_argument in theirs.includes)
        return grants, includes, unresolved, held, aimed

    @staticmethod
    def _places(
        found: RulePlaces,
        grants: list[StatBonusGrant],
        held: Mapping[str, list[str]],
        place_names: Mapping[tuple[str, int], str],
    ) -> list[StatBonusPlace]:
        """The places the stat's own formula names where something is said
        there: a grant or a named stat counts there, or the place replaces the
        stat."""
        used = {one.where for one in grants} | set(held)
        out: list[StatBonusPlace] = []
        for place in sorted(found.replaces, key=lambda one: (one.kind, one.start or 0, one.end or 0)):
            replaces = found.replaces[place]
            if str(place) not in used and not replaces:
                continue
            name = place_names.get((place.kind, place.start), "") if place.start is not None else ""
            out.append(StatBonusPlace(
                id=str(place), kind=place.kind, start=place.start, end=place.end, name=name,
                replaces=replaces, fixed=found.fixed.get(place),
                includes=list(held.get(str(place), []))))
        return out

    def _place_names(self) -> dict[tuple[str, int], str]:
        """The game's names for maps by number, and for caverns by index."""
        names: dict[tuple[str, int], str] = {
            ("cavern", index): name for index, name in cavern_names().items()}
        if MapNameRepo(self.version).sections_present():
            for one in Loader.for_version(self.version).get(MapNameRepo).as_list:
                names[("map", one.id)] = one.name
        return names

    def _direct(self, rule: str, formulas: Formulas, resolver: Resolver,
                totals: tuple[Total, ...] = ()) -> _Direct:
        """The rule's own grants, the rules it reads, and its unresolved terms.

        A term read in two places is a grant in each (:mod:`core.bonuses.places`).
        """
        grants: list[StatBonusGrant] = []
        includes: list[tuple[str, bool, str, str, str]] = []
        unresolved: list[StatBonusTerm] = []
        stored: list[StatBonusGrant] = []
        percent = formulas.percent(rule)
        found = rule_places(rule_code(formulas.rules[rule]))
        stacking = {str(term): ways for term, ways in term_stacking(rule_code(formulas.rules[rule])).items()}

        def stacking_of(term: str) -> set[Stacking]:
            return stacking.get(term, set())

        def wheres(term: Term) -> list[str]:
            return [str(one) if one is not None else "" for one in found.terms.get(term) or [None]]

        for term in formulas.terms(rule):
            source = resolver.source_of(term, rule)
            target = formulas.reference(term)
            if target is not None and (source is None or source.descends):
                if target != rule:
                    against = found.targets.get(term, "")
                    argument = _block_argument(term, target)
                    for where in wheres(term):
                        if (target, where, against, argument) not in {
                                (one, at, on, said) for one, _, at, on, said in includes}:
                            includes.append((target, term in percent, where, against, argument))
                if source is None:
                    continue
            if (term.kind == "save" and resolver.source_of(term, rule) is None)                     or term.name in GUARD_CALLS or resolver.is_working(term):
                continue
            if _stacks(stacking.get(str(term), set()), rule)["stacks"] == ["stored"]:
                for into in sorted({one.into for one in stacking_of(str(term)) if one.kind == "stored"}):
                    stored.extend(self._grant(term, row, resolver, False)
                                  .model_copy(update={"into": into, "stacks": ["stored"]})
                                  for row in resolver.rows(term, rule)[1])
                continue
            found_source, rows = resolver.rows(term, rule)
            ways = _stacks(stacking.get(str(term), set()), rule)["stacks"]
            if found_source is None:
                unresolved.append(StatBonusTerm(term=str(term), reason="no source", stacks=ways))
            elif not rows:
                reason = "computed key" if found_source.key_of(term) is None else "no row"
                unresolved.append(StatBonusTerm(term=str(term), reason=reason, stacks=ways))
            else:
                aimed = found.targets.get(term, "")
                stacks = _stacks(stacking.get(str(term), set()), rule)
                for where in wheres(term):
                    grants.extend(self._grant(term, row, resolver, term in percent)
                                  .model_copy(update={"where": where, "target": aimed, **stacks})
                                  for row in rows)
        for total in totals:
            if total.rule == rule:
                grants.extend(self._carriers(total, resolver, formulas, rule))
        return _Direct(grants, includes, unresolved, found, stored)

    @staticmethod
    def _carriers(total: Total, resolver: Resolver, formulas: Formulas, rule: str) -> list[StatBonusGrant]:
        """One grant per row carrying the field the game sums into the stat's total,
        stacking as the rule reads the total."""
        ways = field_stacking(rule_code(formulas.rules[rule]), total.total)
        stacks = _stacks(ways, rule)
        held = resolver.repositories.get(total.repository, {})
        out: list[StatBonusGrant] = []
        for key, _ in resolver.carriers(total):
            row = held[key]
            shown = row.get("displayName") or row.get("name") or key
            out.append(StatBonusGrant(
                repository=total.repository, key=key, name=str(shown), term=f"{total.total}[{total.field}]",
                text="", equipment=total.label, **stacks))
        return out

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
            # A row's place is its index in the ordered view, placeholders counted,
            # as the game indexes the table.
            places = {id(row): at for at, row in enumerate(repo.as_list)}
            rows: dict[str, Mapping[str, Any]] = {
                key: {**row.model_dump(by_alias=True, mode="json"), POSITION: places[id(row)]}
                for key, row in repo.items()
            }
            found[name] = rows
        missing = sorted(names - set(found) - {""})
        if missing:
            self.version.problem(
                "StatBonusRepo: bonus_terms.toml names repositories this build "
                "cannot build, whose terms resolve to no row: " + ", ".join(missing)
            )
        return found


def _block_argument(term: Term, target: str) -> str:
    """The arguments a whole-block rule is read with (``TalentEnh(79)`` gives ``79``), "" for a keyed rule.

    A keyed rule's argument is its name (``SkillStats.AllSkillxpz``); a block with no
    dispatch (``TalentEnh.TalentEnh``) branches on its argument inside, and the
    argument is otherwise lost.
    """
    if target != f"{term.name}.{term.name}" or not term.args:
        return ""
    return ", ".join("" if one is None else f"{one:g}" if isinstance(one, int | float) else str(one)
                     for one in term.args)


def _stacks(ways: set[Stacking], rule: str) -> dict[str, Any]:
    """A grant's stacking fields from the places its term is read in ``rule``."""
    kinds = sorted({one.kind for one in ways}) or ["unclassified"]
    groups = sorted({one.group for one in ways if one.group})
    return {"stacks": kinds, "group": f"{rule}@{groups[0]}" if groups else "",
            "divides": any(one.divides for one in ways)}
