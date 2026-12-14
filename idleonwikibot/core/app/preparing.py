"""Slow values a page needs, made once in the background instead of inside a request.

Some of what a page reads takes seconds the first time and nothing after: a
build's bundle parsed (about ten seconds), a section's column evidence (about
four), a build's rule browser (about two). A request that made one of these
itself would hang the page for that long. :func:`ready` makes it in a thread
instead and waits only briefly; when the value is not ready by then it raises
:class:`Preparing`, which the server answers with a page saying what is being
prepared that reloads itself -- or, from ``/api``, a 202 the page's script
asks again on.

**Only a request is answered "preparing".** Inside :func:`answering` -- the
server wraps every request in it -- a value not made within :data:`WAIT`
raises :class:`Preparing`. A making that **holds the interpreter** -- a
bundle's parse runs in C and holds it for seconds, so no other thread runs --
is started a moment after the ask that wanted it, which answers "preparing" at
once and is sent first. Anywhere else -- a command, a test -- :func:`ready`
waits for the value, as a plain call would.

**How far a making is, is shown against how long the last one took.** A
family remembers its last making's seconds (the caller's estimate before the
first), and a making names the step it is on with :func:`step`; the
"preparing" page draws both as a bar.

**One value per family is held.** A family is one kind of value: a parsed
bundle is about a gigabyte, so asking for another build's replaces the one
held, as the capture view always has. A making that fails is forgotten, so the
next ask tries again, and the failure is raised to the ask that finds it.
"""

from __future__ import annotations

import threading
import time
from collections.abc import Callable, Hashable, Iterator
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass, field
from typing import Any

from idleonwikibot.core.extract.errors import Carried

#: How long a request waits for a value already being made.
WAIT = 0.5

#: How long a making waits before it starts, so the "preparing" answer that
#: asked for it is sent first.
DELAY = 0.3

_in_request: ContextVar[bool] = ContextVar("in_request", default=False)


@contextmanager
def answering() -> Iterator[None]:
    """Mark the code inside as answering a request: :func:`ready` will not wait long."""
    token = _in_request.set(True)
    try:
        yield
    finally:
        _in_request.reset(token)


class Preparing(Carried):
    """The value is being made; ask again shortly."""

    def __init__(self, what: str, elapsed: float = 0.0, expected: float = 0.0, stage: str = "") -> None:
        super().__init__(what)
        self.what = what
        self.elapsed = elapsed
        self.expected = expected
        self.stage = stage

    def progress(self) -> dict[str, Any]:
        """How far the making is, for the page's bar: never full before it is done."""
        fraction = min(0.95, self.elapsed / self.expected) if self.expected else None
        return {
            "fraction": fraction,
            "elapsed": round(self.elapsed),
            "left": max(0, round(self.expected - self.elapsed)) if self.expected else None,
            "stage": self.stage,
        }


@dataclass
class _Family:
    key: Hashable | None = None
    value: Any = None
    done: threading.Event = field(default_factory=threading.Event)
    error: BaseException | None = None
    started: float = field(default_factory=time.monotonic)
    #: The step the making is on, as it last said.
    stage: str = ""


_lock = threading.Lock()
_families: dict[str, _Family] = {}

#: How long each family's last making took, in seconds.
_took: dict[str, float] = {}

#: The family the current thread is making, for :func:`step`.
_making = threading.local()


def _make(name: str, family: _Family, make: Callable[[], Any], delay: float) -> None:
    time.sleep(delay)
    _making.family = family
    family.started = time.monotonic()
    try:
        family.value = make()
        _took[name] = time.monotonic() - family.started
    except BaseException as error:  # noqa: BLE001 - handed to whoever asks next
        family.error = error
    finally:
        family.done.set()
        _making.family = None


def step(text: str) -> None:
    """Name the step the value being made in this thread is on; nothing elsewhere."""
    family = getattr(_making, "family", None)
    if family is not None:
        family.stage = text


def ready[T](
    family: str,
    key: Hashable,
    what: str,
    make: Callable[[], T],
    *,
    holds: bool = False,
    expected: float = 0.0,
) -> T:
    """The value for ``key``, made once in the background.

    Args:
        family: The kind of value. One per family is held.
        key: Which one: a build's label, with whatever else it depends on.
        what: What is being made, in the reader's words, for the page.
        make: Makes the value. Called once per key, in its own thread.
        holds: True when ``make`` holds the interpreter for long stretches.
        expected: Seconds a making takes, until one has been timed.

    Raises:
        Preparing: Inside :func:`answering`, when the value is still being made.
        BaseException: Whatever ``make`` raised, once; the next ask makes again.
    """
    request = _in_request.get()
    with _lock:
        held = _families.get(family)
        started = held is None or held.key != key
        if started:
            held = _families[family] = _Family(key)
            delay = DELAY if request and holds else 0.0
            threading.Thread(
                target=_make, args=(family, held, make, delay), name=f"prepare-{family}", daemon=True
            ).start()
    assert held is not None
    if request and ((started and holds) or not held.done.wait(WAIT)):
        elapsed = time.monotonic() - held.started
        raise Preparing(what, max(0.0, elapsed), _took.get(family, expected), held.stage)
    held.done.wait()
    if held.error is not None:
        with _lock:
            if _families.get(family) is held:
                del _families[family]
        raise held.error
    value: T = held.value
    return value


def forget(family: str) -> None:
    """Drop the held value of ``family``, so the next ask makes it again."""
    with _lock:
        _families.pop(family, None)


__all__ = ["DELAY", "WAIT", "Preparing", "answering", "forget", "ready", "step"]
