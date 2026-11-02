"""Walking the whole depot history, oldest first, and naming what comes back.

:mod:`store.recover` fetches one build. This is the campaign: every manifest
Valve still serves inside a window, fetched in publication order, extracted,
captured, and only then named.

## Why the naming happens last

A build states its release and not its hotfix -- `1.20a`'s bundle says `v1.20`
and so does `1.20`'s -- so the stated version alone cannot tell one from the
other. Order supplies the rest: going oldest to newest, the first build stating
a release *is* that release and the next is its `a`.

That makes a label a fact about the **whole run**, not about the build in front
of you. So the run captures everything under its hash first and assigns labels
in a second pass, once every hash and every stated version is known. A pass that
named as it went would have to guess at a build it had not fetched yet, and the
guess would be wrong exactly when the run turned out to be incomplete.

**The second pass is authoritative and rewrites rows that disagree with it.**
The version table's existing names are assigned one at a time as builds arrive,
with no view of what came before; a complete ordered sweep knows better, and
letting it win is the only way the scheme stays consistent. Rows for hashes the
sweep never sees are left alone.

## What a build is called

A build stating a version takes it: `1.20`, then `1.20a`. One published before
the renumbering takes it with an `O`, `O1.91`, because the new series restarted
at `1.00` and would otherwise share its names. One stating nothing takes its
publication date, `2021-04-02`, and a second that day `2021-04-02a`. See
:mod:`store.labels`.

## Gaps

A pruned manifest breaks the counting: the build after it takes the missing
one's letter. **The run labels anyway and records the gap**, so a name assigned
after a gap is a name to check rather than a name to trust. :class:`SweepReport` carries the gaps so the report
can say where the counting stopped being sound.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from datetime import UTC, date, datetime, timedelta

from idleonwikibot.core.store.labels import EARLY_ACCESS, OLD_SERIES, next_label, parse

#: An optional bound on how far back a sweep goes, in years. `None` -- the
#: default -- is every manifest the list holds.
SWEEP_YEARS: int | None = None

#: When the first build of the renumbered series was published: `1.00`,
#: manifest `4140020007360806173`. Every build published before it belongs to
#: the old series and is named with :data:`OLD_SERIES`.
RENUMBERED = datetime(2025, 11, 6, 18, 1, 35, tzinfo=UTC)


def before_renumbering(label: str) -> bool:
    """Whether a label names a build published before :data:`RENUMBERED`.

    True for an old-series release, `O1.81` or `0.1.81`, and for a silent build dated
    before the renumbering's day, `2021-04-02`: those are the builds filed in
    `archive-old/`. False for everything else, a label that fits no scheme
    included. A date on the renumbering's own day is False: the label cannot
    say which side of 18:01 the build fell, and only the newer archive is asked.
    """
    parsed = parse(label)
    if parsed is None:
        return False
    release = parsed[0]
    if release.startswith((OLD_SERIES, EARLY_ACCESS)):
        return True
    if "-" in release:
        return date.fromisoformat(release) < RENUMBERED.date()
    return False

#: One row of the hand-transcribed manifest list: a date, a time, an id, and
#: optionally the word `beta`. SteamDB serves 403 to a fetch, so the list is a
#: paste and this reads it back -- see `docs/steam-manifests.md`.
ROW = re.compile(
    r"^(\d{1,2} \w+ \d{4})\s*\S\s*(\d{2}:\d{2}:\d{2}) UTC\s+(\d+)(\s+beta)?$"
)


@dataclass(frozen=True, slots=True)
class Published:
    """One manifest as the list records it: when Valve published it, and its id."""

    when: datetime
    gid: str
    #: Published to a beta branch rather than the default one. Kept out of a
    #: sweep by default: a beta build is not part of the release sequence the
    #: letters count through, so including one would shift every later letter.
    beta: bool = False


def parse_list(text: str) -> list[Published]:
    """Every manifest in the transcribed list, oldest first.

    Lines that are not rows are skipped, which is most of the file -- it is a
    document with prose around the list rather than a data file.
    """
    found = []
    for line in text.splitlines():
        row = ROW.match(line.strip())
        if row is not None:
            found.append(
                Published(
                    when=datetime.strptime(
                        f"{row.group(1)} {row.group(2)}", "%d %B %Y %H:%M:%S"
                    ).replace(tzinfo=UTC),
                    gid=row.group(3),
                    beta=bool(row.group(4)),
                )
            )
    return sorted(found, key=lambda one: one.when)


def plan(
    published: list[Published],
    years: int | None = SWEEP_YEARS,
    now: datetime | None = None,
    already: frozenset[str] = frozenset(),
    betas: bool = False,
) -> list[Published]:
    """What a sweep should fetch, **newest first**.

    Newest first is the fetch order, not the naming order. Naming is a separate
    pass that sorts by publication date (:func:`assign_labels`). Newest first
    puts the builds most likely to be pruned next -- the oldest -- last, and a
    run stopped early has still taken the newest.

    Args:
        published: Every manifest the list knows about.
        years: An optional bound, for a run somebody wants to keep short.
            `None` lets the data decide.
        now: The moment a bound is measured from, for tests.
        already: Manifest ids the archive already holds, which is what makes a
            run resumable. The archive records the manifest a capture came from
            precisely so a long run that stops halfway can be started again
            without re-fetching what it got the first time.
        betas: Include beta-branch manifests. Off by default -- a beta build is
            not part of the release sequence the letters count through.
    """
    cutoff = (
        None
        if years is None
        else (now or datetime.now(UTC)) - timedelta(days=365 * years)
    )
    wanted = [
        one
        for one in published
        if (cutoff is None or one.when >= cutoff)
        and one.gid not in already
        and (betas or not one.beta)
    ]
    return sorted(wanted, key=lambda one: one.when, reverse=True)


@dataclass(frozen=True, slots=True)
class Swept:
    """One build a sweep got back, before anybody has named it."""

    gid: str
    sha256: str
    #: What its own data says its release is, or None when it says nothing.
    stated: str | None
    #: When Valve published it, from the manifest list. None for a build the
    #: list does not hold, which then cannot be named by date or by series.
    when: datetime | None = None

    @property
    def short(self) -> str:
        return self.sha256[:12]

    @property
    def release(self) -> str | None:
        """The release this build counts within, before any letter.

        The stated version, prefixed :data:`OLD_SERIES` when it was published
        before :data:`RENUMBERED`; the UTC publication date when it states
        nothing. None only for a silent build the list has no date for.
        """
        if self.stated is None:
            return None if self.when is None else self.when.date().isoformat()
        if self.when is not None and self.when < RENUMBERED:
            return f"{OLD_SERIES}{self.stated}"
        return self.stated


@dataclass(frozen=True, slots=True)
class Named:
    """One build with the name the run's order gives it."""

    build: Swept
    #: None when the build states no version and the list has no date for it:
    #: there is nothing to count within, so the hash is the only honest name.
    label: str | None
    #: Assigned after a manifest the run could not fetch, so the letter may be
    #: the missing build's. Recorded rather than hidden, because the name is
    #: still worth having and the doubt is worth seeing.
    after_gap: bool = False


