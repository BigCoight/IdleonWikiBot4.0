"""What a capture may be called.

A build's identity is its `sha256` and its label is an annotation. An annotation
nobody has rules for drifts, and this one can be written four ways inside a week.

The bundle *does* state its own base version -- 49 of 49 captures do, see
:mod:`core.store.naming` -- so the label is derived rather than chosen. What the
bundle never states is the hotfix letter, which is exactly the part the scheme
below is about.

**The scheme:** a release is
`<major>.<minor>`, the **first** build of that release carries no letter, and
every build after it takes the next one -- `a`, `b`, `c`.

```
1.20    the release
1.20a   the hotfix after it
1.20b   the hotfix after that
```

Three other kinds of release take the same letters:

```
O1.91        a build published before the renumbering, which states 1.91
2021-04-02   a build that states no version, by its UTC publication date
2021-04-02a  a second build published that day
0.1.57b      an early-access build by the wiki's name for it, `0.` and the
             version it states or the wiki gives it (`O1.57` -> `0.1.57`)
```

The game was renumbered on 6 November 2025 and its new series restarted at
`1.00`, so the old series' `1.91` would otherwise share a name space with the
new one's. Every old-series build takes the `O`, 2.x included, so no future
new-series build can collide with one.

All seven labels the table held when this was written already fit, and `1.20`
already had exactly `['', 'a']`, so this writes down what was being done rather
than changing it.

## Why the shape is enforced and the sequence is not

The **shape** is checked wherever a label is recorded: `1.20A`, `1.20a1` and
`1.201a` are refused, because each is a name somebody would read as a different
build than the one they meant.

The **sequence** is offered by :func:`next_label` and not enforced, and that is
deliberate. **The un-lettered build of a release may be missing while a lettered
one is held** -- a capture can be lost, or the builds can arrive out of order
from a recovery. Requiring the un-lettered build to exist first would refuse a
label to a build that really is the second of its release, on the grounds that
the first one is not here.
"""

from __future__ import annotations

import re
from collections.abc import Iterable

#: The prefix an old-series release carries: `O1.91`.
OLD_SERIES = "O"

#: The prefix an early-access release carries: `0.1.57`, the wiki's name for a
#: build stating `1.57` before the renumbering.
EARLY_ACCESS = "0."

#: What a release may be: `1.20`, `O1.91`, `0.1.57`, or a date, `2021-04-02`.
RELEASE = re.compile(rf"{OLD_SERIES}?\d+\.\d+|0\.\d+\.\d+|\d{{4}}-\d{{2}}-\d{{2}}")

#: A release, then a single lower-case letter or none: `1.20a`, `2021-04-02b`.
LABEL = re.compile(rf"^({RELEASE.pattern})([a-z]?)$")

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


def before_renumbering_series(release: str) -> bool:
    """Whether a release is named in a series before the renumbering: `O1.91`,
    `0.1.57` or a date. The date alone does not say which side of the
    renumbering it fell; :func:`core.store.sweep.before_renumbering` asks that."""
    return release.startswith((OLD_SERIES, EARLY_ACCESS)) or "-" in release


def stated_form(release: str) -> str:
    """The version a release's build (or a lettered label's) states about itself: `1.91` for `O1.91`
    and for `0.1.91`, the release itself otherwise."""
    if release.startswith(EARLY_ACCESS) and release.count(".") == 2:
        return release.removeprefix(EARLY_ACCESS)
    return release.removeprefix(OLD_SERIES)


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
        f"`O1.91`, `0.1.57` or `2021-04-02`, and the builds after the first take a single "
        f"lower-case letter -- `1.20a`, `1.20b`. The hash is what identifies a "
        f"capture; this is what people call it."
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
    if not RELEASE.fullmatch(release):
        raise InvalidLabel(
            f"{release!r} is not a release. A release is `<major>.<minor>`, "
            f"like `1.20`, optionally prefixed `{OLD_SERIES}`, an early-access "
            f"`0.1.57`, or a date like `2021-04-02`, with no letter on it."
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
