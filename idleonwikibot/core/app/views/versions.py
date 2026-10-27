"""The builds the archive holds, as releases and as choices for a picker."""

from __future__ import annotations

import string
from dataclasses import dataclass

from idleonwikibot.core.app.views.common import picker_versions
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.entry import Artefact, VersionEntry


@dataclass(frozen=True, slots=True)
class Release:
    """One base version and every capture of it, newest build first.

    The front page listed 49 flat rows in a table designed for seven. Grouping
    them is not a presentation convenience: the groups are the game's own. Every
    hotfix's bundle states its base version -- measured across the whole
    archive, 28 of 49 labels agree with their bundle via the suffix and none
    disagree -- so `1.20`, `1.20a` and `1.20b` really are three builds of one
    release, and saying so is saying what the data says.
    """

    #: `1.20`, the base the labels share.
    base: str
    #: Its captures, newest build first.
    captures: list[VersionEntry]

    @property
    def newest(self) -> VersionEntry:
        return self.captures[0]

    @property
    def count(self) -> int:
        return len(self.captures)


def _base_of(label: str) -> str:
    """`1.20b` -> `1.20`; anything else is its own base.

    The trailing letters only. A label the scheme does not fit -- a bare hash,
    from a capture nobody has named -- groups alone rather than being forced
    under a neighbour: a wrong grouping would claim two builds are one
    release.
    """
    stripped = label.rstrip(string.ascii_lowercase)
    return stripped if stripped and stripped != label else label


def releases(archive: Archive) -> list[Release]:
    """Every capture, grouped by release, newest release first.

    Build order throughout, never capture order -- see `picker_versions`,
    which is the app's one answer to what order a list of captures is in.
    """
    ordered = picker_versions(archive)
    grouped: dict[str, list[VersionEntry]] = {}
    for entry in ordered:
        grouped.setdefault(_base_of(entry.label), []).append(entry)
    return [Release(base=base, captures=rows) for base, rows in grouped.items()]


@dataclass(frozen=True, slots=True)
class VersionChoice:
    """One archived label, and what its capture can actually serve.

    `--version` names an archived build, so the form offers the labels rather
    than a free text box. What each one *holds* goes
    with them, because "1.19 has no rules.json" is a real answer to "why did
    that run fail", and reading it off the form is cheaper than finding out from
    a run that took four minutes to say so.
    """

    label: str
    #: `bundle+pak`, or `-`. The inputs a capture kept.
    inputs: str
    #: Which of the four derived artefacts it holds, by name.
    holds: tuple[str, ...]
    #: True for the one a bare command would pick.
    newest: bool = False

    @property
    def summary(self) -> str:
        held = ", ".join(self.holds) or "no artefacts"
        return f"{self.inputs}; {held}"


def version_choices(archive: Archive) -> list[VersionChoice]:
    """Every archived label, newest build first, with what it can serve.

    Newest **first** and flagged, because Rule 4 makes the newest capture what a
    bare command means -- so the list and the default have to agree, or the form
    says one thing and the command it builds does another.
    """
    ordered = picker_versions(archive)
    out: list[VersionChoice] = []
    for index, entry in enumerate(ordered):
        version = archive.open(entry)
        out.append(
            VersionChoice(
                label=entry.label,
                inputs=version.inputs(),
                holds=tuple(a.value for a in Artefact if version.holds(a)),
                newest=index == 0,
            )
        )
    return out
