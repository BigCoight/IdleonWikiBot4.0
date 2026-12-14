"""The overlap report: one function per heading, and :func:`render` is the page's order."""

from __future__ import annotations

import itertools

from idleonwikibot.core.tools.reports.repo_overlap_kinds import (
    EMBEDDED_THRESHOLD,
    LISTED,
    THRESHOLD,
    Embedded,
    Kind,
    Overlap,
    SharedSection,
    positional,
)
from idleonwikibot.repos._core.overrides import shared_identities
from idleonwikibot.repos._core.places import folder_of
from idleonwikibot.repos._core.registry import all_repositories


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
    rows: list[tuple[str, int, int, int]] = []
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
