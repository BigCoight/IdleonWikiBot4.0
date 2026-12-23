"""A bonus's text held against the game's own numbers, on accounts from bare to full.

A case gives a bonus to an account and says which number to look at; the property
comes from the text alone (:mod:`core.bonuses.text_properties`). The accounts are
one real save with some of its systems emptied: none kept, a few drawn at random,
and all. Every number on them is one a player had. The breaking account that keeps
the fewest systems is the example.
"""

from __future__ import annotations

import json
import random
from collections.abc import Sequence
from dataclasses import dataclass, replace

from idleonwikibot.core.bonuses.text_properties import Kind, Property, property_of
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.harness.loaded import (
    VALUE,
    Account,
    Ask,
    Change,
    Loaded,
    LoadedGame,
)

#: The account-wide systems of a save that a drawn account keeps or empties.
SYSTEMS = ["Spelunk", "Research", "Sushi", "Bubba", "Summon", "Holes", "Arcane", "Grimoire", "Compass", "UpgVault", "FarmUpg", "FarmRank", "Ninja", "Sailing", "Gaming", "Breeding", "Lab", "StampLv", "ArcadeUpg", "Cards0", "CauldronInfo", "Meals", "Atoms", "AchieveReg", "SteamAchieve", "GemItemsPurchased", "Ribbon", "Tower", "Dream", "Rift", "Shrine", "PrayOwned", "Territory", "Divinity", "companions"]

#: The place of a percent sign on the player-info screen's line for a number printed as a percentage.
PERCENT = "%"


class NoFigure(Exception):
    """The game did not answer the figure a text shows."""


@dataclass(frozen=True, slots=True)
class Given:
    """What puts an account in one state: changes, companions held, buffs on."""

    changes: tuple[Change, ...] = ()
    companions: tuple[str, ...] = ()
    buffs: tuple[int, ...] = ()

    def to(self, account: Account, but: frozenset[str]) -> Account:
        """The account in this state; ``but`` are the companions the case decides about."""
        held = account.save["companions"]
        kept = [one for one in held if str(one).split(",")[0] not in but] if isinstance(held, list) else []
        given = account.but(*self.changes, companions=[*kept, *self.companions])
        return replace(given, buffs=account.buffs + self.buffs)


@dataclass(frozen=True, slots=True)
class Case:
    name: str
    #: The text with its figure, as the game shows it.
    text: str
    without: Given
    having: Given
    #: The numbers the text names, by question name.
    measured: tuple[str, ...]
    #: The question whose printed line ends in a percent sign when the number is itself a percentage.
    printed: str = ""
    #: Another bonus with the same words, in this one's place.
    peer: Given | None = None
    #: The question that answers the figure the game shows on this account, where
    #: other bonuses raise it; the text's own figure when empty.
    shown: str = ""
    #: The property, where no wording gives it. Written from the text, never from the code.
    states: Property | None = None
    #: Judge it only on the account that keeps no system: elsewhere the sum it joins holds others.
    bare_only: bool = False
    #: The last numbers the measured ones go into: told, not judged.
    last: tuple[str, ...] = ()


@dataclass(frozen=True, slots=True)
class Finding:
    """One case on one account: the two numbers, and what is wrong with them, empty where nothing is."""

    case: Case
    kept: tuple[str, ...]
    measured: str
    without: float
    having: float
    problem: str
    #: What the text states of the number, its figure filled in.
    stated: Property | None = None


def emptied(value: Json) -> Json:
    """A saved value with every number in it 0 and every name kept."""
    if isinstance(value, bool) or value is None or isinstance(value, str):
        return value
    if isinstance(value, list):
        return [emptied(one) for one in value]
    if isinstance(value, dict):
        return {key: one if key == "length" else emptied(one) for key, one in value.items()}
    return 0


def keeping(account: Account, kept: Sequence[str]) -> Account:
    """The account with every one of the systems emptied except these."""
    saved: dict[str, Json] = {}
    for entry in SYSTEMS:
        if entry in kept or entry not in account.save:
            continue
        held = account.save[entry]
        if entry == "companions":
            saved[entry] = []
        elif isinstance(held, str):
            saved[entry] = json.dumps(emptied(VALUE.validate_json(held)))
        else:
            saved[entry] = emptied(held)
    return account.but(**saved)