def assign_labels(
    builds: list[Swept], gaps: int = 0, taken: tuple[str, ...] = ()
) -> list[Named]:
    """Name every build of a completed run, in the order they were published.

    Takes the whole run rather than one build because that is the scope a label
    is a fact about: `1.20a` is only `1.20a` if nothing between it and `1.20`
    was missed. Called once, at the end.

    Args:
        builds: What the run fetched, oldest first.
        gaps: How many manifests the run could not fetch, from
            :attr:`SweepReport.gaps`. Every name is marked doubtful when there
            was one, since a gap anywhere shifts every letter after it and the
            run does not know where it fell relative to each release.
        taken: Labels held by builds outside the run, which the run must not
            reuse: the table's rows for captures with no manifest, such as
            `O2.28` from the 3.0 codefiles. Avoided, not counted from: `1.20c`
            outside the run leaves the run's first three 1.20 builds `1.20`,
            `1.20a`, `1.20b`, where counting from it would make them `1.20e`
            onwards.
    """
    held: list[str] = []
    named = []
    for build in builds:
        release = build.release
        label = None
        if release is not None:
            label = next_label(held, release)
            while label in taken:
                held.append(label)
                label = next_label(held, release)
            held.append(label)
        named.append(Named(build=build, label=label, after_gap=bool(gaps)))
    return named


