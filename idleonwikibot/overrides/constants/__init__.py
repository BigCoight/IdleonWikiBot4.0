"""Values the bot keeps by hand, each declared once with its kind and why.

A value the game holds is read: a section, a shape over the game's code, a rule through
``run_rule``. Where it cannot be, it is declared with one of the calls below, which return the
value unchanged, so code imports it by name and uses it as the number it is:

- a **game claim** lives in its place's file here (``overrides/constants/<area>/<system>.py``),
  with the :class:`Check` that refuses a build contradicting it;
- a **section column** is a field position in a row of a shipped section, declared where it is
  read; a changed row width is listed on every update (``update_day.width_changes``);
- a **bot parameter** (a bound, step or probe of the bot's own search) and a **wiki choice** (a
  value the game has no word on, which the wiki picked) are declared in the module that uses them;
- **pending** is a game value not yet read or ruled. The count only shrinks.

``core/tools/checks/constants_scan.py`` reads these declarations from the source and fails a
typed number anywhere in the package that is not one of them.
"""

from __future__ import annotations

from enum import StrEnum


class Check(StrEnum):
    """What refuses a build contradicting a game claim, on every update."""

    #: The repository that reads the value records a problem when a build does not hold it.
    REPOSITORY = "repository"
    #: ``override_claims.sentinel_claims``: the named repository field holds nothing at or past
    #: the value but the recorded sentinels.
    SENTINEL = "sentinel"


def game_claim[T](value: T, *, check: Check, why: str, repo: str = "", field: str = "",
                  sentinels: tuple[float, ...] = ()) -> T:
    """A value the build holds and no read reaches yet; ``check`` refuses a build contradicting it.

    With :attr:`Check.SENTINEL`, ``repo`` (``module:Class``), ``field`` and ``sentinels`` name the
    field whose values at or past ``value`` must all be one of ``sentinels``.
    """
    return value


def section_column[T](value: T) -> T:
    """A field position within a row of a shipped section, or several."""
    return value


def bot_parameter[T](value: T, *, why: str) -> T:
    """A bound, step or probe of the bot's own search, not a value of the game."""
    return value


#: A value the game has no word on, which the wiki picked. Declared as a bot parameter is; the
#: guard tells the two apart by the call's name.
wiki_choice = bot_parameter


def pending[T](value: T, *, why: str = "") -> T:
    """A game value still to be read or ruled."""
    return value


#: The declaring calls, by name, and the kind each declares.
KINDS = {
    "game_claim": "game-claim",
    "section_column": "column",
    "bot_parameter": "bot-parameter",
    "wiki_choice": "wiki-choice",
    "pending": "pending",
}
