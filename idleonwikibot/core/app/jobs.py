"""Long work runs as a background job: one at a time, with progress, cancel and a log.

A request that starts work returns at once with the job's id; the page follows
the job over server-sent events (``/api/jobs/<id>/events``) and draws its bar
from the progress the command reports through :mod:`core.cli.progress`. A
reload reattaches: the job lives in this process, not in the request that
started it.

**One at a time.** Two runs writing the same files conflict, so a job asked for
while another runs waits in a queue, and the page says what it waits behind.
**``update`` never waits**: it is refused while any job runs or waits, naming
it. An ``update`` that started later than it was asked for could read a Steam
install that changed in the meantime; one that starts when asked reads the
install the person was looking at.

**Every job is a subprocess** (:mod:`app.child`): a crash takes down a child,
not the server, cancelling ends the child's whole process tree, and the command
line a job shows is the argv it runs.

**Every job keeps a log**, ``<log root>/<YYYYmmdd-HHMMSS>-<title>.log``, of
which the newest :data:`app.child.KEPT_LOGS` are kept. Each finished job adds one line to
the run log (``generated/runs.jsonl``) naming its log and how it ended. The
progress lines a command prints for the app are read here and are not written
to the log.
"""

from __future__ import annotations

import json
import re
import subprocess
import threading
import time
from collections import deque
from collections.abc import Sequence
from dataclasses import dataclass, field
from datetime import datetime
from enum import StrEnum
from pathlib import Path
from typing import Any

from idleonwikibot.core.app import child
from idleonwikibot.core.cli.progress import MARKER
from idleonwikibot.paths import REPO_ROOT

#: How many of a job's lines are held in memory for a page that attaches. The
#: log file holds every line; a page attaching to a longer job starts here and
#: links the file.
LINES_HELD = 5000

#: Jobs that are refused rather than queued while anything runs or waits.
NEVER_QUEUED = frozenset({"update"})


class Status(StrEnum):
    """Where a job is. The last three are final."""

    QUEUED = "queued"
    RUNNING = "running"
    DONE = "done"
    FAILED = "failed"
    CANCELLED = "cancelled"


FINAL = frozenset({Status.DONE, Status.FAILED, Status.CANCELLED})


class Refused(Exception):
    """A job that may not wait was asked for while another runs or waits."""


def now() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


@dataclass(eq=False)
class Job:
    """One piece of background work and everything a page shows about it."""

    id: str
    #: What the page calls it: a command's name, ``label check``, ``tests``.
    title: str
    argv: tuple[str, ...]
    #: The argv as a person would type it.
    command_line: str
    log_path: Path
    status: Status = Status.QUEUED
    queued: str = field(default_factory=now)
    started: str | None = None
    ended: str | None = None
    exit_code: int | None = None
    elapsed: float | None = None
    #: The last progress the command reported; empty until it reports.
    progress: dict[str, Any] = field(default_factory=dict)
    #: The newest :data:`LINES_HELD` lines; ``first`` is the index of the first.
    lines: list[str] = field(default_factory=list)
    first: int = 0
    #: Bumped on every change, so a follower can wait for the next one.
    version: int = 0
    process: subprocess.Popen[str] | None = None
    cancel_asked: bool = False

    @property
    def line_count(self) -> int:
        return self.first + len(self.lines)

    @property
    def final(self) -> bool:
        return self.status in FINAL

    def summary(self) -> dict[str, Any]:
        """What a page needs about the job, as JSON-ready data."""
        return {
            "id": self.id,
            "title": self.title,
            "command": self.command_line,
            "status": self.status.value,
            "queued": self.queued,
            "started": self.started,
            "ended": self.ended,
            "exit_code": self.exit_code,
            "elapsed": self.elapsed,
            "progress": self.progress,
            "lines": self.line_count,
            "log": self.log_path.name,
        }


