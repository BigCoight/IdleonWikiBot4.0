"""Every stat the game computes, and the game rows its formula reads."""

from __future__ import annotations

from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass
from typing import TypedDict

from idleonwikibot.core.bonuses.branches import Bound
from idleonwikibot.core.bonuses.code_keys import keyed_from_code
from idleonwikibot.core.bonuses.display_blocks import stat_refusals
from idleonwikibot.core.bonuses.formulas import Formulas
from idleonwikibot.core.bonuses.listed_places import listed_place, place_order
from idleonwikibot.core.bonuses.places import (
    RulePlaces,
    cavern_names,
)
from idleonwikibot.core.bonuses.resolve import (
    POSITION,
    Resolver,
    Source,
    bonus_terms,
)
from idleonwikibot.core.bonuses.rule_readings import RuleReading, rule_readings
from idleonwikibot.core.bonuses.stacking import Stacking, field_stacking
from idleonwikibot.core.bonuses.terms import Term
from idleonwikibot.core.bonuses.vocabulary import GUARD_CALLS, Working
from idleonwikibot.facts.plumbing.bonus_index.screen_formulas import SCREEN_FORMULAS
from idleonwikibot.facts.plumbing.bonus_index.stat_formulas import (
    STAT_FORMULAS,
    StatFormulasRecord,
)
from idleonwikibot.facts.talents.talent_computed_lists import TALENT_COMPUTED_LISTS
from idleonwikibot.models._core.exported_data import exported_dump
from idleonwikibot.models.items.worn_stat import WORN_TOTAL, WornStat, WornTotal
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import (
    BonusKey,
    StatBonus,
    StatBonusGrant,
    StatBonusPlace,
    StatBonusTarget,
    StatBonusTerm,
)
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.registry import all_repositories
from idleonwikibot.repos.general.maps.map_name_repo import MapNameRepo
from idleonwikibot.repos.items.item_repo import ItemRepo
from idleonwikibot.repos.items.worn_item_repo import WornItemRepo
from idleonwikibot.repos.plumbing.bonus_index.bonus_term_repo import list_readers
from idleonwikibot.repos.plumbing.bonus_index.exported_rows import exported_rows
from idleonwikibot.repos.plumbing.bonus_index.stat_lists import (
    StatStore,
    stat_names,
    stat_stores,
)

#: A rule is a stat when this many of its own terms read game rows. One is
#: enough: Gaming's evolution chance reads one row (a crop scientist bonus)
#: besides the save's upgrade levels, and is still a stat a player looks up.
LEAST_SOURCES = bot_parameter(1, why="a bound, step or probe of the bot's own search, not a value of the game")


def worn_mismatch(record: StatFormulasRecord) -> list[str]:
    """The ``TotalStats`` rules of the stat formulas' ``record`` that read `WORN_TOTAL` and are no `WornStat`'s,
    the `WornStat` rules that are no such rule, and each `WornTotal` a `WornStat` rule does not read."""
    formulas = Formulas.read(record)
    reads = {rule for rule in formulas.block("TotalStats") if field_stacking(formulas.code(rule), WORN_TOTAL)}
    unread = [f"{stat.rule} reads no {total}" for stat in WornStat if stat.rule in reads for total in WornTotal
              if not field_stacking(formulas.code(stat.rule), total)]
    return sorted(reads ^ {stat.rule for stat in WornStat}) + unread


#: The tables whose rows hold computed lists, each with the fact that reads every list's length:
#: a read past a list's end reads a slot the code never fills, and is no source.
COMPUTED_LISTS = {"CalcTalentMAP": TALENT_COMPUTED_LISTS}


