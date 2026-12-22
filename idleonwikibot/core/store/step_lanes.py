"""Steps run side by side: each as soon as what it reads has settled, its output to a log of its own.

A step that keeps nothing in memory for the steps after it runs in a process of its own (:attr:`Step.apart`).
The rest share one thread here, in order, since they hand each other what they read. A step started while
another runs or could run takes a part of the machine only (:data:`~core.extract.workers.SHARE`), so the
workers of several steps together stay within its cores and memory.
"""

from __future__ import annotations

import io
import os
import sys
import threading
import time
from collections.abc import Callable
from concurrent.futures import (
    FIRST_COMPLETED,
    Future,
    ProcessPoolExecutor,
    ThreadPoolExecutor,
    wait,
)
from pathlib import Path
from typing import TextIO

from idleonwikibot.core.extract.workers import SHARE
from idleonwikibot.core.store.steps import Outcome, Run, Step, attempt
from idleonwikibot.overrides.constants import bot_parameter

#: How many steps run in processes of their own at once.
LANES = bot_parameter(3, why="the steps an update has ready at once at its widest")

#: The parts the machine is split into while steps run side by side.
PARTS = bot_parameter(3, why="the steps running at once, each given an equal part")


class _Own(threading.local):
    """The log each thread prints to, where it has one."""

    log: TextIO | None = None


class PerThread(io.TextIOBase):
    """Standard output that sends what a thread prints to that thread's own log, where it has one."""

    def __init__(self, shared: TextIO) -> None:
        self.shared = shared
        self._own = _Own()

    def log_to(self, log: TextIO | None) -> None:
        self._own.log = log

    def _target(self) -> TextIO:
        return self.shared if self._own.log is None else self._own.log

    def write(self, text: str) -> int:
        return self._target().write(text)

    def flush(self) -> None:
        self._target().flush()

    def isatty(self) -> bool:
        return self._target().isatty()


def run_side_by_side(steps: list[Step], run: Run, progress: Callable[[str], None]) -> None:
    """Run ``steps``, each once everything it waits for has settled.

    Args:
        steps: The build's steps, in the order they are listed.
        run: Decides which of them run and records how each ended.
        progress: Called with each step's name as it starts.
    """
    running: dict[Future[tuple[Outcome, str]], tuple[Step, str, float]] = {}
    here = PerThread(sys.stdout)
    before, sys.stdout = sys.stdout, here
    try:
        with ProcessPoolExecutor(LANES, max_tasks_per_child=1) as apart, ThreadPoolExecutor(1) as thread:
            waiting = list(steps)
            while waiting or running:
                waiting = _start_ready(waiting, run, running, progress, apart, thread, here)
                if not running:
                    continue
                for future in wait(running, return_when=FIRST_COMPLETED).done:
                    step, why, began = running.pop(future)
                    outcome, said = _ended(future, step)
                    run.finish(step, outcome, said, why, time.monotonic() - began)
    finally:
        sys.stdout = before


def _start_ready(
    waiting: list[Step], run: Run, running: dict[Future[tuple[Outcome, str]], tuple[Step, str, float]],
    progress: Callable[[str], None], apart: ProcessPoolExecutor, thread: ThreadPoolExecutor, here: PerThread,
) -> list[Step]:
    """Settle or start every step of ``waiting`` that waits for nothing; the steps still waiting."""
    ready: list[tuple[Step, str]] = []
    left: list[Step] = []
    busy = any(step.apart is None for step, _why, _began in running.values())
    for step in waiting:
        if run.waits(step):
            left.append(step)
            continue
        why = run.why(step)
        if why is None:
            # Settled without running: a step that waited for it is looked at on the next pass.
            continue
        if step.apart is None and busy:
            left.append(step)
            continue
        busy = busy or step.apart is None
        ready.append((step, why))
    for step, why in ready:
        progress(step.name)
        part = PARTS if len(ready) + len(running) > 1 else 1
        if step.apart is not None:
            future = apart.submit(_in_process, step.name, step.apart, step.outputs, run.folder, part)
        else:
            future = thread.submit(_in_thread, step, run.folder, part, here)
        running[future] = (step, why, time.monotonic())
    return left


def _in_process(name: str, work: Callable[[], str | None], outputs: tuple[Path, ...], folder: Path, part: int) -> tuple[Outcome, str]:
    os.environ[SHARE] = str(part)
    return attempt(name, work, outputs, folder)


def _in_thread(step: Step, folder: Path, part: int, here: PerThread) -> tuple[Outcome, str]:
    held = os.environ.get(SHARE)
    os.environ[SHARE] = str(part)
    try:
        return attempt(step.name, step.run, step.outputs, folder, here.log_to)
    finally:
        here.log_to(None)
        if held is None:
            os.environ.pop(SHARE, None)
        else:
            os.environ[SHARE] = held


def _ended(future: Future[tuple[Outcome, str]], step: Step) -> tuple[Outcome, str]:
    """How a step ended; a process that died left its outputs aside, which are put back."""
    error = future.exception()
    if error is None:
        return future.result()
    step.put_back()
    return Outcome.FAILED, f"{type(error).__name__}: {error}"
