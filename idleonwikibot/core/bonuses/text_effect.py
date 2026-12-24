"""Bonus rows whose text and whose effect in the game's code disagree.

Two disagreements are judged, each from the bonus flow (`StatBonusRepo`), never
from what a page says:

- **A multiplier read as a percentage.** The text shows the row's value as a
  multiplier (``{x``), and every place any stat reads the row is a
  ``1 + v/100`` factor (``percent`` or ``percent group``). ``}x`` is the game's
  own display of ``1 + v/100`` and agrees; ``1.{x`` shows the same. A written
  multiplier (``*1.05x Jade Gain``) is left out: read as ``1 + 5/100`` it agrees,
  and the flow holds no value to tell it apart.
- **"All Stats" short of the four.** The text says all stats, and the row,
  followed through each stat's ``includes``, reaches fewer than STR, AGI, WIS
  and LUK. A row read one slot per stat (a star sign) is judged on all its
  slots together.
- **"All characters" read per character.** A talent's text says it works on
  all characters, and the flow reads it with ``GetTalentNumber``: the level of
  the character playing. A talent that does work on all characters is read
  with ``getbonus2(..., -1)``, the highest level on the account.

Two more are judged from repositories, not the flow (:func:`capped`,
:func:`scaled`):

- **A main bonus capped below its text.** A rule reads an artifact's main bonus
  through ``min`` (``SailingArtifact.main_cap``), and the most its forms' text
  multiplies the bonus to is past the cap.
- **A blessing scaled by the character.** The game multiplies a god's blessing
  by a factor between two bounds (``DivinityGod.blessing_scale_low``), which
  its text and its table's value a level do not say.

- **Its own multiplier summed with others.** The text shows the value as
  ``1 + v/100`` (``}x``, ``1.}x``), and every place the row is read it is one
  term of a ``1 + (…)/100`` sum with other bonuses: it raises that sum, not
  the stat on its own.

The vault's upgrades are also judged from where the code reads each one
(``upgrade_vault_reads``, :func:`vault_reads`): an upgrade no read names, one
read at a part of its value (``.4 * VaultUpgBonus(10)``), one summed as above,
and one whose bonus grows past some levels by more than its one amount.

The Royal Armory's upgrades are judged by a read routed through another list
(:func:`armory_reads`): an upgrade no written read names, whose index the code
reads in the Spelunking shop's list past that list's end, in a place that also
reads the Armory. That read is always 0, so the upgrade never applies.

Other readings (``{%`` against an own multiplier, the stat a text names) are
left out: the stacking kind cannot tell a scaling term from a missing ``/100``.

The flow does not see what a screen writes in place of a mark, so a person
judges each row once (``overrides/names/text_effect.toml``): the screen agrees
with the code, or a page shows the disagreement. A judgement rests on the
row's text, and is stale once the text changes or the row stops disagreeing.
"""

from __future__ import annotations

import re
from collections import defaultdict
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from typing import Protocol

from idleonwikibot.core.bonuses.scales import term_scales
from idleonwikibot.core.bonuses.stacking import term_stacking
from idleonwikibot.core.bonuses.terms import Term
from idleonwikibot.core.bonuses.vocabulary import FORMS, FOUR, MULTIPLIES
from idleonwikibot.models._core.tiered_upgrade import ArmoryUpgrade, VaultUpgrade
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonus, StatBonusGrant
from idleonwikibot.models.world_5.divinity.divinity_god import DivinityGod
from idleonwikibot.models.world_5.sailing.artifacts.sailing_artifact import (
    SailingArtifact,
)
from idleonwikibot.repos._core.overrides import load

MULTIPLIER = "multiplier read as a percentage"
ALL_STATS = "all stats short of the four"
ALL_CHARACTERS = "all characters, read per character"
CAPPED = "main bonus capped below its text"
SCALED = "scaled by the character"
SUMMED = "own multiplier summed with others"
UNREAD = "read nowhere"
PART = "read at a part of its value"
EXTRA = "more a level past some levels"
MISROUTED = "read through another list"
LOST = "upgraded value missed by the code's test"
#: The value shown as its own ``1 + v/100`` multiplier.
SAYS_TIMES = re.compile(r"\}\s?x")
#: The value shown as a multiplier; not ``}x`` and not ``1.{x``.
RAW_MULTIPLIER = re.compile(r"(?<!1\.)\{\s?x")
PERCENT_KINDS = frozenset({"percent", "percent group"})
SAYS_ALL_STATS = re.compile(r"\ball stats?\b", re.IGNORECASE)
SAYS_ALL_CHARACTERS = re.compile(r"\bworks? on all char(?:acter)?s\b", re.IGNORECASE)
#: The flow's term for a talent read at the playing character's own level.
OWN_TALENT = "GetTalentNumber("


