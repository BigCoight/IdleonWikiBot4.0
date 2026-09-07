"""Waiting for a build another run is already doing, instead of doing it twice.

Re-deriving a capture is 145 seconds and 124 MB. The app's run lock is the app's
alone -- a ``changelog`` typed in a terminal neither takes it nor is seen by it
-- so the ordinary patch-day sequence, run it in a terminal and open the app to
watch, has both processes extracting, exporting and deciphering the same bundle
at once. Measured on 1.20d: **198 s alone against 253 s side by side**, and the
second copy of the work is renamed over and thrown away.

**This is not a lock, and a lock was ruled out for reasons that still hold.** An
exclusive one makes the second run wait the whole build or refuse, and refusing
is what the page offering the comparison exists not to do. What is here instead
is weaker on purpose and cannot deadlock: a run that finds a build already in
flight watches it, and a run that finds none builds. Nobody is ever refused, and
a follower never waits on itself.

**A follower shows the leader's own progress.** The heartbeat carries the step
the build is on, so the app reports *"extracting the archived bundle"* from the
other process rather than sitting on a spinner. That is the whole of what the
page was getting out of doing the work again.

**Liveness is a heartbeat and never a process id.** The directory name carries
the pid of the run that made it, and pids are reused -- which is why
:func:`rederived_build.part_builds` reports abandoned builds rather than
clearing them. Worse, ``os.kill(pid, 0)`` is not a liveness test on Windows:
CPython implements it with ``TerminateProcess``, so asking whether a process is
alive would end it. A file a live run keeps touching answers the question
without asking the operating system anything, and it stops the instant the
process does -- so a follower whose leader dies notices in :data:`STALE_AFTER`
seconds and builds, rather than waiting out a build that is not happening.
"""

from __future__ import annotations

import json
import os
import threading
import time
from dataclasses import dataclass
from pathlib import Path

from idleonwikibot.core.store.rederived_build import BUILDING
from idleonwikibot.core.store.rederived_cache import Progress, complete, stale

#: Written inside a build's own directory, never inside an entry. Removed before
#: the build takes the entry's name, so nothing an entry holds came from here.
HEARTBEAT = "building-now.json"

#: How often a build says it is still alive. Frequent because it is one small
#: write, and because the number below is measured from it.
BEAT = 1.0

#: How long without a beat before a follower stops believing in a build.
#:
#: **Thirty seconds, and the number is a measurement rather than a margin.** The
#: beat comes from a thread, which stops beating whenever something holds the
#: GIL: `tree_sitter.Parser.parse` over the 25 MB bundle is one C call that
#: **runs 6.5 s and lets the beat thread tick once**, and the pipeline parses
#: twice -- once to extract and once to decipher. At five seconds a follower
#: arriving mid-parse read a live build as a dead one and started its own,
#: which is the whole fault this module exists to fix.
#:
#: **This is what bounds the cost of following, and the bound is still a win.**
#: A follower whose leader really has died waits this out, plus
#: :data:`GONE_AFTER`, and then builds: 198 + 32 = 230 s, against the **253 s**
#: two runs take side by side today. So following is faster than duplicating
#: even when it goes wrong, and 198 s when it does not.
STALE_AFTER = 30.0

#: How often a follower looks. Short enough that it stops within a moment of the
#: entry appearing, which is the wait this exists to remove.
LOOK_EVERY = 0.25

#: How long a beat must be **unreadable** -- not merely old -- before a follower
#: concludes the build is gone.
#:
#: **One failed read is not an answer.** A reader arriving while the beat is
#: being written can come back with nothing: the file is briefly replaced, and
#: on Windows another process holding it open can refuse the read outright. Two
#: measured runs gave up at 1.3 s that way, with a live leader beating beside
#: them. Looking again costs a quarter of a second and being wrong costs 145,
#: so a single miss is ridden out and only a run of them counts.
GONE_AFTER = 2.0


@dataclass(frozen=True, slots=True)
class Beat:
    """What a build last said about itself."""

    #: The progress line the build is on, in its own words.
    said: str
    #: Seconds since it was written, by this machine's clock.
    age: float


