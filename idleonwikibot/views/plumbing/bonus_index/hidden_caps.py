"""The hidden caps a page notes: each cap ``overrides/wiki/hidden_caps.toml`` names, with what the note counts.

A cap is `BonusCapRepo`'s, and whether a player meets it is :mod:`views.bonus_caps`'. The file says which a
page notes; every figure is the game's. The page's words are `core/wiki/upgrade_caps.py`'s.
"""

from __future__ import annotations

import math
from collections.abc import Iterable
from dataclasses import dataclass

from idleonwikibot.core.bonuses.caps import CappedExpression
from idleonwikibot.models._core.base import Model
from idleonwikibot.models.overrides.wiki.hidden_caps import (
    HiddenCapNoted,
    HiddenCapsFile,
    Limit,
)
from idleonwikibot.models.plumbing.bonus_index.bonus_cap import BonusCap
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import BonusKey, StatBonusGrant
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos._core.view import View
from idleonwikibot.repos.cards.card_repo import CardRepo
from idleonwikibot.repos.plumbing.bonus_index.bonus_cap_repo import BonusCapRepo
from idleonwikibot.repos.plumbing.rules.bonus_caps_facts import BonusCapsFacts
from idleonwikibot.views.bonus_caps import Meets, MetCap, Reached, Rows
from idleonwikibot.views.plumbing.bonus_index.bonus_names import BonusRows
from idleonwikibot.views.upgrade_caps import SYSTEMS


class HiddenCap(Model):
    """One cap on a bonus as a note says it."""

    limit: float
    unit: str
    about: str = ""
    #: The level the bonus stops at, where the note says one.
    level: int | None = None
    #: The doubler without which the cap is never met.
    doubled_by: str | None = None
    #: The other bonuses that count toward it.
    shared: list[str] = []
    #: The bonuses that raise the limit, and the most they raise it to.
    raised_by: list[str] = []
    raised_to: float | None = None
    #: The effect of the row it holds back, where the row has several.
    slot: int | None = None

    class Meta:
        hide = ("slot",)


class RowCaps(Model):
    """A row's hidden caps, its repository, and the name a table lists the row by."""

    repository: str
    name: str
    caps: list[HiddenCap]
    #: Whether the row is a card.
    of_card: bool = False


@dataclass(frozen=True, slots=True)
class Loaded:
    """One build's repositories, as the caps read them."""

    version: Version

    def repo[T: AnyRepository](self, repo_class: type[T]) -> T:
        return Loader.for_version(self.version).get(repo_class)


def _of(entry: HiddenCapNoted, grant: StatBonusGrant) -> bool:
    return (grant.repository, grant.key) == (entry.repository, entry.key) and entry.slot in (None, grant.slot)


