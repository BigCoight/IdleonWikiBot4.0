"""Each named stat's list of the bonuses it reads, and each view of one stat's terms against some monsters."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterable
from dataclasses import dataclass

from idleonwikibot.models.plumbing.bonus_index.stat_bonus import (
    StatBonus,
    StatBonusGrant,
)
from idleonwikibot.models.plumbing.bonus_index.stat_list import (
    StatList,
    StatListGroup,
    StatListPlace,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.bonus_index.bonus_entry_repo import BonusEntryRepo
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.plumbing.bonus_index.stat_lists import stat_views

#: How each stacking kind (:mod:`core.bonuses.stacking`) is written in a list's ``stacks``; a
#: group's kind takes its number within the stat, and a factor that divides the stat a leading ``/``.
STACK_CODES = {
    "added": "+", "percent": "%", "percent group": "%", "multiplier": "x", "multiplier group": "x",
    "cap": "cap", "floor": "floor", "power": "pow", "gate": "gate", "unclassified": "?",
}
DIVIDING = frozenset({"percent", "percent group", "multiplier", "multiplier group"})

class _Named:
    """The bonuses of one build by the bonus a grant reads, each listed by its key in `BonusEntryRepo`,
    and the stats by the rule each reads."""

    def __init__(self, entries: BonusEntryRepo, stats: StatBonusRepo) -> None:
        self.entries = entries
        self.stats = stats

    def rule_name(self, rule: str) -> str:
        """The name of the stat ``rule`` reads; the rule itself where the stat has none."""
        found = self.stats.get(rule)
        return found.name if found is not None and found.name else rule

    def of(self, grant: StatBonusGrant) -> str:
        return grant.bonus.listed

    def first_each(self, grants: Iterable[StatBonusGrant]) -> list[StatBonusGrant]:
        """The first grant of each bonus: a bonus two terms read is listed, and stacks, as the first reads it."""
        seen: set[str] = set()
        kept: list[StatBonusGrant] = []
        for grant in grants:
            if self.of(grant) not in seen:
                seen.add(self.of(grant))
                kept.append(grant)
        return kept

    def listed(self, grants: Iterable[StatBonusGrant]) -> list[str]:
        return list({self.of(one): None for one in grants})


class StatListRepo(Repository[StatList]):
    """Each named stat's list (`StatBonusRepo`), by name, and each ``[[view]]`` of
    ``overrides/names/stat_names.toml``: one stat's grants that count against some monsters only."""

    sections = ()
    place = Place("Bonus Index")
    source = "derived"

    stats: StatBonusRepo
    entries: BonusEntryRepo

    def build(self) -> None:
        named = _Named(self.entries, self.stats)
        lists = [_Listed(stat.name, stat, stat.grants, stat.includes, "") for stat in self.stats.as_list if stat.name]
        for view in stat_views():
            viewed = self.stats.get(view.rule)
            if viewed is None:
                continue
            grants = [one for one in viewed.grants if one.target == view.target]
            none: list[str] = []
            held = next((one.includes for one in viewed.targets if one.id == view.target), none)
            lists.append(_Listed(view.name, viewed, grants, held, view.target))
        for one in sorted(lists, key=_named_by):
            self.add(one.name, _stat_list(one.name, one.stat, one.grants, one.includes, named, target=one.target))


@dataclass(frozen=True, slots=True)
class _Listed:
    """One list to make: its name, the stat, the grants it lists and the stats it reads, and the target of a view."""

    name: str
    stat: StatBonus
    grants: list[StatBonusGrant]
    includes: list[str]
    target: str


def _named_by(listed: _Listed) -> str:
    return listed.name


def _stat_list(name: str, stat: StatBonus, grants: list[StatBonusGrant], includes: list[str], named: _Named,
               target: str = "") -> StatList:
    """One list: the bonuses that count wherever the stat does, the named stats it reads, the places,
    and the bonuses that count against some monsters only. A view of the grants against one
    ``target`` says nothing of targets or what is raised, and a place only where its own rows count."""
    kept = named.first_each(one for one in grants if not one.where)
    bonuses = named.listed(kept)
    stores = [one for one in grants if one.into]
    raised: dict[str, list[str]] = defaultdict(list)
    for one in stores:
        if one.into_name and one.into_name not in raised[named.of(one)]:
            raised[named.of(one)].append(one.into_name)
    return StatList(
        name=name, rule=stat.id, bonuses=bonuses, includes=[named.rule_name(one) for one in includes],
        stacks=None if stores else _stacks(kept, bonuses, named),
        percent=named.listed(one for one in kept if one.percent), groups=_groups(kept, named),
        place_rows=_places(stat, grants, named, viewed=bool(target)), only_target=target,
        target_codes={} if target else {named.of(one): one.target for one in grants if one.target},
        raises={} if target else {bonus: ", ".join(held) for bonus, held in raised.items()})


def _stacks(kept: list[StatBonusGrant], listed: list[str], named: _Named) -> list[str]:
    """How each listed bonus stacks in the stat, in the list's order: ``%2`` is the second group of
    terms summed into one percentage factor."""
    numbers: dict[str, int] = {}
    codes: dict[str, set[str]] = defaultdict(set)
    for one in kept:
        for kind in one.stacks or ["unclassified"]:
            code = STACK_CODES.get(kind, "?")
            if kind.endswith("group") and one.group:
                code += str(numbers.setdefault(one.group, len(numbers) + 1))
            codes[named.of(one)].add(("/" if one.divides and kind in DIVIDING else "") + code)
    return [" ".join(sorted(codes.get(name) or {"?"})) for name in listed]


def _groups(grants: list[StatBonusGrant], named: _Named) -> list[StatListGroup]:
    """The stat's terms that read more than one bonus."""
    by_term: dict[str, list[str]] = defaultdict(list)
    words: dict[str, str] = {}
    for grant in grants:
        words.setdefault(grant.term, grant.term_words)
        if named.of(grant) not in by_term[grant.term]:
            by_term[grant.term].append(named.of(grant))
    out: list[StatListGroup] = []
    for term, members in by_term.items():
        if len(members) < 2:  # noqa: PLR2004 -- a group is more than one bonus
            continue
        out.append(StatListGroup(bonuses=members, words=words[term]))
    return out


def _places(stat: StatBonus, grants: list[StatBonusGrant], named: _Named, viewed: bool = False) -> list[StatListPlace]:
    """Each place of the stat with something said there, with the bonuses and stats that count there."""
    listed = {one.where for one in grants}
    out: list[StatListPlace] = []
    for place in stat.places:
        if place.id not in listed and not place.replaces:
            continue
        here = named.first_each(one for one in grants if one.where == place.id)
        if viewed and not here:
            continue
        out.append(StatListPlace(
            place=place, bonuses=named.listed(here), percent=named.listed(one for one in here if one.percent),
            includes=[] if viewed else [named.rule_name(one) for one in place.includes]))
    return out

