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
from collections.abc import Iterable
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path
from typing import Any

from idleonwikibot import paths
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.overrides import shared_identities
from idleonwikibot.repos._core.places import folder_of
from idleonwikibot.repos._core.registry import all_repositories
from idleonwikibot.repos._core.version import Version

#: Where the report is written.
REPORT = paths.REPORTS_ROOT / "repo-overlap.md"

#: How much of the smaller repository's keys must be inside the larger's before
#: the pair is reported. Below this the two are simply different tables that
#: name a few of the same things.
THRESHOLD = 0.90

#: How many pairs of one kind to list in full before the rest are counted. The
#: coincidences run to hundreds of rows that all say the same thing.
LISTED = 60


class Kind(StrEnum):
    """What one overlapping pair is."""

    #: One set of subjects under two names. The merge candidates.
    IDENTITY = "same identity"
    #: The smaller's rows are already a field of the larger's. The parent
    #: exists; there is nothing to build.
    EMBEDDED = "already embedded"
    #: The smaller is a selection of the larger's subjects.
    SUBSET = "subset"
    #: A section in common, and no subject in common.
    SHARED_INPUT = "shared input, different subject"
    #: Positions of equal length, and nothing else.
    COINCIDENCE = "coincidence"


@dataclass(frozen=True, slots=True)
class Overlap:
    """Two repositories and what their keys have in common."""

    #: The repository with fewer keys. Its keys are the ones contained.
    smaller: str
    larger: str
    smaller_rows: int
    larger_rows: int
    shared: int
    kind: Kind
    #: What the shared key is, where somebody has established it. Empty where
    #: the key is a name and speaks for itself.
    subject: str = ""

    @property
    def containment(self) -> float:
        """How much of the smaller repository is inside the larger."""
        return self.shared / self.smaller_rows

    @property
    def identical(self) -> bool:
        """Whether the two hold exactly the same keys."""
        return self.shared == self.smaller_rows == self.larger_rows


@dataclass(frozen=True, slots=True)
class Embedded:
    """One repository whose rows are already a field of another's."""

    #: The repository carrying the rows.
    host: str
    #: The field they are carried in.
    field: str
    #: The repository whose rows they are.
    guest: str
    #: How many of the host's values are a whole row of the guest.
    carried: int
    #: The guest's own row count.
    rows: int

    @property
    def unreached(self) -> int:
        """Guest rows no host row carries.

        The number that decides what may be done with the pair. Zero means the
        host holds the whole of the guest; anything else means a reader who went
        only to the host would lose exactly that many rows.
        """
        return max(self.rows - self.carried, 0)


@dataclass(frozen=True, slots=True)
class SharedSection:
    """One section that more than one repository reads."""

    section: str
    repositories: tuple[str, ...]
    #: Keys every one of those repositories holds. Nearly always none, which is
    #: the point of recording it.
    shared_keys: int


def positional(keys: Iterable[str]) -> bool:
    """Whether every key is a number, so the key is a position and not a name.

    The one test the whole report turns on. A repository keyed by position tells
    a reader nothing by sharing keys with another: any two such repositories
    share every key of the shorter one.
    """
    listed = list(keys)
    return bool(listed) and all(key.lstrip("-").isdigit() for key in listed)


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
        repo: Repository[Any] = loader.get(repo_cls)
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
        repo: Repository[Any] = loader.get(repo_cls)
        got = {one for one in (named(key) for key in repo.by_key) if one}
        for row in repo.as_list:
            for field in ID_FIELDS:
                one = named(getattr(row, field, "") or "")
                if one:
                    got.add(one)
        found[repo_cls.__name__] = got
    return found


#: How much of a field's values must be whole rows of another repository before
#: the pair is called embedded. Not 100%: `EnemyRepo.mapData` carries a map on
#: 115 rows and `None` on the rest, and a field that is absent where it does not
#: apply is the ordinary case rather than a partial embedding.
EMBEDDED_THRESHOLD = 0.95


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
        repo: Repository[Any] = loader.get(repo_cls)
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
    found = []
    for section, who in sorted(readers.items()):
        if len(who) < 2:
            continue
        common = set.intersection(*(keys[one] for one in sorted(who)))
        found.append(SharedSection(section, tuple(sorted(who)), len(common)))
    return sorted(found, key=lambda one: (-len(one.repositories), one.section))


# ----------------------------------------------------------------------
# The document. One function per heading, and `render` is the page's order.
# ----------------------------------------------------------------------