@dataclass(frozen=True, slots=True)
class Update:
    """What changed in a job since a follower last looked."""

    lines: list[str]
    #: The index of ``lines[0]``. Above the follower's cursor when the lines
    #: before it are no longer held.
    start: int
    version: int
    job: dict[str, Any]
    final: bool


def _slug(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-") or "job"


class Jobs:
    """The queue and the one worker that empties it.

    Thread-safe: every request thread and the worker share one condition, and a
    follower waits on it for the next change rather than polling.
    """

    def __init__(self, log_root: Path, run_log: Path, cwd: Path = REPO_ROOT) -> None:
        self.log_root = log_root
        self.run_log = run_log
        self.cwd = cwd
        self._changed = threading.Condition()
        self._jobs: dict[str, Job] = {}
        self._queue: deque[Job] = deque()
        self._current: Job | None = None
        self._worker: threading.Thread | None = None

    # ------------------------------------------------------------------
    # asking

    def submit(
        self, title: str, argv: Sequence[str], command_line: str
    ) -> Job:
        """Queue a job and start the worker if it is idle.

        Raises:
            Refused: For a job in :data:`NEVER_QUEUED` while another runs or
                waits, naming what it would wait behind.
        """
        with self._changed:
            busy = [one for one in (self._current, *self._queue) if one is not None]
            if title in NEVER_QUEUED and busy:
                raise Refused(
                    f"{title} does not wait in the queue: {busy[0].command_line} "
                    f"is {busy[0].status.value} (since {busy[0].started or busy[0].queued}). "
                    f"Started later than asked, it could read a game install that "
                    f"changed in the meantime. Run it when the queue is empty."
                )
            job = Job(
                id=self._new_id(title),
                title=title,
                argv=tuple(argv),
                command_line=command_line,
                log_path=Path(),
            )
            job.log_path = self.log_root / f"{job.id}.log"
            self._jobs[job.id] = job
            self._queue.append(job)
            self._changed.notify_all()
            if self._worker is None or not self._worker.is_alive():
                self._worker = threading.Thread(target=self._work, name="jobs", daemon=True)
                self._worker.start()
            return job

    def cancel(self, job_id: str) -> Job:
        """Cancel a waiting job, or end a running one with its process tree.

        Raises:
            KeyError: For a job this process does not hold.
        """
        with self._changed:
            job = self._jobs[job_id]
            if job.status is Status.QUEUED:
                self._queue.remove(job)
                job.status, job.ended = Status.CANCELLED, now()
                self._touch(job)
                return job
            if job.status is not Status.RUNNING:
                return job
            job.cancel_asked = True
            process = job.process
        if process is not None:
            child.kill(process)
        return job

    # ------------------------------------------------------------------
    # reading

    def get(self, job_id: str) -> Job:
        """A job this process holds. Raises KeyError otherwise."""
        with self._changed:
            return self._jobs[job_id]

    def current(self) -> Job | None:
        with self._changed:
            return self._current

    def waiting(self) -> list[Job]:
        with self._changed:
            return list(self._queue)

    def held(self) -> list[Job]:
        """Every job this process holds, newest first."""
        with self._changed:
            return list(reversed(self._jobs.values()))

    def follow(self, job_id: str, cursor: int, seen: int, timeout: float) -> Update:
        """The lines from ``cursor`` on, once the job has changed past ``seen``.

        Waits up to ``timeout`` for a change; returns what there is either way,
        so a follower can send a keep-alive.

        Raises:
            KeyError: For a job this process does not hold.
        """
        with self._changed:
            job = self._jobs[job_id]
            self._changed.wait_for(lambda: job.version != seen or job.final, timeout)
            start = max(cursor, job.first)
            return Update(
                lines=job.lines[start - job.first :],
                start=start,
                version=job.version,
                job=job.summary(),
                final=job.final,
            )

    def recent_runs(self, limit: int = 20) -> list[dict[str, Any]]:
        """The run log's last ``limit`` entries, newest first."""
        return child.recent_runs(self.run_log, limit)

    # ------------------------------------------------------------------
    # the worker

    def _new_id(self, title: str) -> str:
        base = f"{datetime.now():%Y%m%d-%H%M%S}-{_slug(title)}"
        found, n = base, 1
        while found in self._jobs or (self.log_root / f"{found}.log").exists():
            n += 1
            found = f"{base}-{n}"
        return found

    def _touch(self, job: Job) -> None:
        """Mark a change and wake every follower. The caller holds the lock."""
        job.version += 1
        self._changed.notify_all()

    def _work(self) -> None:
        while True:
            with self._changed:
                if not self._queue:
                    self._worker = None
                    return
                job = self._queue.popleft()
                self._current = job
                job.status, job.started = Status.RUNNING, now()
                self._touch(job)
            try:
                self._run(job)
            finally:
                with self._changed:
                    self._current = None
                    self._touch(job)

    def _add(self, job: Job, line: str) -> None:
        with self._changed:
            job.lines.append(line)
            if len(job.lines) > LINES_HELD:
                dropped = len(job.lines) - LINES_HELD
                del job.lines[:dropped]
                job.first += dropped
            self._touch(job)

    def _run(self, job: Job) -> None:
        """Run one job to its end, writing its log and its run-log line."""
        self.log_root.mkdir(parents=True, exist_ok=True)
        child.prune(self.log_root, child.KEPT_LOGS - 1)
        clock = time.monotonic()
        with job.log_path.open("w", encoding="utf-8") as log:
            first = f"$ {job.command_line}"
            log.write(first + "\n")
            self._add(job, first)
            try:
                exit_code = self._stream(job, log)
            except OSError as error:
                exit_code = -1
                said = f"error: could not start: {error}"
                log.write(said + "\n")
                self._add(job, said)
            elapsed = round(time.monotonic() - clock, 2)
            if job.cancel_asked:
                status = Status.CANCELLED
            else:
                status = Status.DONE if exit_code == 0 else Status.FAILED
            last = f"[exit {exit_code}, {elapsed:.1f}s, {status.value}]"
            log.write(last + "\n")
        self._add(job, last)
        # Recorded before the job reads as ended, so whatever sees it ended
        # also finds its line in the run log.
        job.exit_code, job.elapsed, job.ended = exit_code, elapsed, now()
        self._record(job, status)
        with self._changed:
            job.status = status
            self._touch(job)

    def _stream(self, job: Job, log: Any) -> int:
        """Start the child and copy its output until it ends; its exit code."""
        process = child.start(job.argv, self.cwd)
        with self._changed:
            job.process = process
            cancelled_early = job.cancel_asked
        if cancelled_early:
            child.kill(process)
        assert process.stdout is not None
        try:
            for raw in process.stdout:
                line = raw.rstrip("\n")
                if line.startswith(MARKER):
                    self._progress(job, line[len(MARKER) :])
                    continue
                log.write(line + "\n")
                log.flush()
                self._add(job, line)
        finally:
            process.stdout.close()
            code = process.wait()
            with self._changed:
                job.process = None
        return code

    def _progress(self, job: Job, payload: str) -> None:
        try:
            reported = json.loads(payload)
        except json.JSONDecodeError:
            return
        with self._changed:
            job.progress = reported if isinstance(reported, dict) else {}
            self._touch(job)

    def _record(self, job: Job, status: Status) -> None:
        """Append the job's line to the run log."""
        child.append_run(self.run_log, {
            "started": job.started,
            "elapsed": job.elapsed,
            "exit_code": job.exit_code,
            "command": job.command_line,
            "title": job.title,
            "status": status.value,
            "log": job.log_path.name,
        })


__all__ = [
    "FINAL",
    "LINES_HELD",
    "NEVER_QUEUED",
    "Job",
    "Jobs",
    "Refused",
    "Status",
    "Update",
]
