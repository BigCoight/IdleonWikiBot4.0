"""Readers of ``names/section_indexes/`` and ``names/repo_identity.toml``: a section's entries by name."""

from __future__ import annotations

import inspect
from collections import defaultdict
from dataclasses import dataclass
from functools import lru_cache

from idleonwikibot.repos._core.overrides.loader import CONFIRMED, VERDICTS, load


@lru_cache(maxsize=1)
def shared_index_names() -> frozenset[tuple[str, str]]:
    """``(section, name)`` for every label that claims more than one slot.

    A ragged-section label is worked out from where the game reads the entry,
    so the name it carries is really *the rule that reads this slot*. That is
    good evidence when one rule reads one slot. When one rule reads five --
    `WeeklyBoss.TaskQTY` reads `MapDetails` at 1, 53, 116, 158 and 205 -- the
    label lands on all five, reads as a name for each, and identifies none of
    them. 23 names in the corpus are in that position.

    Written once and read by both the page and the report, because a label the
    page prints and the report calls unknown is worse than either alone.
    """
    claimed: dict[tuple[str, str], int] = {}
    for entry in section_index_names():
        key = (entry.section, entry.name)
        claimed[key] = claimed.get(key, 0) + 1
    return frozenset(key for key, count in claimed.items() if count > 1)


@lru_cache(maxsize=1)
def shared_identities() -> dict[frozenset[str], tuple[str, str]]:
    """Repository pairs whose shared positional key is one subject, by pair.

    Two repositories keyed ``0..N`` share every key the moment they are the same
    length, so the overlap report treats a positional key as evidence of nothing.
    This is the short list of pairs somebody has shown to be more than that,
    each with the subject the index stands for and the evidence for it.

    Keyed by an unordered pair, because which of the two is written first says
    nothing and a caller should not have to guess the order.

    Raises:
        ValueError: If an entry does not name exactly two repositories, or
            states no subject or no evidence. An entry that claims an identity
            without saying what identity is the confident wrong answer this file
            exists to keep out.
    """
    found: dict[frozenset[str], tuple[str, str]] = {}
    for entry in load("repo_identity").get("identity", []):
        names = [str(one) for one in entry.get("repositories", [])]
        subject = str(entry.get("subject", "")).strip()
        evidence = str(entry.get("evidence", "")).strip()
        if len(names) != 2 or not subject or not evidence:
            raise ValueError(
                f"repo_identity: {names or '<no repositories>'} needs exactly two "
                f"repositories, a subject and its evidence"
            )
        found[frozenset(names)] = (subject, evidence)
    return found


@dataclass(frozen=True, slots=True)
class SectionIndex:
    """What one entry of a ragged shipped section holds.

    A section with rows of differing widths has no header, so `HolesInfo[42]`
    is a bare number. What names it is the game reading the same entry
    somewhere that carries a name.
    """

    section: str
    index: int
    name: str
    #: `rule` -- a named rule inside a dispatching function reads it, which is
    #: the game's own word for the slot. `function` -- only the enclosing
    #: function does, which says which system it belongs to. `content` -- the
    #: entry names itself, and a `note` says how. `developer` -- the game's
    #: author said so in `docs/developer-notes.md`, which outranks the other
    #: three and is the only one that can correct them: the rule that reads
    #: `Research[32]` calls it `UpgCost`, and it is the order of the sushi
    #: upgrades.
    evidence: str
    #: `confirmed` by default: writing an entry down at all is a person's act.
    #: A `rejected` one keeps the name that was turned down so nothing proposes
    #: it again, and does not bind.
    verdict: str = CONFIRMED
    note: str = ""
    #: What the entry's first element is, when a repository reads the entry by this
    #: name: a build that moves the entry fails this instead of publishing another
    #: list's values (`core.wiki.index_claims`).
    first: str | int | float | None = None

    @property
    def is_confirmed(self) -> bool:
        return self.verdict == CONFIRMED


@lru_cache(maxsize=1)
def section_index_names() -> tuple[SectionIndex, ...]:
    """Every recorded ragged-section name that still binds, in file order.

    A `rejected` entry is dropped here rather than filtered by every caller:
    the annotator, the question list and the review queue all ask this one
    question, and a name that binds in one of them and not the others is the
    kind of disagreement nobody notices.

    Raises:
        ValueError: If an entry carries an unknown verdict.
    """
    found: list[SectionIndex] = []
    for entry in load("section_indexes").get("entry", []):
        recorded = SectionIndex(
            section=str(entry["section"]),
            index=int(entry["index"]),
            name=str(entry["name"]),
            evidence=str(entry.get("evidence", "")),
            verdict=str(entry.get("verdict", CONFIRMED)),
            note=str(entry.get("note", "")),
            first=entry.get("first"),
        )
        if recorded.verdict not in VERDICTS:
            raise ValueError(
                f"{recorded.section}[{recorded.index}] has verdict "
                f"{recorded.verdict!r}, not one of {'/'.join(VERDICTS)}."
            )
        if recorded.is_confirmed:
            found.append(recorded)
    return tuple(found)


def section_index(section: str, name: str) -> int:
    """The index of the entry of ``section`` that is named ``name``.

    A repository reads its entry by this, so the index lives in
    ``overrides/names/section_indexes/`` alone and a patch that moves it is one edit there.

    Raises:
        KeyError: If no confirmed entry of the section has that name, or more than one does.
    """
    found = [one.index for one in section_index_names() if one.section == section and one.name == name]
    if len(found) != 1:
        raise KeyError(f"{section!r} has {len(found)} entries named {name!r} in section_indexes")
    _NAMED_BY[(section, found[0])].add(_caller())
    return found[0]


#: Each ``(section, index)`` asked for by name, to the modules that asked.
_NAMED_BY: defaultdict[tuple[str, int], set[str]] = defaultdict(set)


def _caller() -> str:
    """The module that asked for an entry: the first frame outside this one."""
    frame = inspect.currentframe()
    while frame is not None and frame.f_code.co_filename == __file__:
        frame = frame.f_back
    module = inspect.getmodule(frame) if frame is not None else None
    return module.__name__ if module is not None else ""


def named_by(section: str, index: int) -> frozenset[str]:
    """The modules that read entry ``index`` of ``section`` by its name, among those imported so far.

    A repository names the entries it reads at import (``section_indexes`` as a module
    constant), so once every repository is imported this is who reads each named entry;
    an entry read by its number alone is in no one's record.
    """
    return frozenset(_NAMED_BY.get((section, index), ()))


def named_in(section: str) -> bool:
    """Whether any imported module reads an entry of ``section`` by its name."""
    return any(key[0] == section for key in _NAMED_BY)


def section_indexes(section: str, *names: str) -> tuple[int, ...]:
    """:func:`section_index` for several names of one section, in the order given."""
    return tuple(section_index(section, name) for name in names)
