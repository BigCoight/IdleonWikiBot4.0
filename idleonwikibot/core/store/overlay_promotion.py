"""Move what a merged branch already built into the shared folder, so the main checkout's update reruns none of it.

A worktree writes its builds into its overlay (:mod:`idleonwikibot.paths`), with a run record in each. A step is
taken over only where the record that would result makes it stand by the update's own rule
(:func:`steps.why_run`): the code recorded is this checkout's, and every step it reads was taken over with it or is
the one it read. A step whose output was written again after it finished, by a command run on its own, is left: the
record no longer says which code wrote it. Everything not taken over stays in the overlay, and is listed.

``latest/`` is never moved: it is a checkout's tracked copy, which the update writes again from the build's folder.
"""

from __future__ import annotations

import os
from collections.abc import Iterator
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

from idleonwikibot.core.export.find_index import INDEX_FILE
from idleonwikibot.core.export.run import PROBLEMS, REPLACED, SOURCES
from idleonwikibot.core.store.step_outputs import take_over
from idleonwikibot.core.store.steps import LOGS, RECORD, Record, Step, why_run
from idleonwikibot.core.store.update import CHANGELOG, EXPORT, LATEST, WIKI_CHANGES


@dataclass
class Promoted:
    """What became of one build's overlay."""

    label: str
    #: The steps taken over, in the order they run.
    taken: list[str] = field(default_factory=list)
    #: The steps left in the overlay, each with why.
    left: dict[str, str] = field(default_factory=dict)
    #: The files no step taken over wrote, still in the overlay.
    remaining: int = 0


@dataclass(frozen=True)
class Overlay:
    """One build in a branch's overlay, and the same build in the shared folder.

    Attributes:
        root: The branch's overlay.
        shared: The shared generated folder.
        label: The build.
        steps: The build's steps as this checkout's code declares them, writing under ``shared``.
    """

    root: Path
    shared: Path
    label: str
    steps: list[Step]

    @property
    def folder(self) -> Path:
        return self.root / "exported" / self.label

    def beneath(self, path: Path) -> Path:
        """The overlay's copy of a path of the shared folder."""
        return self.root / path.relative_to(self.shared)

    def written(self, step: Step) -> tuple[Path, ...]:
        """Everything ``step`` writes under the shared folder: its declared outputs, and what it writes over in place."""
        folder = self.shared / "exported" / self.label
        beside: tuple[Path, ...] = ()
        if step.name == EXPORT:
            beside = tuple(folder / one for one in (*REPLACED, SOURCES, PROBLEMS, INDEX_FILE))
        elif step.name in (CHANGELOG, WIKI_CHANGES):
            stored = (self.root / "history" / "changes").glob(f"*__{self.label}.json")
            beside = tuple(self.shared / one.relative_to(self.root) for one in sorted(stored))
        return (*step.outputs, *beside)

    def promote(self, dry_run: bool = False) -> Promoted:
        """Take over every step that stands, in the order they run; with ``dry_run``, only say which would be."""
        found = Promoted(self.label)
        theirs, ours = Record.load(self.folder), Record.load(self.shared / "exported" / self.label)
        moved: list[Path] = []
        for step in self.steps:
            if step.name == LATEST:
                continue
            why = self._refused(step, theirs, ours)
            if why is not None:
                found.left[step.name] = why
                continue
            entry = theirs.steps[step.name]
            if not dry_run:
                # A run that dies between the move and the record leaves the step to run again.
                ours.steps.pop(step.name, None)
                ours.save()
                for output in self.written(step):
                    if not any(output.is_relative_to(one) for one in moved):
                        take_over(output, self.beneath(output))
                        moved.append(output)
                del theirs.steps[step.name]
                theirs.save()
            ours.steps[step.name] = entry
            if not dry_run:
                ours.save()
            found.taken.append(step.name)
        own = self.folder / LOGS, self.folder / RECORD
        found.remaining = sum(not any(one.is_relative_to(other) for other in own) for one in files_of(self.folder))
        return found

    def _refused(self, step: Step, theirs: Record, ours: Record) -> str | None:
        """Why ``step`` stays in the overlay, or None where it stands once taken over."""
        entry = theirs.steps.get(step.name)
        finished = theirs.finished(step.name)
        if entry is None or finished is None:
            return "not finished on the branch"
        after = Record(ours.path, {**ours.steps, step.name: entry})
        why = why_run(step, after, set(), set())
        if why is not None:
            return why
        later = self._written_after(step, datetime.fromisoformat(finished).timestamp())
        return f"{later.name} was written again after it finished" if later is not None else None

    def _written_after(self, step: Step, moment: float) -> Path | None:
        """A file of ``step``'s that is newer than its finish and is no other step's to write."""
        mine = self.written(step)
        names = [one.name for one in self.steps]
        others = [
            self.beneath(theirs)
            for other in self.steps if other.name != step.name
            for theirs in self.written(other) for one in mine
            if theirs.is_relative_to(one) and (theirs != one or names.index(other.name) > names.index(step.name))
        ]
        for output in mine:
            for file in files_of(self.beneath(output)):
                if file.stat().st_mtime > moment and not any(file.is_relative_to(one) for one in others):
                    return file
        return None


def files_of(path: Path) -> Iterator[Path]:
    """``path`` where it is a file, else every file beneath it."""
    if path.is_file():
        yield path
    for folder, _folders, names in os.walk(path):
        for name in names:
            yield Path(folder) / name


def builds_in(root: Path) -> list[str]:
    """The builds a branch's overlay holds a run record for."""
    return sorted(one.parent.name for one in (root / "exported").glob(f"*/{RECORD}"))
