"""The caps the game puts on an upgrade's amount, solved back to the amount, and each upgrade system's doubler.

The ``upgrade_caps`` code fact holds every ``min(cap, expression)`` and ``max(cap,
expression)`` whose expression reads an upgrade's amount (``Minehead("UpgradeQTY", 3,
0)``), and the caps a branch puts on one upgrade's own amount. Each capped expression is
run in the build's environment (a fresh account: every other bonus at its new-account
value, every other upgrade at none) with the upgrade's amount set, and the amount at which
the cap is reached is found by halving: ``min`` caps where the expression first reaches
``cap``, ``max`` where it first falls to it. A random draw is set to 0, so a chance capped
at one draw caps where the chance is whole. An expression that is at its cap with no
amount, or never reaches it, caps nothing; one the environment cannot run is reported.

A cap the upgrade's amount meets alone is kept only where the amount reaches it: at its
most (:func:`row_tops`, None where it grows without a top), or with its doubler
(:func:`doubling`), when it names the doubler. The other bonuses an expression reads share
its cap, which is kept whatever the upgrade's most: they are named by the upgrade systems'
own rows and the bonus flow, and the rest are counted.
"""

from __future__ import annotations

import re
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from typing import NamedTuple, Protocol

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.logic.run_rule import RuleRefused, parsed_expression, term_name
from idleonwikibot.facts._core.rules import GameRule
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models.plumbing.rules.upgrade_caps import CappedCall, UpgradeCap
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.rule_runs import environment
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.plumbing.rules.organic_labels_facts import OrganicLabelsFacts
from idleonwikibot.repos.plumbing.rules.upgrade_caps_facts import UpgradeCapsFacts
from idleonwikibot.repos.world_5.gaming.gaming_palette.gaming_palette_repo import (
    GamingPaletteRepo,
)
from idleonwikibot.repos.world_6.farming.exotic_market.exotic_market_upgrade_repo import (
    ExoticMarketUpgradeRepo,
)
from idleonwikibot.repos.world_7.jelly_operation.jelly_upgrade_repo import (
    JellyUpgradeRepo,
)
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_boost_repo import (
    MenagerieBoostRepo,
)
from idleonwikibot.repos.world_7.menagerie_doublers import doubler_name
from idleonwikibot.repos.world_7.minehead.minehead_upgrade_repo import MineheadUpgradeRepo
from idleonwikibot.repos.world_7.sushi_station.sushi_station_upgrade_repo import (
    SushiStationUpgradeRepo,
)


class Repositories(Protocol):
    """What the caps read: one build's repositories (a subject's ``Source``)."""

    @property
    def version(self) -> Version: ...

    def repo[T: AnyRepository](self, repo_class: type[T]) -> T: ...


#: The branch answering an Exotic Market upgrade's amount, and a Palette colour's.
EXOTIC, PALETTE = ("FarmingStuffs", "ExoticBonusQTY"), ("GamingStatType", "PaletteBonus")

#: The upgrade systems whose rows hold a max level, by the branch answering an upgrade's amount.
LEVELLED: dict[tuple[str, str], type[MineheadUpgradeRepo | SushiStationUpgradeRepo | JellyUpgradeRepo]] = {
    ("Minehead", "UpgradeQTY"): MineheadUpgradeRepo,
    ("SushiStuff", "UpgradeQTY"): SushiStationUpgradeRepo,
    ("JellyOperation", "UpgradeQTY"): JellyUpgradeRepo,
}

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

#: ``Block('key', number, ...)``: a grant's term, as the bonus flow writes it.
TERM = re.compile(r"^(?P<block>\w+)\('(?P<key>[^']*)', (?P<number>\d+)")

#: The engine's draw, as a rule names it.
DRAW = "random.randomFloat()"

#: The largest amount a cap is looked for below.
LARGEST = bot_parameter(1e15, why="an amount past every upgrade's reach; a cap not met below it caps nothing")
#: The halvings that find the amount a cap is met at: past a float's own precision.
HALVINGS = bot_parameter(200, why="enough halvings to reach a float's precision from LARGEST")
#: What the amount looked at grows by until a cap is met, before the halving.
GROWTH = bot_parameter(10, why="a step that brackets the cap's amount in few runs")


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


@dataclass(frozen=True, slots=True)
class Caps:
    """Each upgrade's caps by its number, lowest first."""

    by_number: Mapping[int, tuple[Cap, ...]] = field(default_factory=dict[int, tuple[Cap, ...]])

    def of(self, number: int) -> tuple[Cap, ...]:
        """The upgrade's caps; none where it has none."""
        return self.by_number.get(number, ())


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


def doubling(source: Repositories, block: str, key: str) -> Doubling | None:
    """The doubler of the upgrades ``<block>("<key>", n)`` answers, or None where it has none."""
    caps = source.repo(UpgradeCapsFacts)
    if (block, key) == EXOTIC:
        labels = source.repo(OrganicLabelsFacts).row()
        times = None if labels is None else labels.bonus
    else:
        record = caps.row()
        held = None if record is None else record.doublers.get(".".join((block, key)))
        times = None if held is None else held.times
    owned = OWNED.get((block, key))
    if times is None or owned is None:
        return None
    stat = source.repo(StatBonusRepo).get(".".join((MENAGERIE, owned)))
    name = stat.name if stat is not None and stat.name else doubler_name(caps, source.repo(MenagerieBoostRepo), owned)
    return None if name is None else Doubling(name, times)


