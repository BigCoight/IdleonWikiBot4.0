"""Where the repositories describe the same thing twice.

They do not describe as many things as there are of them. Three hold the same
2,461 items under three names and two hold the same 409 enemies, and a reader
looking one up has to know which file to open and join the rest by hand. This
sweeps every pair of repositories, says what they have in common, and sorts each
pair into one of four kinds so that the handful worth merging can be told from
the hundreds that are not.

**The sweep runs twice, and the second pass is the one that matters.** The first
compares *keys*, and a key comparison cannot see two repositories that describe
the same things and key them differently: the talent list keys by position and
the attack moves key by the move's name, 92 of the 93 moves are a talent, and
the two share not one key. On keys alone that family reads as unrelated -- and it
was, in the first version of this report. The second pass compares every name a
row goes by, and its findings are kept in a section of their own because a
shared name is a weaker claim than a shared key: a repository can name a thing it
merely refers to, which is what the art catalogue does to most of the game.

**The sort turns on one distinction, and getting it wrong is the failure this
report exists to prevent.** A key that is a *name the game gives the thing* --
``Copper_Ore``, ``Bandit_Bob`` -- is evidence: two repositories holding a row
under that key hold a row about one subject. A key that is a *position* --
``0``, ``1``, ``2`` -- is not evidence of anything. Two lists of the same length
share every key without sharing a subject, which is why most of the pairs above
the threshold mean nothing: they are one range of positions inside a longer one.

**A third pass reads the rows themselves**, because the commonest relationship
of all is invisible to both of the others: one repository's rows are already a
*field* of another's. `AnvilRecipeRepo`'s 410 rows are `ItemRepo.recipe`; `CardRepo`'s
273 are `SpecificItemRepo.cardData`. On keys those pairs read as subsets, and a
subset says *cross-reference, do not join* -- exactly backwards, because the join
is done and the parent is already there.

The five kinds:

``same identity``
    The two hold rows about one set of subjects. A merge candidate, and the only
    kind that is one.
``already embedded``
    The larger already carries the smaller's rows whole. Nothing to build. What
    is still worth knowing is how many of the smaller's rows the larger does not
    reach, because that is what a reader going only to the larger would lose.
``subset``
    The smaller's subjects are a selection of the larger's, so it is a view of
    it. Worth a cross-reference and not a merge: `AnvilRecipeRepo` holds the items
    that are crafted, and folding it into the item table would give every other
    item an empty recipe.
``shared input, different subject``
    The two read a section in common and key it differently. A common section
    says almost nothing about a common subject, and the report measures how
    little rather than asserting it.
``coincidence``
    Positional keys, nothing else. Named rather than dropped, so that the next
    person to notice that two seven-row tables have identical keys can see it
    has already been looked at.

A positional pair that really is one subject is written down by hand in
``overrides/names/repo_identity.toml`` with its evidence, because nothing here
can derive it: the evidence is a rule in the game's code or an offset sweep, and
neither is a property of the key sets this module compares.
"""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path
from typing import Any

from idleonwikibot import paths
from idleonwikibot.core.tools.reports.repo_overlap_kinds import (
    EMBEDDED_THRESHOLD,
    THRESHOLD,
    Embedded,
    Kind,
    Overlap,
    SharedSection,
    positional,
)
from idleonwikibot.core.tools.reports.repo_overlap_report import render
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.overrides import shared_identities
from idleonwikibot.repos._core.registry import all_repositories
from idleonwikibot.repos._core.version import Version

#: Where the report is written.
REPORT = paths.REPORTS_ROOT / "repo-overlap.md"


#: Fields whose value names the row's subject rather than describing it. A
#: repository keyed by position may still say what each row *is* in one of
#: these, and that is the only way a pair keyed differently can be seen at all.
ID_FIELDS = ("internal_name", "display_name", "name", "pet_id")


def keys_by_repository(version: Version) -> dict[str, set[str]]:
    """The keyed view of every repository this version can build.

    A repository whose sections are absent is left out rather than reported as
    empty: an overlap of nothing with nothing is not a finding, and on an old
    capture it would be most of the report.
    """
    loader = Loader.for_version(version)
    found: dict[str, set[str]] = {}
    for repo_cls in all_repositories():
        if not repo_cls(version).sections_present():
            continue
        repo: AnyRepository = loader.get(repo_cls)
        found[repo_cls.__name__] = set(repo.by_key)
    return found


def named(value: object) -> str:
    """One identifying value, normalised, or empty where it identifies nothing.

    Case and underscores are levelled because the game spells one name three
    ways across its tables -- ``FIST_OF_RAGE`` in the talent list and
    ``FIST OF RAGE`` where the moves are keyed. **A number is refused**, which is
    the same rule the key comparison follows and for the same reason: a
    positional value shared by two repositories says nothing at all.
    """
    text = str(value).strip()
    if not text or text.lstrip("-").replace(".", "", 1).isdigit():
        return ""
    return text.upper().replace("_", " ")


