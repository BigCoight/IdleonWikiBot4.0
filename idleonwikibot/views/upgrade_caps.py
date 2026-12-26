"""The caps the game puts on an upgrade's amount, solved back to the amount, and each upgrade system's doubler.

Each cap and how much of an upgrade it lets count are `BonusCapRepo`'s; the caps a branch puts on
one upgrade's own amount, and each system's doubler, are the ``bonus_caps`` code fact's.

A cap the upgrade's amount meets alone is kept only where the amount reaches it: at its
most (:func:`row_tops`, None where it grows without a top), or with its doubler
(:func:`doubling`), when it names the doubler. The other bonuses an expression reads share
its cap, which is kept whatever the upgrade's most: the game's rows are named, and what no
row names is counted.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from typing import NamedTuple

from idleonwikibot.core.logic.term_names import called_row
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models.overrides.wiki.hidden_caps import HiddenCapsFile
from idleonwikibot.models.plumbing.bonus_index.bonus_cap import BonusCap
from idleonwikibot.overrides.constants.world_7.jelly_operation import NO_LIMIT
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos.plumbing.bonus_index.bonus_cap_repo import BonusCapRepo
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.plumbing.rules.bonus_caps_facts import BonusCapsFacts
from idleonwikibot.repos.plumbing.rules.organic_labels_facts import OrganicLabelsFacts
from idleonwikibot.repos.world_5.gaming.gaming_palette.gaming_palette import GamingPalette
from idleonwikibot.repos.world_5.gaming.gaming_palette.gaming_palette_repo import (
    GamingPaletteRepo,
)
from idleonwikibot.repos.world_6.farming.exotic_market.exotic_market_upgrade_repo import (
    ExoticMarketUpgradeRepo,
)
from idleonwikibot.repos.world_7.jelly_operation.jelly_upgrade_repo import (
    JellyUpgradeRepo,
)
from idleonwikibot.repos.world_7.luminous_menagerie.doublable_upgrades_repo import (
    DoublableUpgradesRepo,
)
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_boost_repo import (
    MenagerieBoostRepo,
)
from idleonwikibot.repos.world_7.menagerie_doublers import doubler_name
from idleonwikibot.repos.world_7.minehead.minehead_upgrade_repo import MineheadUpgradeRepo
from idleonwikibot.repos.world_7.sushi_station.sushi_station_upgrade_repo import (
    SushiStationUpgradeRepo,
)
from idleonwikibot.views.upgrade_cap_parts import (
    Part,
    Repositories,
    capped_parts,
)

#: The branch answering an Exotic Market upgrade's amount, and a Palette colour's.
EXOTIC, PALETTE = ("FarmingStuffs", "ExoticBonusQTY"), ("GamingStatType", "PaletteBonus")

#: The upgrade systems whose rows hold a max level, by the branch answering an upgrade's amount.
LEVELLED: dict[tuple[str, str], type[MineheadUpgradeRepo | SushiStationUpgradeRepo | JellyUpgradeRepo]] = {
    ("Minehead", "UpgradeQTY"): MineheadUpgradeRepo,
    ("SushiStuff", "UpgradeQTY"): SushiStationUpgradeRepo,
    ("JellyOperation", "UpgradeQTY"): JellyUpgradeRepo,
}

#: Each system whose rows note their own caps (:func:`upgrade_caps`): its rows, and the repository the bonus index reads them from.
SOURCES: dict[tuple[str, str], tuple[type[AnyRepository], str]] = {
    EXOTIC: (ExoticMarketUpgradeRepo, ExoticMarketUpgradeRepo.__name__),
    PALETTE: (GamingPaletteRepo, GamingPalette.__name__),
    **{system: (repository, repository.__name__) for system, repository in LEVELLED.items()},
}
SYSTEMS = frozenset(name for _rows, name in SOURCES.values())

#: The block counting the doublers a player owns.
MENAGERIE = "MenagerieStuff"

#: The ``MenagerieStuff`` branch counting each system's doublers owned: its stat's name
#: (``stat_names.toml``) names the doubler, else the Menagerie boost it reads.
OWNED = {
    EXOTIC: "OrganicLabelOwned",
    PALETTE: "BlackStarsOwned",
    ("Minehead", "UpgradeQTY"): "MineheadDoublersOwned",
    ("SushiStuff", "UpgradeQTY"): "SushiDoublersOwned",
    ("JellyOperation", "UpgradeQTY"): "JellyOpDoublersOwned",
}

class Doubling(NamedTuple):
    """An upgrade system's doubler: its name in the game, and what it multiplies an amount by at most."""

    name: str
    times: float


