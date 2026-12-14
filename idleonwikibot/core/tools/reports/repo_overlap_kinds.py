"""The kinds of overlap between two repositories, and what a sweep records of one."""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass
from enum import StrEnum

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


#: How much of a field's values must be whole rows of another repository before
#: the pair is called embedded. Not 100%: `EnemyRepo.mapData` carries a map on
#: 115 rows and `None` on the rest, and a field that is absent where it does not
#: apply is the ordinary case rather than a partial embedding.
EMBEDDED_THRESHOLD = 0.95