def render(
    version: str,
    found: list[Overlap],
    by_name: list[Overlap],
    carried: list[Embedded],
    shared: list[SharedSection],
    keys: dict[str, set[str]],
) -> str:
    """The report."""
    return "\n".join(
        [
            *_preamble(version, found, keys),
            *_of_kind(found, Kind.IDENTITY),
            *_of_kind(found, Kind.EMBEDDED),
            *_embedded(carried),
            *_of_kind(found, Kind.SUBSET),
            *_of_kind(found, Kind.SHARED_INPUT),
            *_of_kind(found, Kind.COINCIDENCE),
            *_by_name(by_name),
            *_shared_input(shared),
            *_families(keys),
            *_roster(found, keys),
            "",
        ]
    )


def _preamble(
    version: str, found: list[Overlap], keys: dict[str, set[str]]
) -> list[str]:
    """What was compared, and how the pairs came out."""
    tally = {kind: sum(1 for one in found if one.kind is kind) for kind in Kind}
    positions = tally[Kind.COINCIDENCE] + tally[Kind.SHARED_INPUT]
    return [
        f"# Where repositories overlap, {version}",
        "",
        f"Every pair of the **{len(keys)} repositories** this build can produce,"
        f" compared on the keys of the keyed export. **{len(found)} pairs** have at"
        f" least {THRESHOLD:.0%} of the smaller one's keys inside the larger's.",
        "",
        "**A shared key is only evidence when the key is a name.** Where a"
        " repository is keyed by position, any two of them share every key of the"
        " shorter one, and nothing follows from it. That is what most of this"
        f" report is: **{positions} of the {len(found)} pairs** are positions inside"
        " positions.",
        "",
        "| Kind | Pairs | What to do with it |",
        "| --- | ---: | --- |",
        f"| **same identity** | {tally[Kind.IDENTITY]} | one subject, two files -- "
        f"the merge candidates |",
        f"| **already embedded** | {tally[Kind.EMBEDDED]} | the larger already "
        f"carries the smaller's rows whole; nothing to build |",
        f"| **subset** | {tally[Kind.SUBSET]} | a view of the larger; "
        f"cross-reference, do not merge |",
        f"| **shared input, different subject** | {tally[Kind.SHARED_INPUT]} | "
        f"leave alone |",
        f"| **coincidence** | {tally[Kind.COINCIDENCE]} | positions of equal "
        f"length; leave alone |",
        "",
    ]


def _of_kind(found: list[Overlap], kind: Kind) -> list[str]:
    """One kind's pairs, longest overlap first."""
    pairs = [one for one in found if one.kind is kind]
    lines = [f"## {kind.value} -- {len(pairs)} pair(s)", "", *_why(kind), ""]
    if not pairs:
        lines += [
            "None. Every pair that reaches the threshold does so on its keys, and",
            "the pairs that share a section share no keys -- see the last section.",
            "",
        ]
        return lines
    if kind is Kind.COINCIDENCE:
        lines += _identical_positions(pairs)
        lines += ["### The rest, longest overlap first", ""]
    lines += _table(pairs[:LISTED])
    if len(pairs) > LISTED:
        lines.append(f"| _and {len(pairs) - LISTED} more of this kind_ | | | | |")
    lines.append("")
    return lines


def _table(pairs: list[Overlap]) -> list[str]:
    """One table of pairs."""
    lines = [
        "| Smaller | Larger | Shared | Of the smaller | Note |",
        "| --- | --- | ---: | ---: | --- |",
    ]
    for one in pairs:
        note = f"the key is {one.subject}" if one.subject else ""
        if one.identical and not note:
            note = "identical keys"
        lines.append(
            f"| `{one.smaller}` ({one.smaller_rows}) | `{one.larger}` "
            f"({one.larger_rows}) | {one.shared} | {one.containment:.0%} | "
            f"{note} |"
        )
    return lines


def _identical_positions(pairs: list[Overlap]) -> list[str]:
    """The coincidences that look most like findings, named so they stop being.

    A pair whose key sets are *identical* is what catches a reader's eye, and
    under positional keys it means only that the two tables are the same length.
    They are pulled out of the long table and named here because otherwise they
    sort in among hundreds of partial overlaps and get noticed afresh every year.
    """
    identical = [one for one in pairs if one.identical]
    if not identical:
        return []
    settled = len(shared_identities())
    return [
        "### Identical key sets",
        "",
        f"**{len(identical)} pairs hold exactly the same keys**, which is where a"
        " reader stops. Each one is two tables of equal length and nothing more."
        " Screening them for a same-length table that might name the slots turns"
        " up the game's options menu for the arena and its `K`/`M`/`B` number"
        " suffixes for the bell -- so that screen is wrong more often than it is"
        " right, and only a content test settles one.",
        "",
        f"A further {settled} pair(s) of equal length **did** survive a content"
        " test and are under *same identity* above, with the evidence in"
        " `overrides/names/repo_identity.toml`.",
        "",
        *_table(identical),
        "",
    ]


