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
from idleonwikibot.core.logic.rule_environment import (
    Build,
    Environment,
    GameValue,
    Path,
    build_profile,
)
from idleonwikibot.facts.plumbing.rules.one_time_updates import ONE_TIME_UPDATES
from idleonwikibot.facts.plumbing.rules.rule_calls import RULE_CALLS
from idleonwikibot.repos._core.overrides.saves import named_slot, save_verdicts
from idleonwikibot.repos._core.version import Version

#: The build's scene list, as the extract writes it.
SCENES = "_scenes"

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
    scenes = [str(scene["name"]) for scene in version.section_records(SCENES)] if version.has_section(SCENES) else []
    build = Build(
        section=version.section_read_by_rules,
        scratch=frozenset(name for name, verdict in save_verdicts().items() if verdict.verdict == CACHE),
        profile=build_profile(None if updates is None else updates.after_load, scenes),
    )
    called = repository.fact(RULE_CALLS)
    return Environment(build, calls={} if called is None else called.calls, slots=named_slots(slots or {}))


def named_slots(slots: Mapping[str, int]) -> dict[tuple[str, Path], GameValue]:
    """Save slots by the save indexes' names, as the environment takes them."""
    return {named_slot(name): value for name, value in slots.items()}