class HiddenCaps(View[RowCaps]):
    """Each row whose hidden caps a page notes, by ``<repository>|<key>``."""

    sections = ()
    place = Place("Bonus Index")
    source = "derived"

    caps: BonusCapRepo
    names: BonusRows
    capped: BonusCapsFacts

    def build(self) -> None:
        held = self.caps.as_list
        if not held:
            return
        rows = Rows(Loaded(self.version))
        for entry in override_file(HiddenCapsFile).noted:
            if entry.reads:
                self._read_directly(entry, rows)
                continue
            named = [(cap, one) for cap in held if math.isclose(cap.cap, entry.cap)
                     for one in cap.bonuses if _of(entry, one.grant) and one.counted is not None]
            if not named:
                self.version.problem(f"HiddenCaps: the build caps {entry.repository} {entry.key} nowhere at {entry.cap}")
                continue
            cap, bonus = named[0]
            met = rows.met(cap)
            if met.meets in (Meets.Short, Meets.Matched) and not entry.reach:
                self.version.problem(f"HiddenCaps: {entry.repository} {entry.key} never passes its cap of {entry.cap}")
                continue
            noted = self._noted(entry, met, next(one for one in met.reached if one.bonus is bonus), rows)
            self._hold(entry, bonus.grant.name, noted)

    def _hold(self, entry: HiddenCapNoted, name: str, noted: HiddenCap) -> None:
        row = self.get(f"{entry.repository}|{entry.key}")
        if row is None:
            self.add(f"{entry.repository}|{entry.key}", RowCaps(
                repository=entry.repository, of_card=entry.repository == CardRepo.__name__, name=name, caps=[noted]))
        else:
            row.caps.append(noted)

    def _read_directly(self, entry: HiddenCapNoted, rows: Rows) -> None:
        """Note a cap on a value the code reads by ``entry.reads``, which no row of the stats answers for."""
        found, name = self.capped.row(), rows.name(entry.repository, entry.key)
        codes = () if found is None else (
            CappedExpression(one.rule.expression, tuple(one.rule.inputs), one.bound, one.cap)
            for one in found.caps if one.cap is not None and math.isclose(one.cap, entry.cap))
        counted = next((most for code in codes for read in code.reads
                        if entry.reads in read.name and (most := code.counted(read)) is not None), None)
        if name is None or counted is None:
            self.version.problem(f"HiddenCaps: the build caps {entry.reads} of {entry.repository} {entry.key} nowhere at {entry.cap}")
            return
        limit = entry.cap if entry.limit is Limit.Cap else counted
        self._hold(entry, name, HiddenCap(limit=limit, unit=entry.unit, about=entry.about, slot=entry.slot))

    def of_bonus(self, bonus: BonusKey) -> list[HiddenCap]:
        """The caps noted on one bonus of a row: those of the row's effect it is."""
        row = self.get(f"{bonus.repository}|{bonus.key}")
        return [] if row is None else [one for one in row.caps if one.slot in (None, bonus.slot)]

    def of_row(self, repository: str, key: object) -> list[HiddenCap]:
        """The caps noted on the row of ``repository`` a table holds by its key there, or by its name."""
        wanted, none = f"{key}".casefold(), list[HiddenCap]()
        return next((row.caps for listed, row in self.items() if row.repository == repository
                     and wanted in (listed.partition("|")[2].casefold(), row.name.casefold())), none)

    def _noted(self, entry: HiddenCapNoted, met: MetCap, own: Reached, rows: Rows) -> HiddenCap:
        cap, grant = met.cap, own.bonus.grant
        for one in cap.raised_by if cap.raised_to is not None else []:
            share = rows.reached(one).share(doubled=True)
            if share is not None and share < 1:
                self.version.problem(f"HiddenCaps: {one.grant.name} never takes the limit of {entry.key} to {cap.raised_to}")
        shared: dict[str, None] = dict.fromkeys((self._name(one.grant) for one in cap.bonuses
                                                 if one.grant.name != grant.name and one.grant.name not in entry.without), None)
        raised: dict[str, None] = dict.fromkeys((self._name(one.grant) for one in cap.raised_by), None)
        return HiddenCap(
            limit=_limit(entry.limit, cap, own.bonus.counted or 0), unit=entry.unit, about=entry.about,
            level=rows.level(own) if entry.level else None,
            doubled_by=own.doubler.name if (met.needs_doubler or entry.reach) and own.doubler is not None else None,
            shared=[*shared], raised_by=[*raised],
            raised_to=cap.raised_to, slot=entry.slot)

    def _name(self, grant: StatBonusGrant) -> str:
        """What a page lists the bonus by; the game's name for one no stat reads."""
        found = self.names.get(grant.bonus.listed)
        return grant.name if found is None else found.name


def _limit(kind: Limit, cap: BonusCap, counted: float) -> float:
    if kind is Limit.Bonus:
        return counted
    if kind is Limit.Cap:
        return cap.cap
    if kind is Limit.Times:
        return 1 + counted
    return 100 * (cap.cap if cap.bound == "min" else 1 - cap.cap)


def unjudged(caps: Iterable[MetCap]) -> list[str]:
    """Each cap a bonus passes that neither the file nor the systems noting their own (`SYSTEMS`) judge."""
    file = override_file(HiddenCapsFile)
    judged = {(one.repository, one.key) for one in file.noted} | {(one.repository, one.key) for one in file.left}
    return [one.cap.render() for one in caps if one.meets is Meets.Met and not one.cap.asks_only
            and not any((grant.repository, grant.key) in judged or grant.repository in SYSTEMS
                        for grant in (held.grant for held in one.cap.bonuses))]