def identities_by_repository(version: Version) -> dict[str, set[str]]:
    """Every name each repository's rows go by, key or field.

    **This is what a key comparison cannot see.** Two repositories about the same
    subjects keyed differently -- one by a talent's position, the other by the
    talent's name -- share not one key while sharing every subject, and a sweep
    that compares keys alone reports them as unrelated. Adding the fields that
    *name* a row finds those pairs.

    A name is a weaker claim than a key: a repository can name a thing it merely
    refers to, which is why the report separates a pair found this way from one
    found on keys rather than merging the two counts.
    """
    loader = Loader.for_version(version)
    found: dict[str, set[str]] = {}
    for repo_cls in all_repositories():
        if not repo_cls(version).sections_present():
            continue
        repo: AnyRepository = loader.get(repo_cls)
        got = {one for one in (named(key) for key in repo.by_key) if one}
        for row in repo.as_list:
            for field in ID_FIELDS:
                one = named(getattr(row, field, "") or "")
                if one:
                    got.add(one)
        found[repo_cls.__name__] = got
    return found




def embedded_repositories(version: Version) -> list[Embedded]:
    """Repositories whose rows are already carried whole by another's field.

    **A shape neither key nor name comparison can see, and the one most easily
    mislabelled.** `AnvilRecipeRepo`'s 410 rows are `ItemRepo.recipe`; `CardRepo`'s
    273 are `SpecificItemRepo.cardData`. On keys the pair reads as a subset,
    which says *cross-reference, do not join* -- when in fact the join is done
    and the parent already exists.

    Compared as whole serialised rows rather than field by field. A field
    carrying most of another row is a different and much weaker claim than one
    carrying all of it, and only the second means the parent is really there.

    :attr:`Embedded.unreached` is what decides the pair. Zero means a reader can
    go to the host alone; anything else means going there loses exactly that
    many rows, which is why `ActiveTalentRepo` is published in its own right
    even though `TalentRepo` carries 92 of its 93.
    """
    loader = Loader.for_version(version)
    rows: dict[str, list[dict[str, Any]]] = {}
    for repo_cls in all_repositories():
        if not repo_cls(version).sections_present():
            continue
        repo: AnyRepository = loader.get(repo_cls)
        rows[repo_cls.__name__] = [
            one.model_dump(by_alias=True, mode="json") for one in repo.as_list
        ]

    whole = {
        name: {_blob(one) for one in these} for name, these in rows.items()
    }
    found: list[Embedded] = []
    for host, these in sorted(rows.items()):
        carried: dict[str, list[str]] = {}
        for row in these:
            for field, value in row.items():
                if isinstance(value, dict):
                    carried.setdefault(field, []).append(_blob(value))
        for field, values in sorted(carried.items()):
            for guest, theirs in whole.items():
                if guest == host or not values:
                    continue
                hits = sum(1 for one in values if one in theirs)
                if hits / len(values) >= EMBEDDED_THRESHOLD:
                    found.append(
                        Embedded(host, field, guest, len(set(values) & theirs), len(theirs))
                    )
    return sorted(found, key=lambda one: (-one.carried, one.host, one.field))


def _blob(row: dict[str, Any]) -> str:
    """One row as a comparable string, key order levelled."""
    return json.dumps(row, sort_keys=True)


def sections_by_repository() -> dict[str, set[str]]:
    """The sections each repository declares by name.

    Prefix-discovered sections are left out. Two repositories reading the same
    prefix read the same modules by construction, and counting that as a shared
    input would file the item table's own halves under a heading meant for
    tables that merely sit beside each other.
    """
    return {repo.__name__: set(repo.sections) for repo in all_repositories()}


def classify(
    small: str,
    large: str,
    keys: dict[str, set[str]],
    sections: dict[str, set[str]],
    embedded: frozenset[frozenset[str]] = frozenset(),
) -> tuple[Kind, str]:
    """Which of the four kinds a pair is, and what its shared key stands for.

    The order the tests run in is the argument. Identical key sets under *names*
    are one identity and need nothing else. Identical key sets under *positions*
    are a coincidence unless somebody has written down why they are not.
    Everything else with named keys is a subset; everything else is judged on
    whether the two read a section in common.

    ``embedded`` comes from a different measurement altogether -- reading the
    built rows rather than their keys -- and is tested first, because a pair it
    names would otherwise be filed as a subset and read as *do not join*.
    """
    if frozenset({small, large}) in embedded:
        # Tested before anything else. On keys alone this reads as a subset,
        # which says cross-reference and do not join -- the opposite of the
        # truth, which is that one file is already inside the other.
        return Kind.EMBEDDED, ""
    named = not positional(keys[small]) and not positional(keys[large])
    if keys[small] == keys[large] and named:
        return Kind.IDENTITY, ""
    established = shared_identities().get(frozenset({small, large}))
    if established is not None:
        return Kind.IDENTITY, established[0]
    if named:
        return Kind.SUBSET, ""
    if sections[small] & sections[large]:
        return Kind.SHARED_INPUT, ""
    return Kind.COINCIDENCE, ""


