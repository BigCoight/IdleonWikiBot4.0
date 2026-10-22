"""A build's update as an ordered list of steps that resumes where a run stopped.

Each :class:`Step` names the earlier steps whose output it reads and the code it
runs. A run record beside the build's export (``exported/<label>/_run.json``)
notes each step finished and the digest of its code. Running again:

* skips a step whose record is finished, whose code digest matches and whose
  inputs are the ones it last read;
* runs a step that never finished, whose code changed, or that reads a step
  which ran again since;
* ``redo`` forces the named steps, and every step reading them follows.

**A step's failure ends that step, never the run.** A step reading a failed or
skipped step is skipped and says which one; every other step still runs, and
the run ends with one summary.

**A crash leaves the last good output, never half of one.** Each output a step
declares is moved aside before it runs and put back if it fails; a run that
died part way finds the moved-aside copy on the next start and restores it
before anything else.
"""

from __future__ import annotations

import contextlib
import json
import os
import shutil
import time
import traceback
from collections.abc import Callable, Iterable
from dataclasses import dataclass, field
from datetime import UTC, datetime
from enum import Enum
from pathlib import Path
from typing import Any

from idleonwikibot.core.store.fingerprint import code_digest

#: The run record's file in a build's export folder.
RECORD = "_run.json"

#: Each step's printed output, one log per step, beside the record.
LOGS = "_run"

#: The suffix an output carries while its step runs.
ASIDE = ".previous"

#: A code scope covering every file of the package, the command line and the
#: wiki code included.
WHOLE = (".",)


class Outcome(Enum):
    DONE = "done"
    #: Finished on an earlier run with the same code and inputs.
    KEPT = "kept"
    FAILED = "failed"
    SKIPPED = "skipped"
    #: Ran, and refused to write because the build is not clean.
    HELD = "held"


class Hold(Exception):
    """Raised by a step that ran and will not write: the build is not clean."""


@dataclass(frozen=True)
class Step:
    """One step of a build's update.

    Attributes:
        name: What the summary and ``--redo`` call it.
        run: Does the work; returns a one-line account, or raises. Its printed
            output goes to the step's log.
        reads: Earlier steps whose output it needs: it is skipped while one of
            them has never finished, and runs again when one ran again.
        wants: Earlier steps it reads where they exist: it runs again when one
            ran again, and runs without them.
        code: The package folders or files its code lives in (relative to the
            package; :data:`WHOLE` for all of it). ``()`` is every file a build
            step imports (:func:`fingerprint.code_digest`).
        outputs: What it writes, each moved aside while it runs.
        skip: A reason it does not run this time, chosen by the caller.
        covers: Later steps whose work this one also does: they are recorded
            finished with it.
    """

    name: str
    run: Callable[[], str | None]
    reads: tuple[str, ...] = ()
    wants: tuple[str, ...] = ()
    code: tuple[str, ...] = ()
    outputs: tuple[Path, ...] = ()
    skip: str | None = None
    covers: tuple[str, ...] = ()

    def digest(self) -> str:
        return code_digest(only=self.code)


@dataclass
class Done:
    """One step's line in the summary."""

    name: str
    outcome: Outcome
    said: str = ""
    seconds: float = 0.0

    def render(self) -> str:
        took = f" ({self.seconds:.0f}s)" if self.seconds >= 1 else ""
        return f"  {self.name:<16} {self.outcome.value:<8} {self.said}{took}".rstrip()


@dataclass
class Record:
    """The run record: each step's last finish, code digest and inputs."""

    path: Path
    steps: dict[str, dict[str, Any]] = field(default_factory=dict)

    @classmethod
    def load(cls, folder: Path) -> Record:
        path = folder / RECORD
        try:
            found = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            found = {}
        return cls(path, dict(found.get("steps", {})))

    def finished(self, name: str) -> str | None:
        """When ``name`` last finished, or None if it never did."""
        one = self.steps.get(name, {})
        return one.get("finished") if one.get("outcome") == Outcome.DONE.value else None

    def note(self, step: Step, outcome: Outcome, said: str, inputs: dict[str, str | None]) -> None:
        if outcome is Outcome.DONE:
            entry: dict[str, Any] = {
                "outcome": outcome.value,
                "finished": _now(),
                "code": step.digest(),
                "inputs": inputs,
                "said": said,
            }
        else:
            # A failed or held step keeps no finish: the next run starts it again.
            entry = {"outcome": outcome.value, "said": said, "at": _now()}
        self.steps[step.name] = entry
        self.save()

    def cover(self, step: Step, by: str) -> None:
        """Record ``step`` finished by ``by``, with ``by``'s finish as its input."""
        self.steps[step.name] = {
            "outcome": Outcome.DONE.value,
            "finished": self.steps[by]["finished"],
            "code": step.digest(),
            "inputs": {one: self.finished(one) for one in (*step.reads, *step.wants)},
            "said": f"done by {by}",
        }
        self.save()

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        partial = self.path.with_name(self.path.name + ".partial")
        partial.write_text(
            json.dumps({"steps": self.steps}, indent=1, sort_keys=True) + "\n",
            encoding="utf-8",
            newline="\n",
        )
        os.replace(partial, self.path)


def _now() -> str:
    # Microseconds, so two steps finishing in one second still order.
    return datetime.now(UTC).isoformat()