def doubled_most(most: float | None, doubled: Doubling | None) -> float | None:
    """The most an upgrade reaches with its doubler, where it has one."""
    return None if most is None else most * (1.0 if doubled is None else doubled.times)


def _term(expression: str, call: CappedCall) -> str:
    """The call's term name, as the rule runner names it in ``expression``."""
    _tree, node = parsed_expression(expression)
    lead = "".join((call.block, '("', call.key, '",', str(call.number)))
    for one in nodes.walk(node):
        name = term_name(one) if one.type == "call_expression" else None
        if name is not None and (name.startswith(lead + ",") or name == lead + ")"):
            return name
    raise RuleRefused("the capped expression makes no call " + lead + "...)")


def _solved(source: Repositories, cap: UpgradeCap, call: CappedCall) -> float | None:
    """The amount at which ``cap`` is reached, or None where it caps nothing."""
    # Every other upgrade it reads is at a new account's amount, none.
    others = {"other " + str(at): _term(cap.rule.expression, one) for at, one in enumerate(cap.calls) if one != call}
    rule = GameRule(name=call.block + "." + call.key + " cap", inputs=tuple(cap.rule.inputs), statements=(),
                    expression=cap.rule.expression,
                    page_inputs={"amount": _term(cap.rule.expression, call), "draw": DRAW, **others})
    held = environment(source.repo(UpgradeCapsFacts))
    zero = dict.fromkeys(others, 0)

    def capped(amount: float) -> bool:
        value = rule.at(held, amount=amount, draw=0, **zero)
        return value >= cap.cap if cap.bound == "min" else value <= cap.cap

    if capped(0):
        return None
    high = 1.0
    while not capped(high):
        high *= GROWTH
        if high > LARGEST:
            return None
    low = 0.0
    for _ in range(HALVINGS):
        middle = (low + high) / 2
        low, high = (low, middle) if capped(middle) else (middle, high)
    return high


def _namer(source: Repositories) -> Callable[[CappedCall], str | None]:
    """A call's name: its upgrade system's row, else the bonus flow's grant by its term."""
    granted: dict[tuple[str, str, int], str] = {}
    for stat in source.repo(StatBonusRepo).as_list:
        for grant in stat.grants:
            found = TERM.match(grant.term)
            if found:
                granted.setdefault((found["block"], found["key"], int(found["number"])), grant.name)
    names: dict[tuple[str, str], list[str]] = {
        EXOTIC: [str(one.name) for one in source.repo(ExoticMarketUpgradeRepo).as_list],
        PALETTE: [str(one.name) for one in source.repo(GamingPaletteRepo).as_list],
        **{system: [str(one.name) for one in source.repo(repository).as_list] for system, repository in LEVELLED.items()},
    }

    def named(call: CappedCall) -> str | None:
        if call.number is None:
            return None
        rows = names.get((call.block, call.key))
        if rows is not None:
            return rows[call.number] if 0 <= call.number < len(rows) else None
        return granted.get((call.block, call.key, call.number))

    return named


def upgrade_caps(source: Repositories, block: str, key: str, tops: Mapping[int, float | None]) -> Caps:
    """Each upgrade's caps, for the system ``<block>("<key>", n)`` answers; ``tops`` holds each
    upgrade's most, undoubled (:func:`row_tops`; none where its most is not known)."""
    record = source.repo(UpgradeCapsFacts).row()
    if record is None:
        return Caps()
    doubled = doubling(source, block, key)
    times = 1.0 if doubled is None else doubled.times
    named = _namer(source)
    found: dict[int, dict[Cap, None]] = {}

    def note(number: int, amount: float, shared: tuple[str, ...], others: int) -> None:
        top = None if shared or others else tops.get(number)
        if top is not None and top * times < amount:
            return
        short = doubled is not None and top is not None and top < amount
        held = Cap(amount, doubled.name if doubled is not None and short else None, shared, others)
        found.setdefault(number, {})[held] = None

    for cap in record.caps:
        for call in cap.calls:
            if (call.block, call.key) != (block, key) or call.number is None:
                continue
            try:
                amount = _solved(source, cap, call)
            except RuleRefused as error:
                source.version.problem("upgrade cap " + _term_text(call) + ": " + str(error))
                continue
            if amount is not None:
                sharing = [one for one in (*cap.calls, *cap.others) if one != call]
                names = [name for one in sharing if (name := named(one)) is not None]
                note(call.number, amount, _once(names), len(sharing) - len(names))
    for own in record.own:
        if (own.block, own.key) == (block, key):
            note(own.number, own.cap, (), 0)
    return Caps({number: tuple(sorted(held, key=_by_cap)) for number, held in sorted(found.items())})


def _once(names: list[str]) -> tuple[str, ...]:
    """``names``, each once, in order."""
    return tuple(name for at, name in enumerate(names) if name not in names[:at])


def _by_cap(one: Cap) -> float:
    return one.cap


def _term_text(call: CappedCall) -> str:
    return call.block + "('" + call.key + "', " + str(call.number) + ")"