def _why(kind: Kind) -> list[str]:
    """What this kind means and what it licenses."""
    return {
        Kind.IDENTITY: [
            "Both repositories key by a name the game gives the thing, and hold",
            "the same set of them. These are the only pairs a merge should be",
            "argued about, and a merge still has to name the consumer it costs.",
            "",
            "A pair keyed by *position* reaches this heading only through",
            "`overrides/names/repo_identity.toml`, where the evidence that its",
            "index is a subject is written out in full.",
        ],
        Kind.EMBEDDED: [
            "The larger repository already carries the smaller's rows whole, as",
            "a field. The parent exists and there is nothing to build -- which",
            "is the opposite of what these pairs read as on keys alone, where",
            "they are subsets and a subset says leave it be.",
            "",
            "Whether the smaller may stop being published is a different",
            "question, answered by how many of its rows the larger does *not*",
            "reach. The section below gives that count per pair.",
        ],
        Kind.SUBSET: [
            "The smaller repository's subjects are a selection of the larger's.",
            "It is a view, and merging it would give every row the larger holds",
            "and the smaller does not an empty field where the honest answer is",
            "that the question does not apply. A cross-reference is the fix.",
        ],
        Kind.SHARED_INPUT: [
            "The two read a section in common and key it differently, so the",
            "shared input says nothing about a shared subject.",
        ],
        Kind.COINCIDENCE: [
            "Both are keyed by position and neither has anything else in common.",
            "Two lists of the same length share every key; two lists of different",
            "lengths share the shorter one's. Nothing follows from either.",
            "",
            "Listed rather than dropped so that noticing it again costs nobody a",
            "morning.",
        ],
    }[kind]


def _by_name(pairs: list[Overlap]) -> list[str]:
    """Pairs the key comparison is blind to, which is where the families were.

    Kept as its own section rather than folded into the four kinds above,
    because it is a weaker claim resting on a different measurement: two
    repositories sharing a *name* may be one subject or may be one naming the
    other, and only reading them says which.
    """
    art = [one for one in pairs if "AssetRepo" in (one.smaller, one.larger)]
    return [
        f"## Shared by name and not by key -- {len(pairs)} pair(s)",
        "",
        "**Everything above compares keys, and a key comparison cannot see two"
        " repositories that describe the same things and key them differently.**"
        " The talent tables are the case that matters: the talent list keys by"
        " position, the attack moves key by the move's name, and 92 of the 93"
        " moves are a talent -- while the two share not one key. On keys alone"
        " that family reads as unrelated.",
        "",
        "So the same sweep runs again over every name a row goes by -- its key"
        " and its `internalName`, `displayName`, `name` or `petId` -- with"
        " numbers refused for the same reason as before. Listed here are the"
        " pairs that reach the threshold on names and do not reach it on keys.",
        "",
        f"**{len(art)} of the {len(pairs)} are `AssetRepo`**, and those are a"
        " reference rather than a shared subject: a picture is named after the"
        " thing it depicts, so the art catalogue names most of the game without"
        " being about any of it. They are listed rather than filtered, because"
        " the rule that would drop them is the kind of special case that later"
        " drops something real.",
        "",
        *_table(pairs[:LISTED]),
        *(
            [f"| _and {len(pairs) - LISTED} more_ | | | | |"]
            if len(pairs) > LISTED
            else []
        ),
        "",
    ]


def _embedded(carried: list[Embedded]) -> list[str]:
    """Every repository already carried whole by another, and what it costs."""
    complete = [one for one in carried if not one.unreached]
    return [
        f"### Which field carries which -- {len(carried)}",
        "",
        "Measured on the built rows rather than on their keys: a field holding a"
        " **whole** row of another repository, in at least"
        f" {EMBEDDED_THRESHOLD:.0%} of the rows that have the field at all. A"
        " field carrying most of another row is a much weaker claim and is not"
        " counted.",
        "",
        f"**`Reader loses` is the column that decides a pair.** {len(complete)} of"
        f" the {len(carried)} are complete -- everything the carried repository"
        " holds is reachable from the one carrying it. The rest are not, and the"
        " number is how many rows somebody going only to the carrier would never"
        " see; that is why `ActiveTalentRepo` is published in its own right while"
        " `TalentRepo` carries 92 of its 93.",
        "",
        "**Counted over the ordered view, not the keyed one**, so these totals"
        " differ from the pair tables above -- `MonsterMapRepo` is 327 rows here and"
        " 116 there. The ordered view is what a repository publishes in full:"
        " placeholders and the repeats a keyed view drops are rows a reader can"
        " still read, so they are rows a reader can still lose.",
        "",
        "| Carried by | In field | Repository carried | Its rows | Reader loses |",
        "| --- | --- | --- | ---: | ---: |",
        *(
            f"| `{one.host}` | `{one.field}` | `{one.guest}` | {one.rows} | "
            f"{one.unreached or '--'} |"
            for one in carried
        ),
        "",
    ]


