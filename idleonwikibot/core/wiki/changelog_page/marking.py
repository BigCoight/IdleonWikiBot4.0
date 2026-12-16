"""Which changes the changelog marks, and which repositories it never publishes."""

from __future__ import annotations

import re
from dataclasses import dataclass
from functools import cache
from typing import Any

from idleonwikibot.core.wiki import changes
from idleonwikibot.repos._core import overrides, places
from idleonwikibot.repos._core.overrides import placeholder_names
from idleonwikibot.repos._core.registry import all_repositories

# ----------------------------------------------------------------------
# which repositories publish


@dataclass(frozen=True)
class Marking:
    """The readability rules."""

    readable: dict[str, dict[str, Any]]
    hidden: frozenset[str] = frozenset()
    hidden_patterns: tuple[re.Pattern[str], ...] = ()
    #: Texts the game ships where a value is still to come: whole (``desc``), or a
    #: phrase within one (``who knows``).
    sentinels: frozenset[str] = frozenset()
    sentinel_phrases: tuple[str, ...] = ()

    def sentinel(self, value: str) -> bool:
        """Whether a side is the game's placeholder rather than a value."""
        said = value.strip().lower()
        return (
            said in placeholder_names()
            or "filler" in said
            or said in self.sentinels
            or any(one in said for one in self.sentinel_phrases)
        )

    def name_rule(self, repository: str) -> object:
        """What a system's rows are called (its ``name`` rule), or ``None``."""
        return self.readable.get(repository, {}).get("name")

    def hides(self, repository: str, label: str) -> bool:
        """Whether a field is left off every row of a system."""
        return (
            label in self.hidden
            or label in self.readable.get(repository, {}).get("hide", ())
            or any(one.match(label) for one in self.hidden_patterns)
        )


@cache
def marking() -> Marking:
    """``changelog_systems.toml``, read once."""
    raw = overrides.load("changelog_systems")
    return Marking(
        readable={str(k): dict(v) for k, v in raw.get("readable", {}).items()},
        hidden=frozenset(raw.get("hide", {}).get("labels", [])),
        hidden_patterns=tuple(re.compile(one) for one in raw.get("hide", {}).get("patterns", [])),
        sentinels=frozenset(str(one).lower() for one in raw.get("placeholders", {}).get("texts", [])),
        sentinel_phrases=tuple(str(one).lower() for one in raw.get("placeholders", {}).get("phrases", [])),
    )


def never_published(repository: type) -> str:
    """Why a repository is never published whatever its mark, or ``""``."""
    name = repository.__name__
    if name.endswith("Facts"):
        return "a code fact"
    if ".server." in repository.__module__:
        return "server data"
    if "History" in name:
        return "a history"
    if name in changes.unpublished():
        return "excluded in changelog_pages.toml"
    return ""


def unmarked() -> list[str]:
    """Every repository the changelog cannot file: no place, or one
    ``places.toml`` does not list."""
    return places.faults(all_repositories())


@cache
def gameplay() -> frozenset[str]:
    """The repositories the changelog publishes: a gameplay place, and not
    excluded by :func:`never_published`."""
    return frozenset(
        one.__name__
        for one in all_repositories()
        if not never_published(one) and places.place_of(one).gameplay
    )
