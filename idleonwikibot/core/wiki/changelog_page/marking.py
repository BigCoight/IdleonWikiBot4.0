"""Which changes the changelog marks, and which repositories it never publishes."""

from __future__ import annotations

import re
from collections.abc import Mapping
from dataclasses import dataclass
from functools import cache
from typing import Any

from idleonwikibot.core.wiki import changes
from idleonwikibot.models.overrides.layout.changelog_systems import ChangelogSystemsFile
from idleonwikibot.repos._core import overrides, places
from idleonwikibot.repos._core.combined_captures import (
    holding_repositories,
    source_names,
)
from idleonwikibot.repos._core.overrides import placeholder_names
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.registry import all_repositories

# ----------------------------------------------------------------------
# which repositories publish


#: The number a list entry's label ends in.
_LIST_ENTRY = re.compile(r" \d+$")

#: A filler's text, with the numbers some carry before it (``1 0 filler``).
_FILLER = re.compile(r"[\d ]*filler")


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
    #: The game's texts for an empty one, said by neither side.
    empties: frozenset[str] = frozenset()

    def empty(self, value: str) -> bool:
        """Whether a side is the game's text for nothing, a filler among them."""
        said = value.strip().lower()
        return said in self.empties or _FILLER.fullmatch(said) is not None

    def sentinel(self, value: str) -> bool:
        """Whether a side is the game's placeholder rather than a value."""
        said = value.strip().lower()
        return (
            said in placeholder_names()
            or "filler" in said
            or said in self.sentinels
            or said in self.empties
            or any(one in said for one in self.sentinel_phrases)
        )

    def monster(self, repository: str, label: str) -> bool:
        """Whether a field names a monster by its id."""
        entry = override_file(ChangelogSystemsFile).readable.get(repository)
        return entry is not None and _LIST_ENTRY.sub("", label) in entry.monsters

    def spelled(self, repository: str, label: str) -> bool:
        """Whether a field's value is an identifier to write as words (``PctSTR``)."""
        entry = override_file(ChangelogSystemsFile).readable.get(repository)
        return entry is not None and _LIST_ENTRY.sub("", label) in entry.spelled

    def from_zero(self, repository: str, label: str) -> bool:
        """Whether a field's number counts from 0 where a player counts from 1 (a world, a floor)."""
        entry = override_file(ChangelogSystemsFile).readable.get(repository)
        return entry is not None and label in entry.from_zero

    def said_by(self, repository: str) -> tuple[str, ...]:
        """The repositories whose tables say this one's rows again."""
        entry = override_file(ChangelogSystemsFile).readable.get(repository)
        return () if entry is None else tuple(entry.said_by)

    def name_rule(self, repository: str) -> object:
        """What a system's rows are called (its ``name`` rule), or ``None``."""
        return self.readable.get(repository, {}).get("name")

    def title_of(self, repository: str) -> str:
        """What a system's table is called (its ``title`` rule), or ``""``."""
        rules = override_file(ChangelogSystemsFile).readable.get(repository)
        return rules.title if rules else ""

    def hides(self, repository: str, label: str) -> bool:
        """Whether a field is left off every row of a system, each entry of a
        hidden list (``States 2``) with it."""
        entry = override_file(ChangelogSystemsFile).readable.get(repository)
        system = entry.hide if entry is not None else []
        return (
            label in self.hidden
            or label in system
            or _LIST_ENTRY.sub("", label) in system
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
        empties=frozenset(str(one).lower() for one in override_file(ChangelogSystemsFile).placeholders.empty),
        sentinel_phrases=tuple(str(one).lower() for one in raw.get("placeholders", {}).get("phrases", [])),
    )


#: Why a source repository is never published.
JOINED = "said by the repository that joins it"


def never_published(repository: type) -> str:
    """Why a repository is never published whatever its mark, or ``""``."""
    name = repository.__name__
    if name.endswith("Facts"):
        return "a code fact"
    if ".server." in repository.__module__:
        return "server data"
    if "History" in name:
        return "a history"
    if name in source_names():
        return JOINED
    if name in changes.unpublished():
        return "excluded in changelog_pages.toml"
    return ""


def unmarked() -> list[str]:
    """Every repository the changelog cannot file: no place, or one
    ``places.toml`` does not list."""
    return places.faults(all_repositories())


def published_in(holding: Mapping[str, int]) -> frozenset[str]:
    """The repositories a comparison of two builds publishes, given those it holds with their row counts.

    A source is left to the repository that joins it (:func:`gameplay`). A pair compared before that one
    was written holds the source alone, and the source is then what a reader has.
    """
    alone = _sources_alone(frozenset(name for name, count in holding.items() if count))
    return gameplay() | alone


@cache
def _sources_alone(holding: frozenset[str]) -> frozenset[str]:
    holders: dict[str, set[str]] = {}
    for repo in holding_repositories():
        for source in repo.sources():
            holders.setdefault(source.__name__, set()).add(repo.__name__)
    excluded = overrides.unpublished_repositories()
    return frozenset(
        one.__name__ for one in all_repositories()
        if (name := one.__name__) in holding and name in holders and not holders[name] & holding
        and name not in excluded and never_published(one) == JOINED and places.place_of(one).gameplay
    )


@cache
def gameplay() -> frozenset[str]:
    """The repositories the changelog publishes: a gameplay place, and not
    excluded by :func:`never_published`."""
    return frozenset(
        one.__name__
        for one in all_repositories()
        if not never_published(one) and places.place_of(one).gameplay
    )
