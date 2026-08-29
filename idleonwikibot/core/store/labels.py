"""What a capture may be called.

A build's identity is its `sha256` (decision 27) and its label is an
annotation. An annotation nobody has rules for drifts, and this one had already
been written four ways in the archive's short life.

The bundle *does* state its own base version -- 49 of 49 captures do, see
:mod:`core.store.naming` -- so since decision 174 the label is derived rather
than chosen. What the bundle never states is the hotfix letter, which is exactly
the part the scheme below is about.

**The scheme, stated by the maintainer on 2026-08-28:** a release is
`<major>.<minor>`, the **first** build of that release carries no letter, and
every build after it takes the next one -- `a`, `b`, `c`.

```
1.20    the release
1.20a   the hotfix after it
1.20b   the hotfix after that
```

All seven labels the table held when this was written already fit, and `1.20`
already had exactly `['', 'a']`, so this writes down what was being done rather
than changing it.

## Why the shape is enforced and the sequence is not

The **shape** is checked wherever a label is recorded: `1.20A`, `1.20a1` and
`1.201a` are refused, because each is a name somebody would read as a different
build than the one they meant.

The **sequence** is offered by :func:`next_label` and not enforced, and that is
deliberate. The archive lost six of its seven captures on 2026-08-28, so
`1.20a` is currently held while `1.20` is not. Requiring the un-lettered build
to exist first would refuse a label for a build that really is the second of its
release, on the grounds that the first one was destroyed -- punishing the
archive for the loss it is recovering from.
"""

from __future__ import annotations

import re
from collections.abc import Iterable

#: `1.20`, `1.20a`. A single lower-case letter, or none.
LABEL = re.compile(r"^(\d+\.\d+)([a-z]?)$")

#: How many builds of one release this scheme can name before it runs out. Named
#: rather than left as a fact about the alphabet, because the answer when it is
#: reached is a decision (a second letter? a number?) and not a wrap-around.
LIMIT = 26


class InvalidLabel(ValueError):
    """A label that does not fit the scheme."""


def parse(label: str) -> tuple[str, str] | None:
    """``("1.20", "a")`` for ``"1.20a"``, or None when it does not fit."""
    match = LABEL.match(label)
    return (match.group(1), match.group(2)) if match else None


def check(label: str) -> str:
    """The label, or a refusal saying what is wrong with it.

    Raises:
        InvalidLabel: If it does not fit. Refused rather than corrected: a label
            is a person's word for a build, and quietly turning `1.20A` into
            `1.20a` decides something they may not have meant.
    """
    if parse(label) is not None:
        return label
    raise InvalidLabel(
        f"{label!r} is not a capture label. A label is a release like `1.20`, "
        f"and the builds after the first take a single lower-case letter -- "
        f"`1.20a`, `1.20b`. The hash is what identifies a capture; this is what "
        f"people call it."
    )


def suffixes(existing: Iterable[str], release: str) -> list[str]:
    """The suffixes already used for one release, in order, `''` included."""
    found = []
    for label in existing:
        parsed = parse(label)
        if parsed is not None and parsed[0] == release:
            found.append(parsed[1])
    return sorted(found)


def next_label(existing: Iterable[str], release: str) -> str:
    """What to call the next build of one release.

    The first is the release itself; after that, the letter following the
    highest already used -- not the first gap. A gap is a capture that was lost
    or forgotten, and reusing its letter would give one name to two builds.

    Raises:
        InvalidLabel: If the release itself is not a release, or if 26 builds of
            it have been named and the scheme has run out. Running out is a
            decision to take, not a wrap-around to make silently.
    """
    if not re.fullmatch(r"\d+\.\d+", release):
        raise InvalidLabel(
            f"{release!r} is not a release. A release is `<major>.<minor>`, "
            f"like `1.20`, with no letter on it."
        )
    used = suffixes(existing, release)
    if not used:
        return release
    highest = max(used)
    if highest == "":
        return f"{release}a"
    position = ord(highest) - ord("a") + 1
    if position >= LIMIT:
        raise InvalidLabel(
            f"{release} has been built {LIMIT + 1} times and the scheme names "
            f"{LIMIT + 1}. What comes after `{release}z` is a decision nobody "
            f"has taken."
        )
    return f"{release}{chr(ord('a') + position)}"