def gather(
    version: Version,
) -> tuple[
    list[Overlap], list[Overlap], list[Embedded], list[SharedSection], dict[str, set[str]]
]:
    """Every overlapping pair, every shared section, and every repository's keys.

    Returns:
        The pairs at or above :data:`THRESHOLD` sorted by kind then size; the
        pairs that share their subjects by name and not by key; the sections
        more than one repository reads; and the keyed view of every repository
        compared -- which the report needs in full, so that a repository
        overlapping nothing can be told from one never reached.
    """
    keys = keys_by_repository(version)
    identities = identities_by_repository(version)
    carried = embedded_repositories(version)
    inside = frozenset(frozenset({one.host, one.guest}) for one in carried)
    sections = sections_by_repository()
    found: list[Overlap] = []
    for one, two in itertools.combinations(sorted(keys), 2):
        shared = keys[one] & keys[two]
        if not shared:
            continue
        small, large = sorted((one, two), key=lambda name: len(keys[name]))
        if len(shared) / len(keys[small]) < THRESHOLD:
            continue
        kind, subject = classify(small, large, keys, sections, inside)
        found.append(
            Overlap(
                smaller=small,
                larger=large,
                smaller_rows=len(keys[small]),
                larger_rows=len(keys[large]),
                shared=len(shared),
                kind=kind,
                subject=subject,
            )
        )
    order = list(Kind)
    found.sort(key=lambda one: (order.index(one.kind), -one.shared, one.smaller))
    return (
        found,
        by_name_only(keys, identities),
        carried,
        shared_sections(keys, sections),
        keys,
    )


def by_name_only(
    keys: dict[str, set[str]], identities: dict[str, set[str]]
) -> list[Overlap]:
    """Pairs that share their subjects by name and do not share keys.

    The pairs a key comparison is blind to, and where every family this report
    exists to find actually is. Sorted largest first.

    A pair already visible on keys is left out: it is in one of the four kinds
    above, and repeating it here would make the same finding look like two.
    """
    found: list[Overlap] = []
    for one, two in itertools.combinations(sorted(identities), 2):
        shared = identities[one] & identities[two]
        if not shared:
            continue
        small, large = sorted((one, two), key=lambda name: len(identities[name]))
        if len(shared) / len(identities[small]) < THRESHOLD:
            continue
        by_key = keys[one] & keys[two]
        seen = len(by_key) / min(len(keys[one]), len(keys[two]) or 1)
        if keys[one] and keys[two] and seen >= THRESHOLD:
            continue
        found.append(
            Overlap(
                smaller=small,
                larger=large,
                smaller_rows=len(identities[small]),
                larger_rows=len(identities[large]),
                shared=len(shared),
                kind=Kind.IDENTITY,
            )
        )
    return sorted(found, key=lambda one: -one.shared)


def shared_sections(
    keys: dict[str, set[str]], sections: dict[str, set[str]]
) -> list[SharedSection]:
    """Sections more than one repository reads, with the keys they have in common."""
    readers: dict[str, list[str]] = {}
    for repo, declared in sections.items():
        if repo not in keys:
            continue
        for section in declared:
            readers.setdefault(section, []).append(repo)
    found: list[SharedSection] = []
    for section, who in sorted(readers.items()):
        if len(who) < 2:
            continue
        common = set.intersection(*(keys[one] for one in sorted(who)))
        found.append(SharedSection(section, tuple(sorted(who)), len(common)))
    return sorted(found, key=lambda one: (-len(one.repositories), one.section))


# ----------------------------------------------------------------------
# The document. One function per heading, and `render` is the page's order.
# ----------------------------------------------------------------------


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default="1.20d")
    parser.add_argument("--sections-root", type=Path, default=paths.SECTIONS_ROOT)
    parser.add_argument("--out", type=Path, default=REPORT)
    args = parser.parse_args(argv)

    version = Version(args.version, args.sections_root)
    found, by_name, carried, shared, keys = gather(version)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(
        render(args.version, found, by_name, carried, shared, keys),
        encoding="utf-8",
    )

    for kind in Kind:
        print(f"{kind.value:34} {sum(1 for one in found if one.kind is kind):>4}")
    print(f"{'pairs above the threshold':34} {len(found):>4}")
    print(f"{'shared by name and not by key':34} {len(by_name):>4}")
    print(f"{'already embedded in another':34} {len(carried):>4}")
    print(f"{'repositories compared':34} {len(keys):>4}")
    print(f"written to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