class Heartbeat:
    """Say, once a second, that this process is still building.

    A thread rather than a call in each pipeline stage: what a follower needs to
    know is whether the run is alive, and a stage that takes 108 seconds says
    nothing for 108 seconds. The thread is a daemon and dies with the process,
    which is exactly the signal wanted -- a heartbeat that outlived its build
    would keep a follower waiting for nothing.

    Use as a context manager. On the way out the file is removed, because the
    directory it is in is about to be renamed into the entry, and an entry holds
    four artefacts and a stamp.
    """

    def __init__(self, into: Path, said: str = "starting") -> None:
        self.path = into / HEARTBEAT
        self._said = said
        self._stop = threading.Event()
        self._thread = threading.Thread(target=self._run, daemon=True)

    def say(self, said: str) -> None:
        """Record the step the build has reached, for a follower to report."""
        self._said = said
        self._write()

    def _write(self) -> None:
        # **Written aside and renamed over.** `write_text` truncates first, so a
        # follower reading in that window gets an empty file, decides there is
        # no beat, and starts its own 145 seconds -- a race with a tiny window
        # and a large cost, and the entry check only samples once.
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            aside = self.path.with_suffix(f".{os.getpid()}.part")
            aside.write_text(
                json.dumps({"said": self._said, "pid": os.getpid()}),
                encoding="utf-8",
            )
            os.replace(aside, self.path)
        except OSError:
            # A heartbeat nobody can write is a build nobody follows, which is
            # the behaviour this module is an improvement on. It is never a
            # reason to fail a build that is otherwise going fine.
            pass

    def _run(self) -> None:
        while not self._stop.wait(BEAT):
            self._write()

    def __enter__(self) -> Heartbeat:
        self._write()
        self._thread.start()
        return self

    def __exit__(self, *_: object) -> None:
        self._stop.set()
        self._thread.join(timeout=BEAT * 2)
        self.path.unlink(missing_ok=True)


def in_flight(work: Path) -> list[Path]:
    """Every directory a run is building this capture into, newest first.

    Only the building ones. :func:`rederived_build.beside` also names the
    directory a finished build displaced, and that one is on its way out rather
    than on its way in.

    **A build can be gone by the time it is asked about**, and the moment it is
    most likely to go is the moment a follower is watching hardest: finishing is
    a rename of this directory onto the entry's name. So one that disappears
    between the listing and the question is dropped rather than raised on -- the
    caller is about to find the entry there instead.
    """
    parent = work.parent
    if not parent.is_dir():
        return []
    wanted = f"{work.name}.{BUILDING}-"
    found: list[tuple[float, Path]] = []
    for one in parent.iterdir():
        if not one.name.startswith(wanted):
            continue
        try:
            if one.is_dir() and not one.is_symlink():
                found.append((one.stat().st_mtime, one))
        except OSError:
            continue
    return [one for _, one in sorted(found, key=lambda pair: pair[0], reverse=True)]


def beating(build: Path) -> Beat | None:
    """What a build in flight last said, or ``None`` if it has said nothing."""
    path = build / HEARTBEAT
    try:
        age = time.time() - path.stat().st_mtime
        said = json.loads(path.read_text(encoding="utf-8")).get("said", "building")
    except (OSError, ValueError):
        return None
    return Beat(said=str(said), age=age)


def live(work: Path, mine: Path | None = None) -> Beat | None:
    """The freshest beat from any other run's build of this capture.

    Args:
        work: The entry's own name, whose siblings are the builds.
        mine: This run's own build directory, which is never followed. A run
            waiting on itself is the deadlock a lock would have introduced.
    """
    beats = [
        beat
        for one in in_flight(work)
        if one != mine and (beat := beating(one)) is not None
    ]
    fresh = [beat for beat in beats if beat.age <= STALE_AFTER]
    return min(fresh, key=lambda beat: beat.age) if fresh else None


def follow(work: Path, label: str, progress: Progress) -> bool:
    """Wait for a build already in flight, reporting what it says as it goes.

    Returns:
        True when the entry appeared and this run has nothing to do. False when
        there was nothing to follow, or what there was stopped beating -- in
        which case the caller builds, exactly as it would have without this.
    """
    if live(work) is None:
        return False
    progress(
        f"{label}: another run is already re-deriving this build, so this one "
        f"waits for it rather than doing the same work twice"
    )
    said = ""
    missing_since: float | None = None
    while True:
        if complete(work) and stale(work) is None:
            progress(f"{label}: the other run finished it, reading what it wrote")
            return True
        beat = live(work)
        if beat is not None:
            missing_since = None
            if beat.said != said:
                said = beat.said
                progress(f"{label}: the other run is {said}")
        else:
            # Nothing readable this time. A build that has really stopped stays
            # unreadable, and one whose beat was mid-write does not.
            missing_since = missing_since or time.monotonic()
            if time.monotonic() - missing_since > GONE_AFTER:
                progress(
                    f"{label}: the other run stopped without finishing, "
                    f"so this one builds it"
                )
                return False
        time.sleep(LOOK_EVERY)