def why_run(step: Step, record: Record, ran: set[str], redo: set[str]) -> str | None:
    """Why ``step`` runs now, or None when its last finish still stands."""
    if step.name in redo:
        return "asked for again"
    entry = record.steps.get(step.name, {})
    if record.finished(step.name) is None:
        return "not finished before" if entry else "first run"
    if entry.get("code") != step.digest():
        return "its code changed"
    for one in (*step.reads, *step.wants):
        if one in ran or entry.get("inputs", {}).get(one) != record.finished(one):
            return f"{one} ran again"
    return None


def run_steps(
    steps: Iterable[Step],
    folder: Path,
    redo: Iterable[str] = (),
    progress: Callable[[str], None] = lambda _: None,
) -> list[Done]:
    """Run ``steps`` in order for one build, and say what each did.

    Args:
        steps: The build's steps, in the order they run.
        folder: The build's export folder, which holds the record and the logs.
        redo: Step names to run whatever their record says.
        progress: Called with each step's name as it starts.

    Raises:
        KeyError: If ``redo`` names no step.
    """
    steps = list(steps)
    names = {one.name for one in steps}
    unknown = sorted(set(redo) - names)
    if unknown:
        raise KeyError(f"no step is named {', '.join(unknown)}; the steps are {', '.join(one.name for one in steps)}")
    record = Record.load(folder)
    covered = {name: one.name for one in steps for name in one.covers}
    ran: set[str] = set()
    unavailable: dict[str, str] = {}
    done: list[Done] = []
    for step in steps:
        if step.name in covered and covered[step.name] in ran and step.name not in redo:
            done.append(Done(step.name, Outcome.DONE, f"done by {covered[step.name]}"))
            ran.add(step.name)
            continue
        missing = next((one for one in step.reads if one in unavailable), None)
        if missing is not None:
            unavailable[step.name] = f"needs {missing}"
            done.append(Done(step.name, Outcome.SKIPPED, f"needs {missing} ({unavailable[missing]})"))
            continue
        why = why_run(step, record, ran, set(redo))
        if why is None:
            done.append(Done(step.name, Outcome.KEPT, f"finished {record.finished(step.name)}"))
            continue
        if step.skip is not None:
            # Output already on disk stands for the steps after, recorded or not.
            kept = record.finished(step.name)
            on_disk = bool(step.outputs) and all(one.exists() for one in step.outputs)
            if kept is None and not on_disk:
                unavailable[step.name] = step.skip
            said = step.skip + (f"; the output of {kept} stands" if kept else "; the output on disk stands" if on_disk else "")
            done.append(Done(step.name, Outcome.SKIPPED, said))
            continue
        progress(step.name)
        started = time.monotonic()
        outcome, said = _attempt(step, folder)
        took = time.monotonic() - started
        inputs = {one: record.finished(one) for one in (*step.reads, *step.wants)}
        record.note(step, outcome, said, inputs)
        if outcome is Outcome.DONE:
            ran.add(step.name)
            for name in step.covers:
                one = next(other for other in steps if other.name == name)
                record.cover(one, step.name)
        else:
            unavailable[step.name] = outcome.value
        done.append(Done(step.name, outcome, f"{why}; {said}" if said else why, took))
    return done


def _attempt(step: Step, folder: Path) -> tuple[Outcome, str]:
    """Run one step with its outputs moved aside, and put them back if it fails."""
    for output in step.outputs:
        restore(output)
        if output.exists():
            output.rename(_aside(output))
    log = folder / LOGS / f"{step.name.replace(' ', '-')}.log"
    log.parent.mkdir(parents=True, exist_ok=True)
    try:
        with log.open("w", encoding="utf-8") as out, contextlib.redirect_stdout(out):
            said = step.run() or ""
    except Hold as held:
        _roll_back(step.outputs)
        return Outcome.HELD, str(held)
    except Exception as error:  # noqa: BLE001 -- a step's failure is reported and the run goes on
        with log.open("a", encoding="utf-8") as out:
            out.write(traceback.format_exc())
        _roll_back(step.outputs)
        return Outcome.FAILED, f"{type(error).__name__}: {error} (log: {log})"
    for output in step.outputs:
        _remove(_aside(output))
    return Outcome.DONE, said


def restore(output: Path) -> bool:
    """Put back the copy a step that died left aside; True if there was one."""
    aside = _aside(output)
    if not aside.exists():
        return False
    _remove(output)
    aside.rename(output)
    return True


def _roll_back(outputs: tuple[Path, ...]) -> None:
    for output in outputs:
        _remove(output)
        aside = _aside(output)
        if aside.exists():
            aside.rename(output)


def _aside(output: Path) -> Path:
    return output.with_name(output.name + ASIDE)


def _remove(path: Path) -> None:
    """Remove one declared output, never following a link."""
    if path.is_symlink() or path.is_file():
        path.unlink()
    elif path.is_dir():
        shutil.rmtree(path)


def seed(steps: Iterable[Step], folder: Path, names: Iterable[str], said: str) -> None:
    """Record ``names`` finished now, for steps another command has just done."""
    record = Record.load(folder)
    for step in steps:
        if step.name in names:
            record.note(step, Outcome.DONE, said, {one: record.finished(one) for one in (*step.reads, *step.wants)})


def render(done: list[Done]) -> list[str]:
    """The summary's step lines."""
    return [one.render() for one in done]
