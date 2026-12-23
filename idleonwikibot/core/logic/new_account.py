"""What a fresh account holds, for a save read no caller binds.

A rule the game runs reads the player's save -- ``Spelunk[52]``, the upgrades a
player has doubled, or ``MenagerieStuff("UnlockOwned", ...)`` -- and a table the
bot draws from it holds what a new account would see. **One table, keyed by
term name** (:func:`core.logic.term_names.term_name`), says what that is:

- a save attribute is a zero grid, or an empty list where the game pushes onto it;
- a logic block (``<Block>(...)``) answers 0 to every call.

The evaluator falls back to this table for a game-attribute read or a block call
nothing binds, and records each term it filled (:func:`recording`): the
repository that ran the rule reports it, and the update-day checklist lists it.
A save read the table does not hold is refused under its own name. A caller
that means a new account binds the terms it reads explicitly, with
:func:`bindings`, and nothing is recorded.
"""

from __future__ import annotations

import copy
from collections.abc import Iterator, Sequence
from contextlib import contextmanager
from contextvars import ContextVar

from idleonwikibot.core.extract.evaluated import Evaluated

#: The side of a save grid a fresh account holds zeros in.
GRID = 64


def _zero(*_: Evaluated) -> int:
    return 0


def _grid() -> list[list[int]]:
    return [[0] * GRID for _ in range(GRID)]


#: A fresh account's value for each save read, by term name.
NEW_ACCOUNT: dict[str, Evaluated] = {
    "Spelunk": _grid(),
    "Sushi": _grid(),
    # The upgrades a player has put a Menagerie doubler on: none yet.
    "Spelunk[51]": [],
    "Spelunk[52]": [],
    "Spelunk[53]": [],
    "OptionsListAccount": [0] * 1000,
    "MenagerieStuff(...)": _zero,
    # A fresh account owns no companion.
    "Companions(...)": _zero,
    # A fresh account holds no stamp, so no stamp bonus of any type.
    "StampBonusOfTypeX(...)": _zero,
    "GamingStatType(...)": _zero,
    "Dreamstuff(...)": _zero,
    "Ninja(...)": _zero,
    "RunCodeOfTypeXforThingY(...)": _zero,
}


def value(term: str) -> tuple[bool, Evaluated]:
    """Whether the table holds ``term``, and a fresh copy of its value."""
    if term not in NEW_ACCOUNT:
        return False, None
    held = NEW_ACCOUNT[term]
    return True, held if callable(held) else copy.deepcopy(held)


def bindings(*terms: str) -> dict[str, Evaluated]:
    """``terms`` bound at a new account's value, for a caller that means one.

    Raises:
        KeyError: If the table does not hold one of them.
    """
    missing = [term for term in terms if term not in NEW_ACCOUNT]
    if missing:
        raise KeyError(f"no new-account value for {', '.join(missing)}")
    return {term: value(term)[1] for term in terms}


#: The open recordings, innermost last, each with whether it stops the ones outside it.
_RECORDINGS: ContextVar[tuple[tuple[list[str], bool], ...]] = ContextVar("new_account_recordings", default=())


@contextmanager
def recording(boundary: bool = False) -> Iterator[list[str]]:
    """Collect every term filled from the table while the block runs, in order, once each.

    Args:
        boundary: Whether the recordings outside this one stop seeing the fills
            inside it. A repository's build is one, so a dependency's reads are
            its own.
    """
    filled: list[str] = []
    token = _RECORDINGS.set((*_RECORDINGS.get(), (filled, boundary)))
    try:
        yield filled
    finally:
        _RECORDINGS.reset(token)


def note_filled(term: str) -> None:
    """Record that ``term`` was read at a new account's value."""
    for filled, boundary in reversed(_RECORDINGS.get()):
        if term not in filled:
            filled.append(term)
        if boundary:
            return


#: How every new-account read's problem line ends, which the checklist lists by.
NEW_ACCOUNT_READ = "as a new account's value"


def filled_problem(repository: str, term: str) -> str:
    """The problem line a repository reports for a term filled from the table."""
    return f"{repository}: read {term} {NEW_ACCOUNT_READ}"


#: The attribute the one-time save updates count in; a load runs every update.
AFTER_LOAD = "DoOnceREAL"

#: The engine's current scene as a rule names it; what a tutorial scene's name holds (the profile has done it).
SCENE, TUTORIAL = "engine.getCurrentSceneName()", "Tutorial"


def build_profile(after_load: float | None, scenes: Sequence[str]) -> dict[str, Evaluated]:
    """The fresh-account values a build holds: ``DoOnceREAL`` once a load has run every one-time
    update (the ``one_time_updates`` fact), and the build's first scene outside the tutorial."""
    profile: dict[str, Evaluated] = {} if after_load is None else {AFTER_LOAD: after_load}
    played = [scene for scene in scenes if TUTORIAL not in scene]
    if played:
        profile[SCENE] = played[0]
    return profile
