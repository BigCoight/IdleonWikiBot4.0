"""The version the game states about itself, read out of its own data.

A build has three names, and until now only two of them were used. The bundle's
`sha256` is its identity (decision 27) and the Steam build id is how it is found
in the store; both come from outside the game. The third comes from inside it:
`RANDOlist` carries the event banner for the release, and the banner names the
version.

```
1.19   Summer_Event_v1.19
1.20   Royal_Guardian_v1.20
```

That matters most for a build recovered from Steam, where the only other
evidence is a filename and a store page. A hash proves *which* bundle this is if
it is one already recorded; the stated version is the one route that says
something when the hash is unknown, and the one that can contradict a label
somebody typed.

## Found by pattern, never by index

Today it sits at row 61 of 115. It moves whenever the developer adds a row, so
the row number is not the finding -- the shape `_v<major>.<minor>` is. Where no
row matches, this says so rather than reaching for a nearby row: a version
nobody can read is a fact, and a wrong one poisons every comparison made against
the build afterwards.

## What it is not

**It gives the major version, not the hotfix.** `1.20a`'s bundle states `v1.20`,
and correctly -- it *is* 1.20 plus a hotfix, and the suffix is a human
annotation that `archive relabel` exists to apply. So this can confirm that a
build claiming to be 1.20-something really is, and can never tell 1.20 from
1.20a. Verified against the installed build.

**`PatchNotesInfo` is not the source.** Twenty rows ending at V1.00: a
historical list, not updated per patch. It is the obvious place to look and it
is the wrong one.
"""

from __future__ import annotations

import re
from typing import Any

#: The shape a release banner gives its version: `Summer_Event_v1.19`. Anchored
#: on the `_v` so a stray `v` inside a word cannot match, and deliberately not
#: anchored to the start, because the banner's prefix is the event's name and
#: changes every release.
STATED = re.compile(r"_v(\d+\.\d+)")

#: Where the banner lives. Named rather than inlined because it is the one thing
#: here that a future patch could move, and a reader chasing a `None` should
#: find the assumption in one place.
SECTION = "RANDOlist"


def stated_version(rows: Any) -> str | None:
    """The version `RANDOlist` states, or None when no row says one.

    Args:
        rows: The `RANDOlist` section, as the extractor produced it.

    Returns:
        The version without its `v` -- `"1.20"` -- or None. None is a real
        answer: a build whose data names no version is a build this route cannot
        identify, and saying so is the point of having the route at all.
    """
    return next(iter(stated_versions(rows)), None)


def stated_versions(rows: Any) -> list[str]:
    """Every version any row states, in the order the rows are stored.

    Plural because "exactly one row matches" is a property worth being able to
    check rather than assume. On the installed build exactly one does; two would
    mean the pattern has caught something else and the single answer would be a
    coin toss.
    """
    found: list[str] = []
    if not isinstance(rows, list):
        return found
    for row in rows:
        for cell in _cells(row):
            match = STATED.search(cell)
            if match is not None:
                found.append(match.group(1))
    return found


def _cells(row: Any) -> list[str]:
    """The strings in one row, whatever shape the row is.

    `RANDOlist` is ragged -- a row is a list of strings, and the extractor also
    yields bare strings for some -- so this flattens one level rather than
    assuming which.
    """
    if isinstance(row, str):
        return [row]
    if isinstance(row, list):
        return [cell for cell in row if isinstance(cell, str)]
    return []


def agrees_with(label: str, stated: str | None) -> bool:
    """Whether a label and the version the game states are the same build.

    The label may carry a hotfix suffix the bundle knows nothing about, so
    `1.20a` agrees with `1.20`. Anything else is a disagreement, including a
    stated version nobody can read -- that is reported by the caller, which has
    the context to say what it means, rather than being swallowed as agreement.
    """
    if stated is None:
        return False
    return label == stated or label.startswith(stated) and _is_suffix(label, stated)


def _is_suffix(label: str, stated: str) -> bool:
    """Whether what the label adds to the stated version is only a hotfix mark.

    `1.20a` adds `a`; `1.201` adds `1` and is a different version whose first
    characters happen to match, which is why this checks the shape rather than
    just the prefix.
    """
    extra = label[len(stated) :]
    return bool(extra) and extra.isalpha()


def stated_version_of(data: bytes) -> str | None:
    """The version a bundle states, read straight from the bundle's own bytes.

    :func:`stated_version` reads a section the extractor has already written.
    This one is for the moment *before* that: `update` has to know what to call
    a build in order to choose the directory it extracts into, so it cannot wait
    for the extraction it is naming.

    Costs one parse of the bundle -- measured at 14 seconds on the 24 MB
    installed build, against an `update` that runs for minutes. That is the
    price of not typing a name, and it is paid as its own reported step rather
    than hidden inside another one. Only `RANDOlist` is evaluated; the other
    684 candidates are found and left alone.

    Returns:
        The version without its `v`, or None when no row states one. None is a
        real answer -- see :func:`stated_version`.
    """
    # Imported here rather than at module scope: `extract` is a heavier import
    # than this module's readers need, and everything else here works on rows
    # somebody else has already produced.
    from idleonwikibot.core.extract.locate import parse
    from idleonwikibot.core.extract.sections import Extractor

    extractor = Extractor(parse(data))
    for definition in extractor.candidates():
        if extractor.section_name(definition) == SECTION:
            return stated_version(extractor.evaluate(definition))
    return None
