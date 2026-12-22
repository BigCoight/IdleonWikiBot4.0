"""Builds repositories for one version, each once, its dependencies first; a cycle is an error naming it."""

from __future__ import annotations

from typing import TYPE_CHECKING, Protocol

from idleonwikibot.core.extract.errors import Carried
from idleonwikibot.core.logic import new_account
from idleonwikibot.repos._core.reads import Reads, note_repository, recording
from idleonwikibot.repos._core.version import Version

if TYPE_CHECKING:
    from idleonwikibot.repos._core.base import AnyRepository


class DependencyCycle(Carried):
    """Repositories depend on each other in a loop."""

    def __init__(self, chain: list[str]) -> None:
        self.chain = chain
        super().__init__("Repository dependency cycle: " + " -> ".join(chain))


class Kept(Protocol):
    """Where built repositories are kept between processes (:mod:`core.export.kept_repositories`)."""

    def restore(self, repository: type[AnyRepository]) -> AnyRepository | None:
        """The repository as it was built, or None where it must be built."""

    def keep(self, built: AnyRepository) -> None:
        """Keep a repository just built."""


class Loader:
    """Builds repositories in dependency order, once each per version."""

    def __init__(self, version: Version) -> None:
        self.version = version
        self._built: dict[type[AnyRepository], AnyRepository] = {}
        self._building: list[str] = []
        #: What each built repository read: its dependencies, sections and code facts.
        self.repo_reads: dict[str, Reads] = {}
        #: Where repositories are taken from instead of built, and kept once built; None builds each.
        self.kept: Kept | None = None

    @classmethod
    def for_version(cls, version: Version) -> Loader:
        """Reuse one loader per version, so repositories are shared not rebuilt."""
        existing = version.loader
        if isinstance(existing, cls):
            return existing
        loader = cls(version)
        version.loader = loader
        return loader

    def get[R: AnyRepository](self, repo_cls: type[R]) -> R:
        """Return the built instance of ``repo_cls``, building it if needed.

        Raises:
            DependencyCycle: If the repository is already being built further up
                this call, with the whole chain in the message.
        """
        name = repo_cls.__name__
        note_repository(name)
        held = self._built.get(repo_cls)
        if isinstance(held, repo_cls):
            return held

        if name in self._building:
            raise DependencyCycle([*self._building, name])
        restored = self._restored(repo_cls)
        if isinstance(restored, repo_cls):
            return restored
        self._building.append(name)
        own = Reads()
        try:
            with recording(own), new_account.recording(boundary=True) as filled:
                instance = repo_cls(self.version)
                for attribute, dependency in repo_cls.dependencies().items():
                    setattr(instance, attribute, self.get(dependency))
                for attribute, dependency in repo_cls.optional_dependencies().items():
                    present = dependency(self.version).sections_present()
                    setattr(instance, attribute, self.get(dependency) if present else None)
                instance.build()
            for term in filled:
                self.version.problem(new_account.filled_problem(name, term))
        finally:
            self._building.pop()
            self.repo_reads[name] = own

        self._built[repo_cls] = instance
        if self.kept is not None:
            self.kept.keep(instance)
        return instance

    def _restored(self, repo_cls: type[AnyRepository]) -> AnyRepository | None:
        """The instance kept from an earlier build, its problems recorded as its own; None where it must be built."""
        if self.kept is None:
            return None
        self._building.append(repo_cls.__name__)
        try:
            found = self.kept.restore(repo_cls)
        finally:
            self._building.pop()
        if found is not None:
            self._built[repo_cls] = found
        return found

    def built(self) -> list[AnyRepository]:
        """Everything built so far, in the order it finished building."""
        return list(self._built.values())

    @property
    def building(self) -> list[str]:
        """The repositories being built now, outermost first, by class name."""
        return list(self._building)