@dataclass(frozen=True, slots=True)
class Cap:
    """One cap on an upgrade's amount: the amount it caps at, the doubler where only it reaches the cap,
    and the other bonuses counted toward it, by name and how many more."""

    cap: float
    doubled_by: str | None = None
    shared: tuple[str, ...] = ()
    others: int = 0
    #: The doubler, where the upgrade reaches the cap alone, so the doubler adds nothing past it.
    spends: str | None = None


@dataclass(frozen=True, slots=True)
class Caps:
    """Each upgrade's caps by its number, lowest first."""

    by_number: Mapping[int, tuple[Cap, ...]] = field(default_factory=dict[int, tuple[Cap, ...]])
    #: Each upgrade's capped places read with no other upgrade or bonus (:mod:`views.upgrade_cap_parts`).
    parts: Mapping[int, tuple[Part, ...]] = field(default_factory=dict[int, tuple[Part, ...]])
    #: Whether the build holds the caps: a build without them has no places to check its words against.
    read: bool = False

    def of(self, number: int) -> tuple[Cap, ...]:
        """The upgrade's caps; none where it has none."""
        return self.by_number.get(number, ())

    def parts_of(self, number: int) -> tuple[Part, ...] | None:
        """The upgrade's capped places; None where the build holds no caps to read them from."""
        return self.parts.get(number, ()) if self.read else None


def curve_top(curve: LevelCurve | None, most_level: float | None) -> float | None:
    """The most an upgrade's curve gives: ``x1`` for a decaying curve, its value at
    ``most_level`` otherwise; None where it grows without a top."""
    if curve is None:
        return None
    if curve.kind == "decay":
        return curve.x1
    return None if most_level is None else curve.at(most_level)


def row_tops(source: Repositories, block: str, key: str, no_limit: float) -> dict[int, float | None]:
    """Each upgrade's most by its number, from its row's curve and, where its rows hold one, its max
    level (one past ``no_limit`` is none)."""
    if (block, key) == EXOTIC:
        return {number: curve_top(one.bonus_curve, None)
                for number, one in enumerate(source.repo(ExoticMarketUpgradeRepo).as_list)}
    if (block, key) == PALETTE:
        return {number: curve_top(one.bonus_curve, None)
                for number, one in enumerate(source.repo(GamingPaletteRepo).as_list)}
    return {number: curve_top(one.bonus_curve, None if one.max_level > no_limit else float(one.max_level))
            for number, one in enumerate(source.repo(LEVELLED[(block, key)]).as_list)}


def doubling(source: Repositories, block: str, key: str, number: int) -> Doubling | None:
    """The doubler of the upgrade ``<block>("<key>", number)`` answers, or None where it has none or can hold none."""
    caps = source.repo(BonusCapsFacts)
    if (block, key) == EXOTIC:
        labels = source.repo(OrganicLabelsFacts).row()
        times = None if labels is None else labels.bonus
    else:
        record = caps.row()
        held = None if record is None else record.doublers.get(".".join((block, key)))
        times = None if held is None else held.times
    owned = OWNED.get((block, key))
    if times is None or owned is None or not source.repo(DoublableUpgradesRepo).takes(owned, number):
        return None
    stat = source.repo(StatBonusRepo).get(".".join((MENAGERIE, owned)))
    name = stat.name if stat is not None and stat.name else doubler_name(caps, source.repo(MenagerieBoostRepo), owned)
    return None if name is None else Doubling(name, times)


def doubled_most(most: float | None, doubled: Doubling | None) -> float | None:
    """The most an upgrade reaches with its doubler, where it has one."""
    return None if most is None else most * (1.0 if doubled is None else doubled.times)