def _shared_input(shared: list[SharedSection]) -> list[str]:
    """Sections more than one repository reads, and how little that implies."""
    quiet = sum(1 for one in shared if one.shared_keys == 0)
    return [
        f"## Sections more than one repository reads -- {len(shared)}",
        "",
        "Shared input is the weakest signal here, and this is the measurement of"
        f" how weak. **{quiet} of the {len(shared)} sections below are read by"
        " repositories that do not have one key in common**: they take different"
        " rows, or different columns of the same rows, and mean different things"
        " by them.",
        "",
        "| Section | Read by | Keys they all hold |",
        "| --- | --- | ---: |",
        *(
            f"| `{one.section}` | {', '.join(f'`{who}`' for who in one.repositories)}"
            f" | {one.shared_keys} |"
            for one in shared
        ),
        "",
    ]


def _families(keys: dict[str, set[str]]) -> list[str]:
    """Export folders holding several repositories, and how little that joins them.

    A repository's ``place`` decides which folder its JSON is written to. It is an
    output folder and nothing else -- it says where a file goes, not that the
    files in it are about one thing -- and a folder with several repositories in
    it is the easiest place in this project to mistake one for the other.

    `Talents` is the case worth knowing about. Four repositories are written
    there and a fifth, `LegendTalentRepo`, is written under `Worlds/7`; the five
    read four different sections and the only pair with any subject in common is
    `TalentEnhancementRepo` inside `TalentRepo`, which is eleven rows. They share
    a *subject* and not an array, so a reader after everything known about one
    talent still opens five files, and what would fix that is a cross-reference
    and not a merge.
    """
    folders: dict[str, list[str]] = {}
    for repo in all_repositories():
        if repo.__name__ in keys:
            folders.setdefault(folder_of(repo), []).append(repo.__name__)
    rows = []
    for folder, who in sorted(folders.items()):
        if len(who) < 2:
            continue
        joined = [
            (one, two)
            for one, two in itertools.combinations(sorted(who), 2)
            if keys[one] & keys[two]
        ]
        largest = max(
            (len(keys[one] & keys[two]) for one, two in joined), default=0
        )
        rows.append((folder, len(who), len(joined), largest))
    quiet = sum(1 for _, _, joined, _ in rows if not joined)
    return [
        f"## Export folders holding more than one repository -- {len(rows)}",
        "",
        "A repository's `place` says which folder its JSON is written to. It is an"
        " output folder and not a statement that the files in it are about one"
        " thing, and that is the easiest confusion to fall into here:"
        f" **{quiet} of the {len(rows)} folders below hold repositories that do"
        " not share a single key.**",
        "",
        "`Talents` is the one to know. Four repositories are written there and a"
        " fifth, `LegendTalentRepo`, is written under `Worlds/7`. The five read"
        " four different sections, and the only pair with any subject in common"
        " is `TalentEnhancementRepo` inside `TalentRepo` -- eleven rows, keyed by"
        " the talent id the game itself puts on them. They share a subject and"
        " not an array, so somebody after everything known about one talent still"
        " opens five files, and the fix for that is a cross-reference rather than"
        " a merge.",
        "",
        "| Folder | Repositories | Pairs sharing a key | Largest shared |",
        "| --- | ---: | ---: | ---: |",
        *(
            f"| `{folder}` | {count} | {joined} | {largest} |"
            for folder, count, joined, largest in rows
        ),
        "",
    ]


def _roster(found: list[Overlap], keys: dict[str, set[str]]) -> list[str]:
    """Every repository compared, so the report's coverage can be checked.

    A repository that overlaps nothing appears nowhere in the tables above, and
    a reader cannot tell that from one this sweep never reached. Listing all of
    them makes the difference visible.
    """
    appearances: dict[str, int] = dict.fromkeys(keys, 0)
    for one in found:
        appearances[one.smaller] += 1
        appearances[one.larger] += 1
    alone = sum(1 for count in appearances.values() if not count)
    return [
        f"## Every repository compared -- {len(keys)}",
        "",
        f"**{len(keys) - alone} appear in a pair above and {alone} do not.** A"
        " repository that overlaps nothing is the ordinary case and the one this"
        " table exists to show: without it, a repository the sweep never reached"
        " would read exactly like one that reached it and found nothing.",
        "",
        "| Repository | Rows | Key | In pairs |",
        "| --- | ---: | --- | ---: |",
        *(
            f"| `{name}` | {len(keys[name])} | "
            f"{'position' if positional(keys[name]) else 'name'} | "
            f"{appearances[name]} |"
            for name in sorted(keys)
        ),
        "",
    ]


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