@dataclass(frozen=True, slots=True)
class OwnReads:
    """What one rule's own formula reads, before other rules are followed."""

    grants: list[StatBonusGrant]
    #: The rules it reads, each with whether it reads it inside a percentage, the place it reads it in
    #: ("" wherever the stat counts), the monsters it counts against ("" any), the argument it is read
    #: with (``via_argument``), how the read stacks here, and the inputs it binds (:meth:`Formulas.bound`).
    includes: list[tuple[str, bool, str, str, str, frozenset[Stacking], Bound]]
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
    #: What each worn row adds, a worn stat's grants.
    worn: WornItemRepo
    #: The formulas read, and each rule's own reads by rule: every rule of the formulas once built.
    formulas: Formulas
    own_reads: dict[str, OwnReads]
    #: Finds the rows a term of the game's code reads; None on a build that holds no formulas.
    reads_rows: Resolver | None = None

    def build(self) -> None:
        record = self.fact(STAT_FORMULAS)
        if record is None:
            return
        screens = self.fact(SCREEN_FORMULAS)
        self.formulas = formulas = Formulas.read(record, screens)
        readings = rule_readings(formulas.code(rule) for rule in formulas.rules)
        formulas.told(readings)
        sources, working = bonus_terms()
        sources, unkeyed = keyed_from_code(sources, record, list_readers())
        for problem in unkeyed:
            self.version.problem(problem)
        resolver = self.resolver({one.repository for one in sources} | {one.via_repository for one in sources}
                                 | {ItemRepo.__name__}, sources, working)
        self.reads_rows = resolver
        self._check_worn(record)
        refused, display = stat_refusals(formulas)
        for rule, reason in sorted(refused.items()):
            self.version.problem(f"stat_formulas: {rule} was not read: {reason}")
        for problem in display:
            self.version.problem(problem)
        names = stat_names()
        direct = self.own_reads = {}
        bound_reads: dict[tuple[str, Bound], OwnReads] = {}
        self._lengths: dict[str, dict[str, int]] = {}
        for table, fact in COMPUTED_LISTS.items():
            lists = self.fact(fact)
            if lists is None:
                self.version.problem(f"{fact.name} was not read: reads of {table} past a list's end are kept")
            self._lengths[table] = dict(lists.lengths) if lists is not None else {}

        def own(rule: str, bound: Bound = ()) -> OwnReads:
            if (rule, bound) not in bound_reads:
                bound_reads[rule, bound] = self._direct(rule, formulas, resolver, readings[formulas.code(rule)], bound)
            return bound_reads[rule, bound] if bound else direct.setdefault(rule, bound_reads[rule, bound])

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
        return {key: str(exported_dump(row).get("name", key)) for key, row in loaded.items()}

    def _add_store(self, store: StatStore, stored: list[StatBonusGrant], labels: Mapping[str, str]) -> None:
        """The stat that lists what ``store.rule`` writes into ``store.into``."""
        grants = [one.named_into(labels.get(index, "")) for one in stored
                  if (index := one.stored_index(store.into)) is not None]
        if grants:
            self.add(store.id, StatBonus(id=store.id, name=store.name, grants=grants, includes=[],
                                         unresolved=[], places=[], targets=[]))

    @staticmethod
    def _expanded(
        rule: str, own: Callable[[str, Bound], OwnReads], names: Mapping[str, str]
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
        mine = own(rule, ())
        grants = list(mine.grants)
        unresolved = list(mine.unresolved)
        includes: list[str] = []
        held: dict[str, list[str]] = {}
        aimed: dict[str, list[str]] = {}
        seen: set[tuple[str, str, str, str, Bound]] = {(rule, "", "", "", ())}
        queue = list(mine.includes)
        while queue:
            target, inside, where, against, argument, outer, binding = queue.pop(0)
            if (target, where, against, argument, binding) in seen:
                continue
            seen.add((target, where, against, argument, binding))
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
            theirs = own(target, binding)
            grants.extend(_summed_into(one.through(target, argument, inside, where, against), outer, rule, target)
                          for one in theirs.grants)
            unresolved.extend(theirs.unresolved)
            queue.extend((deeper, inside or deeper_inside, where or deeper_where, against or deeper_against,
                          deeper_argument, outer if _factor(outer) else deeper_outer, deeper_binding)
                         for deeper, deeper_inside, deeper_where, deeper_against, deeper_argument, deeper_outer,
                         deeper_binding in theirs.includes)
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
        for place in sorted(found.replaces, key=place_order):
            replaces = found.replaces[place]
            if str(place) not in used and not replaces:
                continue
            name = place_names.get((place.kind, place.start), "") if place.start is not None else ""
            out.append(listed_place(place, name, replaces, found.fixed.get(place), list(held.get(str(place), []))))
        return out

    def _place_names(self) -> dict[tuple[str, int], str]:
        """The game's names for maps by number, and for caverns by index."""
        names: dict[tuple[str, int], str] = {
            ("cavern", index): name for index, name in cavern_names().items()}
        if MapNameRepo(self.version).sections_present():
            for one in Loader.for_version(self.version).get(MapNameRepo).as_list:
                names[("map", one.id)] = one.name
        return names

    def _direct(self, rule: str, formulas: Formulas, resolver: Resolver, reading: RuleReading,
                bound: Bound = ()) -> OwnReads:
        """The rule's own grants, the rules it reads, and its unresolved terms, in the branches ``bound`` runs.
        A term read in two places is a grant in each (:mod:`core.bonuses.places`)."""
        grants: list[StatBonusGrant] = []
        includes: list[tuple[str, bool, str, str, str, frozenset[Stacking], Bound]] = []
        unresolved: list[StatBonusTerm] = []
        stored: list[StatBonusGrant] = []
        percent, found = reading.percent, reading.places
        stacking = {str(term): ways for term, ways in reading.stacking.items()}
        scales = {str(term): next(iter(read)) for term, read in reading.scales.items() if len(read) == 1}

        def stacking_of(term: str) -> set[Stacking]:
            return stacking.get(term, set())

        def wheres(term: Term) -> list[str]:
            return [str(one) if one is not None else "" for one in found.terms.get(term) or [None]]

        for term in formulas.terms(rule, bound):
            source = resolver.source_of(term, rule)
            target = formulas.reference(term)
            if target is not None and (source is None or source.descends):
                if target != rule:
                    against = found.targets.get(term, "")
                    argument, binding = term.block_argument(target), formulas.bound(term, target)
                    for where in wheres(term):
                        if (target, where, against, argument, binding) not in {
                                (one, at, on, said, bind) for one, _, at, on, said, _, bind in includes}:
                            includes.append((target, term in percent, where, against, argument,
                                             frozenset(stacking.get(str(term), ())), binding))
                if source is None:
                    continue
            if term.name in GUARD_CALLS or resolver.is_working(term, rule):
                continue
            if _stacks(stacking.get(str(term), set()), rule)["stacks"] == ["stored"]:
                for into in sorted({one.into for one in stacking_of(str(term)) if one.kind == "stored"}):
                    stored.extend(self._grant(term, row, resolver, False).stored_in(into)
                                  for row in resolver.rows(term, rule)[1])
                continue
            found_source, read = resolver.rows(term, rule)
            rows = [one for one in read if not self._past_end(term, one)]
            ways = _stacks(stacking.get(str(term), set()), rule)["stacks"]
            if found_source is None or not rows:
                unresolved.append(StatBonusTerm(term=str(term), reason=_unread(term, found_source, read), stacks=ways))
            else:
                aimed = found.targets.get(term, "")
                stacks = _stacks(stacking.get(str(term), set()), rule)
                scale = scales.get(str(term), 1.0)
                for where in wheres(term):
                    grants.extend(self._grant(term, row, resolver, term in percent).placed(where, aimed, scale=scale, **stacks)
                                  for row in rows)
        for stat in WornStat:
            if stat.rule == rule:
                grants.extend(self._worn(stat, formulas))
        return OwnReads(grants, includes, unresolved, found, stored)

    def _check_worn(self, record: StatFormulasRecord) -> None:
        """A problem for each rule `worn_mismatch` finds."""
        for rule in worn_mismatch(record):
            self.version.problem(f"WornStat: {rule} (each WornStat is a TotalStats rule reading {WORN_TOTAL} and every WornTotal)")

    def _worn(self, stat: WornStat, formulas: Formulas) -> list[StatBonusGrant]:
        """One grant per row adding to ``stat`` (`WornItemRepo`), stacking as the rule reads its total; none for a
        total the rule does not read on this build."""
        code = formulas.code(stat.rule)
        stacks = {total: _stacks(ways, stat.rule) for total in WornTotal if (ways := field_stacking(code, total.read_as))}
        return [worn.grant(stat, **stacks[worn.total]) for worn in self.worn.as_list
                if stat in worn.amounts and worn.total in stacks]

    def _past_end(self, term: Term, row: BonusKey) -> bool:
        """Whether ``term`` reads ``row``'s computed list at an index past the list's end
        (``CalcTalentMAP[42][9]`` on a list of 9)."""
        length = self._lengths.get(term.name, {}).get(row.key) if term.kind == "table" else None
        return length is not None and len(term.args) > 1 and term.args[1] not in range(length)

    @staticmethod
    def _grant(term: Term, row: BonusKey, resolver: Resolver, percent: bool) -> StatBonusGrant:
        return resolver.grant(term, row, percent)

    def resolver(self, names: set[str], sources: Iterable[Source], working: Iterable[Working]) -> Resolver:
        """A resolver over each named repository this build can build: its rows as exported, each with its
        place, and as its models, which answer for their keys and words."""
        rows, places, models = exported_rows(self.version, names)
        found = {name: {key: {**row, POSITION: places[name][key]}
                                         for key, row in held.items()} for name, held in rows.items()}
        missing = sorted(names - set(found) - {""})
        if missing:
            self.version.problem(
                "StatBonusRepo: bonus_terms.toml names repositories this build "
                "cannot build, whose terms resolve to no row: " + ", ".join(missing)
            )
        return Resolver(found, sources, working, models)


class _Stacks(TypedDict):
    stacks: list[str]
    group: str
    divides: bool


def _stacks(ways: set[Stacking], rule: str) -> _Stacks:
    """A grant's stacking fields from the places its term is read in ``rule``."""
    kinds = sorted({one.kind for one in ways}) or ["unclassified"]
    groups = sorted({one.group for one in ways if one.group})
    return _Stacks(stacks=kinds, group=f"{rule}@{groups[0]}" if groups else "",
                   divides=any(one.divides for one in ways))


def _unread(term: Term, source: Source | None, read: list[BonusKey]) -> str:
    """Why ``term`` grants no row: a save read no source names is the player's own state or a bonus not read
    yet; a source's rows can lie past the list's end, be keyed by a computed key, or be missing."""
    if source is None:
        return "save read" if term.kind == "save" else "no source"
    return "past the list's end" if read else "computed key" if source.key_of(term) is None else "no row"


def _factor(ways: frozenset[Stacking]) -> str:
    """The one factor kind (``percent``, ``multiplier``) a read stacks as, or ""."""
    kinds = {one.kind.removesuffix(" group") for one in ways}
    return next(iter(kinds)) if len(kinds) == 1 and kinds <= {"percent", "multiplier"} else ""


def _summed_into(grant: StatBonusGrant, ways: frozenset[Stacking], rule: str, target: str) -> StatBonusGrant:
    """An included rule's added row, read where the stat makes the rule's value a factor
    (``1 + Rule / 100``): a member of that factor's group, the read's own place its group."""
    kind = _factor(ways)
    if grant.stacks != ["added"] or not kind:
        return grant
    groups = sorted({one.group for one in ways if one.group})
    return grant.placed(grant.where, grant.target, [f"{kind} group"], f"{rule}@{groups[0] if groups else target}",
                        any(one.divides for one in ways), grant.scale)