@dataclass(frozen=True, slots=True)
class Mismatch:
    """One row whose text and effect disagree."""

    kind: str
    repository: str
    key: str
    name: str
    text: str
    #: The stats that read the row, by name, in order.
    stats: tuple[str, ...]
    #: For ``ALL_STATS``: which of the four it reaches. For ``SUMMED``: the bonuses
    #: it is summed with that have a name, then "" once for each that has none.
    reaches: tuple[str, ...] = ()
    #: For ``CAPPED``: the cap. For ``SCALED``: the value a level, and the factor's bounds.
    #: For ``PART``: the part. For ``EXTRA``: each amount more a level, and the level it is past.
    values: tuple[float, ...] = ()

    def render(self) -> str:
        if self.kind in (ALL_STATS, SUMMED):
            where = f"reaches {', '.join(self.reaches) or 'none of them'}"
        elif self.reaches:
            where = f"read in {', '.join(self.stats)}, against {', '.join(self.reaches)}"
        elif self.values:
            where = f"read as {', '.join(f'{one:g}' for one in self.values)}"
        else:
            where = f"read in {', '.join(self.stats)}"
        return f"{self.repository} {self.key} ({self.kind}): {self.text!r}, {where}"


def stat_name(stat: StatBonus) -> str:
    return stat.name or stat.id


@dataclass(frozen=True, slots=True)
class BonusRow:
    """One row the stats read, with every grant that reads it."""

    repository: str
    key: str
    name: str
    text: str
    #: Each stat that reads it, with the grant.
    uses: tuple[tuple[StatBonus, StatBonusGrant], ...]

    @property
    def named(self) -> tuple[str, str, str, str, tuple[str, ...]]:
        """What a :class:`Mismatch` says of the row: its repository, key, name, text and stats."""
        return (self.repository, self.key, self.name, self.text, tuple({stat_name(stat): None for stat, _ in self.uses}))


def rows_of(stats: Iterable[StatBonus]) -> list[BonusRow]:
    """Each effect with words of each row the stats read, by repository, key and words."""
    held: dict[tuple[str, str, str], list[tuple[StatBonus, StatBonusGrant]]] = defaultdict(list)
    for stat in stats:
        for grant in stat.grants:
            if grant.text:
                held[(grant.repository, grant.key, grant.text)].append((stat, grant))
    return [BonusRow(repository, key, uses[0][1].name, text, tuple(uses))
            for (repository, key, text), uses in sorted(held.items())]


def reach_of(stats: Iterable[StatBonus]) -> dict[str, set[str]]:
    """Each stat's id, with the ids of every stat reading it through ``includes``, itself among them."""
    stats = list(stats)
    named = {stat_name(one): one.id for one in stats}
    readers: dict[str, set[str]] = defaultdict(set)
    for one in stats:
        for held in one.includes:
            readers[named.get(held, held)].add(one.id)
    reach: dict[str, set[str]] = {}
    for one in stats:
        seen, todo = {one.id}, [one.id]
        while todo:
            for reader in readers.get(todo.pop(), ()):
                if reader not in seen:
                    seen.add(reader)
                    todo.append(reader)
        reach[one.id] = seen
    return reach


def mismatches(stats: Iterable[StatBonus]) -> list[Mismatch]:
    """Every row of the stats' grants whose text and effect disagree, by repository and key."""
    listed = list(stats)
    by_row: dict[tuple[str, str], list[tuple[StatBonus, int]]] = defaultdict(list)
    for stat in listed:
        for at, grant in enumerate(stat.grants):
            by_row[(grant.repository, grant.key)].append((stat, at))
    reach = reach_of(listed)
    four = {one.id: stat_name(one) for one in listed if stat_name(one) in FOUR}
    found: list[Mismatch] = []
    for (repository, key), uses in sorted(by_row.items()):
        grants = [stat.grants[at] for stat, at in uses]
        text = next((one.text for one in grants if one.text), "")
        if not text:
            continue
        names = tuple(dict.fromkeys(stat_name(stat) for stat, _ in uses))
        row = (repository, key, grants[0].name, text, names)
        kinds = {kind for one in grants for kind in one.stacks}
        if RAW_MULTIPLIER.search(text) and kinds and kinds <= PERCENT_KINDS:
            found.append(Mismatch(MULTIPLIER, *row))
        if SAYS_ALL_STATS.search(text):
            reached = set().union(*(reach[stat.id] for stat, _ in uses)) & set(four)
            if len(reached) < len(FOUR):
                found.append(Mismatch(ALL_STATS, *row, reaches=tuple(four[one] for one in sorted(reached))))
        if SAYS_ALL_CHARACTERS.search(text) and all(one.term.startswith(OWN_TALENT) for one in grants):
            found.append(Mismatch(ALL_CHARACTERS, *row))
        mates = [mates_of(stat, stat.grants[at]) for stat, at in uses]
        if SAYS_TIMES.search(text) and kinds == {"percent group"} and all(mates):
            found.append(Mismatch(SUMMED, *row, reaches=tuple({one: None for many in mates for one in many})))
    return found


