"""Every stat the game computes, and the game rows its formula reads."""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass
from typing import Any

from idleonwikibot.core.bonuses.branches import Bound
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
from idleonwikibot.core.bonuses.scales import term_scales
from idleonwikibot.core.bonuses.stacking import Stacking, field_stacking, term_stacking
from idleonwikibot.core.bonuses.terms import Formulas, Term, rule_code
from idleonwikibot.core.bonuses.vocabulary import GUARD_CALLS
from idleonwikibot.facts.plumbing.bonus_index.screen_formulas import SCREEN_FORMULAS
from idleonwikibot.facts.plumbing.bonus_index.stat_formulas import STAT_FORMULAS
from idleonwikibot.facts.talents.talent_computed_lists import TALENT_COMPUTED_LISTS
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import (
    StatBonus,
    StatBonusGrant,
    StatBonusPlace,
    StatBonusTarget,
    StatBonusTerm,
)
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import AnyRepository, Repository
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.registry import all_repositories
from idleonwikibot.repos.general.maps.map_name_repo import MapNameRepo
from idleonwikibot.repos.plumbing.bonus_index.stat_lists import (
    StatStore,
    stat_names,
    stat_stores,
)

#: A rule is a stat when this many of its own terms read game rows. One is
#: enough: Gaming's evolution chance reads one row (a crop scientist bonus)
#: besides the save's upgrade levels, and is still a stat a player looks up.
LEAST_SOURCES = bot_parameter(1, why="a bound, step or probe of the bot's own search, not a value of the game")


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
    source = "derived"  # It reaches other repositories through the loader.
    #: The formulas read, and each rule's own reads by rule: every rule of the formulas once built.
    formulas: Formulas
    own_reads: dict[str, OwnReads]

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
        self.formulas = formulas = Formulas.from_record(merged)
        formulas.inputs = record.inputs() | ({} if screens is None else screens.inputs())
        sources, working = bonus_terms()
        totals = equipment_totals()
        resolver = Resolver(self._repositories({one.repository for one in sources}
                                               | {one.via_repository for one in sources}
                                               | {one.repository for one in totals}),
                            sources, working)
        for rule, reason in sorted(formulas.refused.items()):
            self.version.problem(f"stat_formulas: {rule} was not read: {reason}")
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
                bound_reads[rule, bound] = self._direct(rule, formulas, resolver, totals, bound)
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
        rule: str, own: Callable[[str, Bound], OwnReads], names: Mapping[str, str]
    ) -> tuple[list[StatBonusGrant], list[str], list[StatBonusTerm], dict[str, list[str]],
               dict[str, list[str]]]:
        """The stat's grants with those of every unnamed rule it reads.

        A rule with a name is a stat of its own (LUK in Drop Rate) and stays an include. A rule
        without one is a piece of this stat's formula (Drop Rate's Glunko multiplier) and its rows
        are this stat's, each saying the rule it came through. A row read inside a percentage factor of this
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
            grants.extend(one.model_copy(update={"via": target, "via_argument": argument,
                                                 "percent": one.percent or inside,
                                                 "where": where or one.where,
                                                 "target": against or one.target,
                                                 **_summed_into(one, outer, rule, target)})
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
                totals: tuple[Total, ...] = (), bound: Bound = ()) -> OwnReads:
        """The rule's own grants, the rules it reads, and its unresolved terms, in the branches ``bound`` runs.
        A term read in two places is a grant in each (:mod:`core.bonuses.places`)."""
        grants: list[StatBonusGrant] = []
        includes: list[tuple[str, bool, str, str, str, frozenset[Stacking], Bound]] = []
        unresolved: list[StatBonusTerm] = []
        stored: list[StatBonusGrant] = []
        percent = formulas.percent(rule)
        found = rule_places(code := rule_code(formulas.rules[rule]))
        stacking = {str(term): ways for term, ways in term_stacking(code).items()}
        scales = {str(term): next(iter(read)) for term, read in term_scales(code).items() if len(read) == 1}

        def wheres(term: Term) -> list[str]:
            return [str(one) if one is not None else "" for one in found.terms.get(term) or [None]]

        for term in formulas.terms(rule, bound):
            source = resolver.source_of(term, rule)
            target = formulas.reference(term)
            if target is not None and (source is None or source.descends):
                if target != rule:
                    against = found.targets.get(term, "")
                    argument, binding = _block_argument(term, target), formulas.bound(term, target)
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
                for into in sorted({one.into for one in stacking.get(str(term), set()) if one.kind == "stored"}):
                    stored.extend(self._grant(term, row, resolver, False)
                                  .model_copy(update={"into": into, "stacks": ["stored"]})
                                  for row in resolver.rows(term, rule)[1])
                continue
            found_source, read = resolver.rows(term, rule)
            rows = [one for one in read if not self._past_end(term, one)]
            ways = _stacks(stacking.get(str(term), set()), rule)["stacks"]
            if found_source is None:
                # A save read no source names is the player's own state or a bonus not read yet.
                reason = "save read" if term.kind == "save" else "no source"
                unresolved.append(StatBonusTerm(term=str(term), reason=reason, stacks=ways))
            elif not rows:
                reason = "past the list's end" if read else "computed key" if found_source.key_of(term) is None else "no row"
                unresolved.append(StatBonusTerm(term=str(term), reason=reason, stacks=ways))
            else:
                aimed = found.targets.get(term, "")
                stacks = {**_stacks(stacking.get(str(term), set()), rule), "scale": scales.get(str(term), 1.0)}
                for where in wheres(term):
                    grants.extend(self._grant(term, row, resolver, term in percent)
                                  .model_copy(update={"where": where, "target": aimed, **stacks})
                                  for row in rows)
        for total in totals:
            if total.rule == rule:
                grants.extend(self._carriers(total, resolver, formulas, rule))
        return OwnReads(grants, includes, unresolved, found, stored)

    def _past_end(self, term: Term, row: Row) -> bool:
        """Whether ``term`` reads ``row``'s computed list at an index past the list's end
        (``CalcTalentMAP[42][9]`` on a list of 9)."""
        length = self._lengths.get(term.name, {}).get(row.key) if term.kind == "table" else None
        return length is not None and len(term.args) > 1 and term.args[1] not in range(length)

    @staticmethod
    def _carriers(total: Total, resolver: Resolver, formulas: Formulas, rule: str) -> list[StatBonusGrant]:
        """One grant per row carrying the field the game sums into the stat's total,
        stacking as the rule reads the total."""
        ways = field_stacking(rule_code(formulas.rules[rule]), total.into or total.total)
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
            repo: AnyRepository = loader.get(repo_cls)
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

    A keyed rule's argument is its name (``SkillStats.AllSkillxpz``); a block with no dispatch
    (``TalentEnh.TalentEnh``) branches on its argument inside, and the argument is otherwise lost.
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



def _factor(ways: frozenset[Stacking]) -> str:
    """The one factor kind (``percent``, ``multiplier``) a read stacks as, or ""."""
    kinds = {one.kind.removesuffix(" group") for one in ways}
    return next(iter(kinds)) if len(kinds) == 1 and kinds <= {"percent", "multiplier"} else ""


def _summed_into(grant: StatBonusGrant, ways: frozenset[Stacking], rule: str, target: str) -> dict[str, object]:
    """An included rule's added row, read where the stat makes the rule's value a factor
    (``1 + Rule / 100``): a member of that factor's group, the read's own place its group."""
    kind = _factor(ways)
    if grant.stacks != ["added"] or not kind:
        return {}
    groups = sorted({one.group for one in ways if one.group})
    return {"stacks": [f"{kind} group"], "group": f"{rule}@{groups[0] if groups else target}",
            "divides": any(one.divides for one in ways)}
