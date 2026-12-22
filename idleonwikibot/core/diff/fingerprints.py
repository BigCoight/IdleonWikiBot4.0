"""What a stored comparison was made from, a repository at a time, so only what moved is compared again.

A stored change records two digests for each repository: of the code its rows are read with
(:func:`code_of`), and of its rows on both builds (:func:`rows_of`). The first is known without reading
either build, so it says which pairs are derived again at all; the second says which of a derived pair's
repositories are compared. A pair that recorded no digests stands until a repository is named.
"""

from __future__ import annotations

from collections.abc import Collection, Iterable, Mapping
from fnmatch import fnmatchcase

from idleonwikibot.core.diff.data import ExportDiff, Keyed, RepoDiff, diff_keyed
from idleonwikibot.core.store.code_reach import package_reach
from idleonwikibot.core.store.fingerprint import digest_json, digest_text
from idleonwikibot.repos._core.registry import all_repositories

#: The module that compares two builds' rows.
COMPARING = "idleonwikibot.core.diff.data"
#: The digest of a repository that is no more.
GONE = "gone"


def code_of(names: Iterable[str]) -> dict[str, str]:
    """The digest of the code each repository's rows are read and compared with, by class name.

    A repository another one reads is that one's own code, and not in this digest.
    """
    reach = package_reach()
    modules = {one.__name__: one.__module__ for one in all_repositories()}
    return {name: reach.digest(COMPARING, modules[name], recorded=True) if modules.get(name) in reach.files else GONE
            for name in sorted(set(names))}


def rows_of(old: Keyed, new: Keyed) -> dict[str, str]:
    """The digest of each repository's rows on both builds, by class name; both sides under today's names."""
    return {key.rpartition("/")[2]: digest_text(digest_json(old.get(key)), digest_json(new.get(key)))
            for key in sorted({*old, *new})}


def moved(recorded: Mapping[str, str], asked: Collection[str] = ()) -> frozenset[str]:
    """The repositories a stored change must be compared again for: those whose code moved since.

    Args:
        recorded: The code each repository was compared with, ``{}`` where the pair recorded none.
        asked: Names or patterns (``Gem*``); only those are looked at, and one the pair recorded nothing
            for has moved. With none, a pair that recorded nothing stands.
    """
    named = {one.__name__ for one in all_repositories()}
    looked = {one for one in named if any(fnmatchcase(one, pattern) for pattern in asked)} if asked else recorded.keys() & named
    now = code_of(looked)
    return frozenset(one for one in looked if recorded.get(one) != now[one])


def unknown(asked: Collection[str]) -> list[str]:
    """The names or patterns no repository answers to."""
    named = [one.__name__ for one in all_repositories()]
    return [pattern for pattern in asked if not any(fnmatchcase(one, pattern) for one in named)]


def compared(old: Keyed, new: Keyed, kept: ExportDiff, only: Collection[str]) -> ExportDiff:
    """A stored comparison with the repositories in ``only`` compared afresh and every other as it was."""
    fresh = diff_keyed(old, new, kept.old_version, kept.new_version, names=frozenset(only))
    return ExportDiff(kept.old_version, kept.new_version, sorted(
        [*(one for one in kept.repos if one.name not in only), *fresh.repos], key=_place,
    ))


def _place(repo: RepoDiff) -> tuple[str, str]:
    return repo.category, repo.name