def mates_of(stat: StatBonus, grant: StatBonusGrant) -> list[str]:
    """The names of the other rows ``grant`` is summed with in ``stat``, each once."""
    return list({one.name: None for one in stat.grants if grant.group and one.group == grant.group
                 and (one.repository, one.key) != (grant.repository, grant.key)})


def term_names(stats: Iterable[StatBonus]) -> dict[str, str]:
    """Each term of the stats' grants that reads one row, with the row's name."""
    read: dict[str, set[str]] = defaultdict(set)
    for stat in stats:
        for grant in stat.grants:
            read[grant.term].add(grant.name)
    return {term: next(iter(rows)) for term, rows in read.items() if len(rows) == 1}


def vault_reads(upgrades: Mapping[int, VaultUpgrade], names: Mapping[str, str]) -> list[Mismatch]:
    """Every vault upgrade whose reads in the code disagree with its text, by its place in the vault.

    ``names`` names the bonus a term reads, by the term as :class:`Term` writes it,
    where one row is; a term it does not name is counted, not named.
    """
    found: list[Mismatch] = []
    for at, one in upgrades.items():
        text, name = str(one.description), str(one.name)
        row = ("VaultUpgradeRepo", str(at), name, text, ())
        if one.extra_levels:
            found.append(Mismatch(EXTRA, *row, values=tuple(value for pair in one.extra_levels for value in pair)))
        expressions = one.reads
        if expressions is None:
            continue
        if not expressions:
            found.append(Mismatch(UNREAD, *row))
            continue
        term = Term("call", "Summoning", ("VaultUpgBonus", at, 0))
        codes = [f"function _(){{return {expression}}}" for expression in expressions]
        scales = {scale for code in codes for scale in term_scales(code).get(term, {1.0})}
        if len(scales) == 1 and scales != {1.0}:
            found.append(Mismatch(PART, *row, values=tuple(scales)))
        summed = [_summed(code, term, names) for code in codes]
        if SAYS_TIMES.search(text) and all(summed):
            named = {one: None for many in summed for one in many if one}
            unnamed = max(sum(1 for one in many if not one) for many in summed)
            found.append(Mismatch(SUMMED, *row, reaches=(*named, *[""] * unnamed)))
    return found


def _summed(code: str, term: Term, names: Mapping[str, str]) -> list[str]:
    """The bonuses ``term`` is summed with in one ``1 + (…)/100`` group of ``code``, named where ``names``
    names them, else ""; none where it is not read in such a group."""
    stacking = term_stacking(code)
    groups = {way.group for way in stacking.get(term, set())}
    kinds = {way.kind for way in stacking.get(term, set())}
    if kinds != {"percent group"} or len(groups) != 1:
        return []
    return [names.get(str(other), "") for other, ways in stacking.items()
            if other != term and any(way.group in groups for way in ways)]


def armory_reads(upgrades: Mapping[int, ArmoryUpgrade]) -> list[Mismatch]:
    """Every Armory upgrade, by its row, that the code reads only through the Spelunking shop's list.

    The upgrade has no written read of its own (:attr:`ArmoryUpgrade.read`), and code
    that reads the Armory reads the shop upgrade of the same index, past the shop's
    end (:attr:`ArmoryUpgrade.shop_read`). Each carries the index and the shop's length.
    """
    found: list[Mismatch] = []
    for at, one in upgrades.items():
        if one.read is not False or one.shop_read is None or at < one.shop_read:
            continue
        row = ("ArmoryUpgradeRepo", str(at), str(one.name), str(one.description), ())
        found.append(Mismatch(MISROUTED, *row, values=(at, one.shop_read)))
    return found


def claimed_multiplier(artifact: SailingArtifact) -> int:
    """The most any of the artifact's forms says it multiplies the main bonus by; 1 where none does."""
    said = [at for at, form in enumerate(FORMS, start=2)
            if str(getattr(artifact, f"{form}_bonus") or "").startswith(MULTIPLIES)]
    return max(said, default=1)