def draws(rng: random.Random, sizes: Sequence[int]) -> list[tuple[str, ...]]:
    """The systems each account keeps: none, a drawn few of each size, all."""
    return [(), *(tuple(sorted(rng.sample(SYSTEMS, size))) for size in sizes), tuple(SYSTEMS)]


def run(
    game: LoadedGame, account: Account, cases: Sequence[Case], asks: Sequence[Ask], kept: Sequence[tuple[str, ...]]
) -> tuple[list[Finding], list[str]]:
    """Every case on every account: what broke, smallest account first, and what could not be run."""
    found, failed = measure(game, account, cases, asks, kept)
    return [one for one in found if one.problem], failed


def measure(
    game: LoadedGame, account: Account, cases: Sequence[Case], asks: Sequence[Ask], kept: Sequence[tuple[str, ...]]
) -> tuple[list[Finding], list[str]]:
    """Every case on every account, right or wrong, smallest account first, and what could not be run."""
    decided = frozenset(
        one.split(",")[0] for case in cases for one in (*case.without.companions, *case.having.companions)
    )
    states: list[Given] = []
    for case in cases:
        for state in (case.without, case.having, case.peer):
            if state is not None and state not in states:
                states.append(state)
    found: list[Finding] = []
    failed: list[str] = []
    for systems in sorted(kept, key=len):
        base = keeping(account, systems)
        answers = dict(zip(states, game.ask([state.to(base, decided) for state in states], asks), strict=True))
        for case in cases:
            if case.bare_only and systems:
                continue
            before, after = answers[case.without], answers[case.having]
            for name in case.last:
                without, having = _number(before[name]), _number(after[name])
                if without is None or having is None:
                    failed.append(f"{case.name}, {len(systems)} systems, {name}: {_why(before[name], after[name])}")
                else:
                    found.append(Finding(case, systems, name, without, having, ""))
            for name in case.measured:
                without, having = _number(before[name]), _number(after[name])
                if without is None or having is None:
                    failed.append(f"{case.name}, {len(systems)} systems, {name}: {_why(before[name], after[name])}")
                    continue
                peer = _number(answers[case.peer][name]) if case.peer else None
                try:
                    stated = _stated(case, before, after)
                except NoFigure as reason:
                    failed.append(f"{case.name}, {len(systems)} systems, {name}: {reason}")
                    continue
                percent = _is_percent(after, case.printed)
                problem = stated.problem(without, having, peer=peer, printed_as_percent=percent)
                found.append(Finding(case, systems, name, without, having, problem, stated))
    return found, failed


def _stated(case: Case, before: dict[str, Loaded], after: dict[str, Loaded]) -> Property:
    found = case.states or property_of(case.text)
    if found is None:
        raise ValueError(f"no wording fits {case.text!r}")
    if not case.shown:
        return found
    # A figure the game keeps in a map is not there at all before the bonus is.
    others, figure = _number(before[case.shown]) or 0, _number(after[case.shown])
    if figure is None:
        raise NoFigure(f"the figure of {case.name}: {_why(before[case.shown], after[case.shown])}")
    # A figure may hold other bonuses' parts. One the case leaves as it is stands whole, and so does a multiplier.
    if figure != others and found.kind is not Kind.TIMES:
        figure -= others
    return Property(found.kind, figure)


def _number(answer: Loaded) -> float | None:
    # A question the game answers with yes or no counts as 1 or 0.
    if not answer.usable or not isinstance(answer.value, int | float):
        return None
    return float(answer.value)


def _why(*answers: Loaded) -> str:
    for one in answers:
        if _number(one) is None:
            return one.threw or ", ".join(one.absent) or f"answered {one.value!r}"
    return ""


def _is_percent(answers: dict[str, Loaded], name: str) -> bool:
    if not name:
        return False
    lines = answers[name].value
    return isinstance(lines, list) and bool(lines) and str(lines[-1]).endswith(PERCENT)