def upgrade_caps(source: Repositories, block: str, key: str, tops: Mapping[int, float | None]) -> Caps:
    """Each upgrade's caps, for the system ``<block>("<key>", n)`` answers; ``tops`` holds each
    upgrade's most, undoubled (:func:`row_tops`; none where its most is not known)."""
    record = source.repo(BonusCapsFacts).row()
    if record is None:
        return Caps()
    found: dict[int, dict[Cap, None]] = {}
    left = {(one.repository, one.key) for one in override_file(HiddenCapsFile).left}

    def note(number: int, amount: float, shared: tuple[str, ...], others: int) -> None:
        top = None if shared or others else tops.get(number)
        doubled = doubling(source, block, key, number)
        if top is not None and (top <= amount if doubled is None else top * doubled.times < amount):
            return
        short = doubled is not None and top is not None and top < amount
        # Reached alone, a cap leaves the doubler nothing to add.
        spent = doubled is not None and top is not None and top >= amount
        held = Cap(amount, doubled.name if doubled is not None and short else None, shared, others,
                   doubled.name if doubled is not None and spent else None)
        found.setdefault(number, {})[held] = None

    def together(cap: BonusCap) -> float | None:
        """The share of ``cap`` the upgrades it counts fill at their most; None where another value is counted, or a most is not known."""
        filled = 0.0
        for bonus in cap.bonuses:
            call = called_row(bonus.grant.term)
            top = tops.get(call.number) if call is not None and (call.block, call.key) == (block, key) else None
            if call is None or top is None or bonus.counted is None:
                return None
            filled += (doubled_most(top, doubling(source, block, key, call.number)) or 0) / bonus.counted
        return None if cap.others else filled

    for cap in source.repo(BonusCapRepo).as_list:
        filled = together(cap)
        if filled is not None and filled <= 1:
            # Every upgrade it counts, at its most, counts whole: the cap takes nothing.
            continue
        for bonus in cap.bonuses:
            call = called_row(bonus.grant.term)
            if call is None or (call.block, call.key) != (block, key) or bonus.counted is None \
                    or (bonus.grant.repository, bonus.grant.key) in left:
                continue
            sharing: list[str] = [one.grant.name for one in cap.bonuses if one.grant.term != bonus.grant.term]
            note(call.number, bonus.counted, _once(sharing), len(cap.others))
    for own in record.own:
        if (own.block, own.key) == (block, key):
            note(own.number, own.cap, (), 0)
    return Caps({number: tuple(sorted(held, key=_by_cap)) for number, held in sorted(found.items())},
                capped_parts(source, block, key), read=True)


def _by_row[T](source: Repositories, read: Callable[[Caps, int], T]) -> dict[str, T]:
    """What ``read`` finds for each upgrade of every system of :data:`SOURCES`, by ``<repository>|<key>`` as the
    bonus index names a row; the upgrades it finds nothing for left out."""
    found: dict[str, T] = {}
    for system, (repository, name) in SOURCES.items():
        # The Palette's page counts every cap: a colour's most is its own at any Black Stars.
        tops = {} if system == PALETTE else row_tops(source, *system, NO_LIMIT)
        caps, rows = upgrade_caps(source, *system, tops), source.repo(repository)
        numbers = {id(row): number for number, row in enumerate(rows.as_list)}
        found |= {f"{name}|{key}": held for key, row in rows.items() if (held := read(caps, numbers[id(row)]))}
    return found


def system_caps(source: Repositories) -> dict[str, tuple[Cap, ...]]:
    """The caps of every system of :data:`SOURCES`, by row."""
    return _by_row(source, Caps.of)


def system_parts(source: Repositories) -> dict[str, tuple[Part, ...]]:
    """The capped places of every system of :data:`SOURCES`, by row."""
    return _by_row(source, lambda caps, number: caps.parts_of(number) or ())


def _once(names: list[str]) -> tuple[str, ...]:
    """``names``, each once, in order."""
    return tuple(name for at, name in enumerate(names) if name not in names[:at])


def _by_cap(one: Cap) -> float:
    return one.cap
