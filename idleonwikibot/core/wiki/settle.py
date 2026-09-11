"""Which side is right where a reference page and this project's disagree.

:mod:`wiki.compare` names four reasons a line differs and refuses to classify
the rest, because nothing in the two files can tell the last two apart: either
the game changed between the reference being written and now, or this project
renders the value differently. **That answer is not in the two files. It is in
the archive**, and this is the instrument that asks it.

The rule is one sentence. *If a value differs between two archived builds, the
game moved it. If it is the same in every archived build and different from the
reference's, it is this project's.* The first is proof; the second is the absence
of it, and the two are reported as different kinds of answer rather than
blended.

**A reference older than the oldest capture limits what this can prove.** Where
the reference predates the archive, a value the game changed before the first
archived build looks exactly like a value this project renders differently: this
side never moves, because nothing was watching yet. That verdict is therefore
:data:`UNMOVED` and not "this project's": it says the archive has no evidence,
which is a different claim from this project being wrong, and the count of it is
the honest size of what a person still has to judge.
"""

from __future__ import annotations

import re
from collections import Counter
from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass, field

from idleonwikibot.core.wiki import export
from idleonwikibot.core.wiki.compare import Difference, Kind
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version

#: A line that sets a template parameter, matched the way :mod:`wiki.compare`
#: matches it so the two agree about what a parameter line is.
PARAMETER = re.compile(r"^\|([A-Za-z0-9_]+) ?=(.*)$", re.DOTALL)

#: The value moved between two builds this archive holds, so the game moved it
#: and the reference is simply old.
MOVED = "the game"

#: The value is the same in every archived build. The reference disagrees with
#: all of them, and the archive cannot say why.
UNMOVED = "unmoved in the archive"

#: The parameter is on no page of this project's in any build, so there is
#: nothing to
#: compare. Counted rather than dropped: a difference nobody can reach is not a
#: difference anybody has settled.
UNREACHED = "not on any build's page"


@dataclass(frozen=True, slots=True)
class Verdict:
    """One unclassified difference, and what the archive says about it."""

    page: str
    parameter: str
    reference: str
    verdict: str
    #: Every value the archived builds gave this parameter, oldest first, with
    #: repeats collapsed. Two or more of them is what :data:`MOVED` means.
    ours: tuple[str, ...] = ()

    @property
    def moved(self) -> bool:
        return self.verdict == MOVED


@dataclass
class Settled:
    """What the archive could say about one repository's unclassified lines."""

    repository: str
    builds: list[str] = field(default_factory=list)
    verdicts: list[Verdict] = field(default_factory=list)

    def by_verdict(self) -> Counter[str]:
        return Counter(one.verdict for one in self.verdicts)

    def render(self) -> str:
        counts = self.by_verdict()
        lines = [
            f"{self.repository}: {len(self.verdicts)} unclassified line(s) over "
            f"{len(self.builds)} build(s)"
        ]
        for verdict in (MOVED, UNMOVED, UNREACHED):
            if counts[verdict]:
                lines.append(f"  {counts[verdict]:>6}  {verdict}")
        return "\n".join(lines)


def parameter_of(line: str) -> tuple[str, str] | None:
    """One page line as its parameter and value, or ``None`` if it is neither."""
    found = PARAMETER.match(line)
    return (found.group(1), found.group(2)) if found else None


def values_at(source: Source, repository: str) -> dict[tuple[str, str], str]:
    """Every ``(page, parameter) -> value`` one build's pages carry.

    Built from the writers rather than from files on disk, so settling a
    difference does not depend on somebody having exported fifty builds first
    -- and cannot read a stale export written by older code, which is the
    mistake this whole comparison exists to catch.
    """
    found: dict[tuple[str, str], str] = {}
    for title, text in export.WRITERS[repository](source):
        for line in text.splitlines():
            pair = parameter_of(line)
            if pair is not None:
                found[(title, pair[0])] = pair[1]
    return found


def settle(
    reports: Mapping[str, Iterable[Difference]],
    builds: Iterable[str],
    read: Callable[[str], Source] | None = None,
    progress: Callable[[str], None] | None = None,
) -> dict[str, Settled]:
    """Ask the archive which side is right, for every repository's leftovers.

    **One build is read once and asked about every repository**, rather than
    once per repository. Building a version is the expensive part -- nine
    repositories over fifty builds is nine times the work for the same answer
    -- and holding one build at a time is what keeps fifty of them out of
    memory at once.

    Args:
        reports: Repository name -> that repository's differences. Only
            :attr:`Kind.VALUE` lines are settled; the other four already know
            which side is right.
        builds: The labels to read, oldest first. Every build the archive holds
            is the honest set -- stopping early would report a value as unmoved
            because the run stopped before it moved.
        read: How to load one build, for tests. Defaults to the real archive.
        progress: Called with each build's label as it is read.

    Returns:
        One :class:`Settled` per repository, each holding a verdict per
        unclassified line and the builds it was decided over.
    """
    load = read or (lambda label: Source.for_version(Version(label)))
    names = list(reports)
    # Repository -> (page, parameter) -> the values it held, oldest first.
    history: dict[str, dict[tuple[str, str], list[str]]] = {one: {} for one in names}
    reached: dict[str, list[str]] = {one: [] for one in names}

    for label in builds:
        if progress is not None:
            progress(label)
        try:
            source = load(label)
        except (FileNotFoundError, KeyError):
            continue
        for name in names:
            try:
                values = values_at(source, name)
            except (FileNotFoundError, KeyError, AttributeError):
                # A build that never held this repository's sections has
                # nothing to say. Skipped rather than counted as a value that
                # vanished, which would read as the game removing it.
                continue
            reached[name].append(label)
            for key, value in values.items():
                run = history[name].setdefault(key, [])
                if not run or run[-1] != value:
                    run.append(value)

    found: dict[str, Settled] = {}
    for name in names:
        result = Settled(repository=name, builds=reached[name])
        for one in reports[name]:
            if one.kind is not Kind.VALUE:
                continue
            pair = parameter_of(one.ours) or parameter_of(one.reference)
            if pair is None:
                continue
            ours = history[name].get((one.page, pair[0]), [])
            verdict = UNREACHED if not ours else MOVED if len(ours) > 1 else UNMOVED
            result.verdicts.append(
                Verdict(
                    page=one.page,
                    parameter=pair[0],
                    reference=one.reference,
                    verdict=verdict,
                    ours=tuple(ours),
                )
            )
        found[name] = result
    return found