@dataclass
class SweepReport:
    """What a run did, kept as it goes so an interrupted run still reports."""

    fetched: list[Swept] = field(default_factory=list)
    #: Manifest ids Steam would not serve. Each one breaks the letter counting
    #: for everything after it.
    gaps: list[str] = field(default_factory=list)
    #: Manifest ids that came back but could not be extracted or captured.
    failed: list[str] = field(default_factory=list)
    #: Manifest ids captured without their repositories or their rules. The
    #: bundle and the pak are held, which is the part that cannot be derived
    #: again -- the rest can be, once whatever choked on an old build is fixed.
    incomplete: list[str] = field(default_factory=list)
    #: Manifest ids skipped because the archive already held them.
    skipped: int = 0

    def render(self) -> str:
        lines = [
            f"fetched          : {len(self.fetched)}",
            f"already held     : {self.skipped}",
            f"could not fetch  : {len(self.gaps)}",
            f"could not keep   : {len(self.failed)}",
            f"kept incomplete  : {len(self.incomplete)}",
        ]
        if self.incomplete:
            lines += [
                "",
                "Captured without repositories or rules. The bundle and pak are",
                "held, so these can be rebuilt without fetching anything again:",
                *(f"    {gid}" for gid in self.incomplete),
            ]
        if self.gaps:
            lines += [
                "",
                "Valve has pruned these, and a gap shifts every letter after it.",
                "The names below are worth checking rather than trusting:",
                *(f"    {gid}" for gid in self.gaps),
            ]
        return "\n".join(lines)


@dataclass(frozen=True, slots=True)
class Renames:
    """What the generated tree should be called once a run has named itself."""

    #: `(current name, wanted name)`, for directories not already right.
    moves: tuple[tuple[str, str], ...] = ()
    #: Directories holding a build another directory also holds. A build
    #: extracted under its hash and again under an old label leaves two copies
    #: of one thing, and only one of them can have the name.
    duplicates: tuple[str, ...] = ()
    #: Directories whose build the archive does not know. Left alone: they are
    #: somebody's, and this has no business guessing at them.
    unknown: tuple[str, ...] = ()


def plan_renames(present: dict[str, str], labels: dict[str, str]) -> Renames:
    """Name the generated directories after the builds they hold.

    `generated/` is keyed by whatever `--version` said at extraction time --
    the label when `update` made it, the short hash when the sweep did, because
    a swept build has no name until its run ends. Once it has one, the hash is
    a worse name for a directory a person reads.

    Args:
        present: directory name -> the sha256 of the build inside it, read from
            that directory's own `_manifest.json`. **Not** inferred from the
            name: a directory called `1.20a` held what is now `1.20b`, and
            trusting the name would have renamed one build over another.
        labels: sha256 -> label, from the archive.

    Where two directories hold one build, the one already named for the label
    keeps it and the other is reported as a duplicate -- the caller decides
    whether regenerable bytes are worth deleting.
    """
    moves: list[tuple[str, str]] = []
    duplicates: list[str] = []
    unknown = sorted(name for name, sha in present.items() if sha not in labels)
    claimed: dict[str, str] = {}
    for name in sorted(present):
        sha = present[name]
        wanted = labels.get(sha)
        if wanted is None:
            continue
        if sha in claimed:
            # Second directory for one build. The one that is already correctly
            # named wins; otherwise the first seen does.
            loser = name if claimed[sha] == wanted else claimed[sha]
            if name == wanted:
                claimed[sha] = name
            duplicates.append(loser)
            continue
        claimed[sha] = name
        if name != wanted:
            moves.append((name, wanted))
    return Renames(
        moves=tuple(moves),
        duplicates=tuple(sorted(duplicates)),
        unknown=tuple(unknown),
    )
