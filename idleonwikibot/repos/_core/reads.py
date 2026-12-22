"""What a piece of work read: repositories, sections and code facts.

A page is built by asking for repositories; a repository is built from sections
and from code facts. Recording those asks while a page builds says which pages a
change in one repository, section or fact can reach, and which of them read a
fact that failed.

**Nothing here knows what a wiki page is.** A recorder is installed around a
piece of work with :func:`recording`; the reading code calls :func:`note` and
costs nothing when no recorder is installed.
"""

from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass, field


@dataclass
class Reads:
    """Everything one piece of work asked for."""

    repositories: set[str] = field(default_factory=set)
    sections: set[str] = field(default_factory=set)
    #: A code fact by name, and whether the build holds a record of it.
    facts: dict[str, bool] = field(default_factory=dict)
    #: What else it read, each as :mod:`repos._core.read_inputs` names it: a file by its place, the
    #: build's label, a walk of the registry. For a stored result's key; :meth:`as_json` leaves them out.
    inputs: set[str] = field(default_factory=set)

    def merge(self, other: Reads) -> None:
        self.repositories |= other.repositories
        self.sections |= other.sections
        self.inputs |= other.inputs
        for name, found in other.facts.items():
            self.facts[name] = self.facts.get(name, True) and found

    def as_json(self) -> dict[str, object]:
        return {
            "repositories": sorted(self.repositories),
            "sections": sorted(self.sections),
            "facts": dict(sorted(self.facts.items())),
        }

    @classmethod
    def from_json(cls, data: dict[str, object]) -> Reads:
        repositories = data.get("repositories")
        sections = data.get("sections")
        facts = data.get("facts")
        return cls(
            set(map(str, repositories)) if isinstance(repositories, list) else set(),
            set(map(str, sections)) if isinstance(sections, list) else set(),
            {str(k): bool(v) for k, v in facts.items()} if isinstance(facts, dict) else {},
        )


_current: ContextVar[Reads | None] = ContextVar("reads", default=None)


@contextmanager
def recording(into: Reads | None) -> Iterator[Reads | None]:
    """Record the asks made inside the block into ``into``; ``None`` stops recording inside it."""
    token = _current.set(into)
    try:
        yield into
    finally:
        _current.reset(token)


def note_repository(name: str) -> None:
    reads = _current.get()
    if reads is not None:
        reads.repositories.add(name)


def note_section(name: str) -> None:
    reads = _current.get()
    if reads is not None:
        reads.sections.add(name)


def note_fact(name: str, found: bool) -> None:
    reads = _current.get()
    if reads is not None:
        reads.facts[name] = reads.facts.get(name, True) and found


def note_input(name: str) -> None:
    """Record an input that is no repository, section or fact, as :mod:`repos._core.read_inputs` names it."""
    reads = _current.get()
    if reads is not None:
        reads.inputs.add(name)
