"""What to call a build, worked out rather than typed.

Every capture used to be named by hand -- ``update --label 1.20`` -- and the
help text said it had to be, because *"the game reads its version from the
server, so nothing in the bundle supplies one"*. **That was false and this
module is the measurement that disproved it.**

`RANDOlist` carries the release banner and the banner names the version:
`Summer_Event_v1.19`. Measured across the whole archive, 2026-08-29:

```
49 captures: 21 exact, 28 agree via hotfix suffix, 0 state nothing, 0 ambiguous
```

Every capture states a version; not one states a wrong one; and no bundle has
two rows matching the pattern, so the single answer is never a coin toss.
:mod:`core.store.stated_version` does the reading, and Task 32 built it for the
recovery sweep where it was the only evidence a filename could be checked
against. Nothing else used it. This is what it turns on (decision 174).

## What the bundle cannot tell us, and what follows from that

**The hotfix letter.** `1.20b`'s bundle states `1.20`, exactly as `1.20`'s does,
and it is right to -- `1.20b` *is* 1.20 plus a hotfix, and the letter is a human
annotation. So the base version is read and the letter is inferred from what the
archive already holds: `1.20`, `1.20a`, `1.20b` present means the next is
`1.20c`.

**That inference is a claim about order**, and it is only sound when builds
arrive in the order they shipped. `update` reads the *installed* build, which is
by definition the newest thing Steam has, so the claim holds there and the name
is assigned with nothing typed and nothing confirmed.

It does **not** hold for a build extracted out of order -- a recovered one. So
`sweep` and `recover` keep capturing under the hash with `--no-label`, and
`archive capture` **refuses to letter** rather than guessing (decision 175):
a wrong letter puts a build in the wrong place in `versions.toml`, whose file
order is the build order the changelog reads, so it silently reorders what came
before what. Naming it is one typed argument; un-naming it is not possible.
"""

from __future__ import annotations

import string
from dataclasses import dataclass

from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.stated_version import agrees_with, stated_version

#: The hotfix letters, in the order they are handed out. The game has never gone
#: past `f` (1.00 ran to 1.00f, seven builds), so running out is theoretical --
#: but it is checked rather than assumed, because silently reusing `a` would
#: file two builds under one name in the one directory with no second copy.
LETTERS = string.ascii_lowercase


class CannotName(Exception):
    """The build's name cannot be derived, and the reason is worth reading.

    Raised rather than returning a guess. Every caller turns this into a message
    naming the one argument that settles it, because a person who knows which
    build this is can say so in a word, and nothing here can.
    """


@dataclass(frozen=True, slots=True)
class Name:
    """A derived label, and the evidence behind it."""

    #: What to call it.
    label: str
    #: The version the bundle states about itself, or None if no row said one.
    stated: str | None
    #: True when a hotfix letter was added to the stated version.
    lettered: bool = False

    def render(self) -> str:
        """One line saying what was derived and on what evidence."""
        if self.stated is None:
            return f"named {self.label} (the build states no version)"
        if self.lettered:
            return (
                f"named {self.label}: the build states {self.stated}, which is "
                f"already captured, so this is the next hotfix of it"
            )
        return f"named {self.label}: the build states {self.stated}"


def existing_labels(archive: Archive) -> set[str]:
    """Every name anything in the archive knows about.

    The **union** of the register and the version table, not either alone.
    Decision 93 says the table lists only captures that have a hash, so the two
    normally agree -- but they are written by different acts (`record` appends a
    row, `register` writes the index), and a name is "taken" if *either* has it.

    Erring towards taken is the safe direction here and the asymmetry is the
    point: refusing to hand out a name that turns out to be free costs one typed
    argument, while handing out one that is not free files two builds under one
    name in the directory with no second copy.
    """
    from_register = {entry.label for entry in archive.entries() if entry.label}
    from_table = {row.label for row in archive.versions.rows() if row.label}
    return from_register | from_table


def next_letter(base: str, taken: set[str]) -> str:
    """The next unused hotfix letter for a base version.

    `1.20`, `1.20a`, `1.20b` taken gives `1.20c`. Walked rather than counted:
    counting how many labels start with the base would give `1.20c` for a set
    missing `1.20a`, which would file the build under a name that claims to come
    after one that does not exist.

    Raises:
        CannotName: If every letter is taken, which has never happened and is
            checked anyway rather than wrapping round to a name already in use.
    """
    for letter in LETTERS:
        if f"{base}{letter}" not in taken:
            return f"{base}{letter}"
    raise CannotName(
        f"Every hotfix letter from {base}a to {base}z is already captured. "
        f"Name this build yourself with --version."
    )


def derive(archive: Archive, rows: object, *, letter: bool) -> Name:
    """What to call a build, from what the build says about itself.

    Args:
        archive: To see which names are already taken.
        rows: The `RANDOlist` section, as the extractor produced it.
        letter: Whether a hotfix letter may be assigned when the stated version
            is already captured. True only for `update`, which reads the
            installed build and therefore knows it is the newest thing there is.
            False everywhere else, where the order is not known and a letter
            would be a guess about sequence -- see the module docstring.

    Raises:
        CannotName: If the build states no version, or if it states one that is
            already captured and ``letter`` is False. Both messages name the
            argument that settles it.
    """
    stated = stated_version(rows)
    if stated is None:
        raise CannotName(
            "This build states no version of its own -- no RANDOlist row "
            "matches the release-banner pattern -- so there is nothing to "
            "derive a name from.\n"
            "Name it yourself with --version, or capture it under its hash "
            "with --no-label."
        )

    taken = existing_labels(archive)
    if stated not in taken:
        return Name(label=stated, stated=stated)

    if not letter:
        siblings = sorted(name for name in taken if agrees_with(name, stated))
        raise CannotName(
            f"This build states {stated}, and the archive already holds "
            f"{', '.join(siblings)}.\n"
            f"So it is a hotfix of {stated} and nothing here can tell which "
            f"one: the bundle states the base version and never the letter, "
            f"and lettering an out-of-order capture would put it in the wrong "
            f"place in the build sequence the changelog reads.\n"
            f"Name it yourself:\n"
            f"    --version {next_letter(stated, taken)}\n"
            f"or file it under its hash and name it later:\n"
            f"    --no-label"
        )
    return Name(label=next_letter(stated, taken), stated=stated, lettered=True)


__all__ = ["CannotName", "LETTERS", "Name", "derive", "existing_labels", "next_letter"]