def capped(artifacts: Iterable[SailingArtifact]) -> list[Mismatch]:
    """Every artifact a rule caps below the most its forms' text multiplies the main bonus to."""
    return [
        Mismatch(CAPPED, "SailingArtifactRepo", str(one.name), str(one.name), str(one.bonus), (),
                 values=(float(one.main_cap),))
        for one in artifacts
        if one.main_cap is not None and float(one.qty_bonus) * claimed_multiplier(one) > float(one.main_cap)
    ]


def scaled(gods: Iterable[DivinityGod]) -> list[Mismatch]:
    """Every god whose blessing the game scales by a factor its text does not say."""
    return [
        Mismatch(SCALED, "DivinityGodRepo", str(one.name), str(one.name), str(one.blessing_bonus), (),
                 values=(float(one.blessing_per_level), float(one.blessing_scale_low), float(one.blessing_scale_high)))
        for one in gods
        if one.blessing_scale_low is not None and one.blessing_scale_high is not None
    ]


class CompanionEffect(Protocol):
    """A companion with what a rule applies with it owned and upgraded (multipliers), and its upgraded text."""

    @property
    def name(self) -> str: ...
    @property
    def bonus(self) -> float: ...
    @property
    def upgraded(self) -> float | None: ...
    @property
    def text_upgraded(self) -> str | None: ...
    @property
    def applied(self) -> float | None: ...
    @property
    def applied_upgraded(self) -> float | None: ...


def lost_on_upgrade(companion: CompanionEffect) -> list[Mismatch]:
    """The companion the arcade bonus rule applies owned but not upgraded: its code tests for the value before the
    upgrade, so the upgraded text promises what the code never gives."""
    text, upgraded = companion.text_upgraded, companion.upgraded
    if text is None or upgraded is None or companion.applied in (None, 1) or companion.applied_upgraded != 1:
        return []
    return [Mismatch(LOST, "CompanionRepo", companion.name, companion.name, text, (),
                     values=(float(companion.bonus), float(upgraded)))]


#: What a judged row can be.
KINDS = ("agrees", "shown")


@dataclass(frozen=True, slots=True)
class Judgement:
    """A person's verdict on one reported row, resting on its text."""

    repository: str
    key: str
    text: str
    kind: str
    why: str
    #: Where a ``shown`` row's note is drawn.
    page: str = ""

    def covers(self, found: Mismatch) -> bool:
        return (found.repository, found.key, found.text) == (self.repository, self.key, self.text)


def vault_mismatches(upgrades: Iterable[object], stats: Iterable[StatBonus]) -> list[list[Mismatch]]:
    """Each vault upgrade's mismatches (:func:`vault_reads`), in the vault's order, past those a person judged the
    text to agree with (``overrides/names/text_effect.toml``); none on a build without the reads."""
    listed = list(upgrades)
    found: list[list[Mismatch]] = [[] for _ in listed]
    vault = {at: one for at, one in enumerate(listed) if isinstance(one, VaultUpgrade)}
    agreed = [one for one in judgements() if one.kind == "agrees"]
    for one in vault_reads(vault, term_names(stats)):
        if not any(judged.covers(one) for judged in agreed):
            found[int(one.key)].append(one)
    return found


def judgements() -> list[Judgement]:
    """Every verdict the override file holds.

    Raises:
        ValueError: If an entry has an unknown kind, no reason, or is ``shown`` with no page.
    """
    found = []
    for one in load("text_effect").get("row", []):
        judged = Judgement(str(one["repository"]), str(one["key"]), str(one["text"]), str(one["kind"]),
                           str(one.get("why", "")), str(one.get("page", "")))
        if judged.kind not in KINDS or not judged.why or (judged.kind == "shown") != bool(judged.page):
            raise ValueError(f"text_effect: {judged.repository} {judged.key} needs a kind of {', '.join(KINDS)}, "
                             "a reason, and a page exactly when shown")
        found.append(judged)
    return found


@dataclass(frozen=True, slots=True)
class Review:
    """One build's reported rows, sorted by whether a person has judged them."""

    #: The rows no one has judged.
    open: list[Mismatch]
    judged: list[tuple[Mismatch, Judgement]]
    #: The verdicts that cover no reported row: the text changed, or the row agrees now.
    stale: list[Judgement]


def review(stats: Iterable[StatBonus], others: Iterable[Mismatch] = ()) -> Review:
    """:func:`mismatches`, and ``others`` (:func:`capped`, :func:`scaled`), with each row a verdict covers set apart."""
    found = mismatches(stats) + list(others)
    verdicts = judgements()
    judged = [(one, verdict) for one in found for verdict in verdicts if verdict.covers(one)]
    held = {id(verdict) for _, verdict in judged}
    covered = {id(one) for one, _ in judged}
    return Review([one for one in found if id(one) not in covered], judged,
                  [one for one in verdicts if id(one) not in held])
