"""The environment a repository's rules run in: its build, the fresh-account profile, and the save
slots a page names.

A repository runs a rule with :meth:`facts._core.rules.GameRule.at` over :func:`environment`, and passes
only the page's inputs; nothing else is bound by hand (``context/decisions/rule-environment.md``).
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Protocol

from pydantic import BaseModel

from idleonwikibot.core.extract.facts import Fact
from idleonwikibot.core.logic.new_account import build_profile
from idleonwikibot.core.logic.rule_environment import (
    Build,
    Environment,
    GameValue,
    Path,
)
from idleonwikibot.facts.plumbing.rules.new_save_lists import (
    NEW_SAVE_LISTS,
    NewSaveListsRecord,
)
from idleonwikibot.facts.plumbing.rules.one_time_updates import ONE_TIME_UPDATES
from idleonwikibot.facts.plumbing.rules.rule_calls import RULE_CALLS
from idleonwikibot.facts.plumbing.rules.seeded_random import SEEDED_RANDOM
from idleonwikibot.models.plumbing.game_lists.game_list_records import GameAttributeRecord
from idleonwikibot.models.plumbing.server.server_documents import VARS, ServerReading
from idleonwikibot.repos._core.declared_sections import rows_of, value_of
from idleonwikibot.repos._core.overrides.saves import named_slot, save_verdicts
from idleonwikibot.repos._core.version import Version

#: The section holding each game attribute's value before a save loads.
GAME_ATTRIBUTES = "_gameattributes"

#: The save-container verdict for an attribute the game recomputes rather than saves.
CACHE = "cache"


class ReadsFacts(Protocol):
    """What the environment reads of a repository: its build, and the facts it reads."""

    @property
    def version(self) -> Version: ...

    def fact[M: BaseModel](self, fact: Fact[M]) -> M | None: ...


def environment(repository: ReadsFacts, slots: Mapping[str, int] | None = None) -> Environment:
    """``repository``'s build as a rule reads it, with each named save slot set (``{"Well opals bought": 3}``).

    Raises:
        KeyError: If a slot name is no single slot's.
    """
    version = repository.version
    updates = repository.fact(ONE_TIME_UPDATES)
    scenes = list(version.scene_names().values())
    build = Build(
        section=version.section_read_by_rules,
        scratch=frozenset(name for name, verdict in save_verdicts().items() if verdict.verdict == CACHE),
        profile={**starting_values(version), **new_save_lists(repository.fact(NEW_SAVE_LISTS)),
                 **build_profile(None if updates is None else updates.after_load, scenes)},
        rng=repository.fact(SEEDED_RANDOM),
        server=server_numbers(version),
    )
    called = repository.fact(RULE_CALLS)
    return Environment(build, calls={} if called is None else called.calls, slots=named_slots(slots or {}))


def server_numbers(version: Version) -> dict[str, GameValue]:
    """The server's numeric variables for ``version`` by name, as ``getServerVarLoad`` reads them; none
    where the build has no server pass."""
    if not version.has_section(VARS):
        return {}
    fields = value_of(version, ServerReading, VARS).fields
    return {name: value for name, value in fields.items() if isinstance(value, int | float) and not isinstance(value, bool)}


def starting_values(version: Version) -> dict[str, GameValue]:
    """Each game attribute's value before any save loads (``_gameattributes``), where it starts as a number, a text
    or a list of them that holds anything: a map, or an empty list a save fills, is left to the new-account
    table. None where the build has no attribute list."""
    if not version.has_section(GAME_ATTRIBUTES):
        return {}
    found: dict[str, GameValue] = {}
    for row in rows_of(version, GameAttributeRecord, GAME_ATTRIBUTES).values():
        starts = row.starts
        if isinstance(starts, list):
            plain: list[GameValue] = [one for one in starts if isinstance(one, (float, str))]
            if plain and len(plain) == len(starts):
                found[row.key] = plain
        elif isinstance(starts, (float, str)) and starts:
            found[row.key] = starts
    return found


def new_save_lists(record: NewSaveListsRecord | None) -> dict[str, GameValue]:
    """The save lists a new account is given on its first load (``new_save_lists``), by name."""
    return {} if record is None else {name: [list(row) for row in rows] for name, rows in record.lists.items()}


def named_slots(slots: Mapping[str, int]) -> dict[tuple[str, Path], GameValue]:
    """Save slots by the save indexes' names, as the environment takes them."""
    return {named_slot(name): value for name, value in slots.items()}
