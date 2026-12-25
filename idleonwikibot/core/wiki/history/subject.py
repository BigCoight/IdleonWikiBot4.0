"""A History article's own rules, declared beside its system's subjects.

A system needs none: its article draws every row filed under it. A :class:`HistorySubject` says where one
differs: rows drawn on another article, or no article at all. How a row reads is its repository's.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from typing import ClassVar

from idleonwikibot.core.remembered import remembered
from idleonwikibot.core.wiki.history.shapes import Entry, Page
from idleonwikibot.repos._core.row_paths import cased, filled

#: The kind of a system's article; an entity's is the namespace its key is in.
SYSTEM = "system"


@dataclass(frozen=True)
class Claim:
    """Rows of one repository drawn on articles of their own, not on their system's."""

    #: The article, a pattern filled from the row; ``""`` its key, cased.
    title: str = ""
    #: A field whose true value leaves a row on its system's article.
    unless: str = ""
    #: The article of a row whose key does not say it.
    titles: Mapping[str, str] = field(default_factory=dict[str, str])
    #: The start of the keys claimed; ``""`` every row.
    prefix: str = ""


class HistorySubject:
    """The rules of one family of articles."""

    #: What ``{{History|<kind>}}`` names; ``system`` for ``{{History}}``.
    kind: ClassVar[str] = SYSTEM
    #: The ``places.toml`` system it is about.
    system: ClassVar[str] = ""
    #: Whether the system has a History of its own.
    drawn: ClassVar[bool] = True
    #: The article the system is drawn on, where that is not the one of its name.
    article: ClassVar[str] = ""
    #: By repository, the rows drawn on this family's articles.
    claims: ClassVar[Mapping[str, Claim]] = {}
    #: Repositories keyed by this kind of entity whose rows are not about it.
    not_about: ClassVar[frozenset[str]] = frozenset()
    #: By repository, a list whose members are this kind's entities, by the name drawn: each one's article
    #: says when it left, and when it joined where that was after its own arrival.
    lists: ClassVar[Mapping[str, str]] = {}


@remembered
def history_subjects() -> tuple[type[HistorySubject], ...]:
    """Every History subject under the subjects package."""
    import idleonwikibot.subjects as package
    from idleonwikibot.core.wiki.subject import defined_in

    return tuple(defined_in(package, HistorySubject))


def claimed(repository: str, key: str, row: Entry) -> Page | None:
    """The article a claim draws a row on, or ``None`` where it is its system's."""
    for one in history_subjects():
        claim = one.claims.get(repository)
        if claim is None or not key.startswith(claim.prefix) or (claim.unless and row.get(claim.unless) is True):
            continue
        title = claim.titles.get(key) or (filled(claim.title, row, 0) if claim.title else cased(key))
        return one.kind, title
    return None


@remembered
def not_about() -> frozenset[str]:
    """Repositories keyed by an entity whose rows are not about it."""
    return frozenset(repo for one in history_subjects() for repo in one.not_about)


@remembered
def listings() -> Mapping[str, tuple[str, str]]:
    """Each list's kind of member and its name, by repository."""
    return {repo: (one.kind, name) for one in history_subjects() for repo, name in one.lists.items()}


@remembered
def undrawn_systems() -> frozenset[str]:
    """Systems with no History of their own."""
    return frozenset(one.system for one in history_subjects() if not one.drawn)


def article_of(system: str) -> str:
    """The article a system's History is drawn on."""
    return next((one.article for one in history_subjects() if one.system == system and one.article), system)
