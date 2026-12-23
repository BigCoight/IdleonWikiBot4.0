"""Ask the game's own code a list of questions, and bring the answers back.

The Python side of the harness. It decides everything: which bundle, where the
accessor is spliced, what the player's state is, which calls to make. The Node
side (:mod:`harness.runner`, ``runner.js``) loads and runs, and knows nothing
about Idleon.

**One process for many calls.** Loading 24 MB of ``N.js`` and defining every
rule function costs about a second; answering one question costs microseconds.
So the calls are batched into a single job rather than a process apiece -- 283
recorded answers check in one run instead of 283.

**Node is not a dependency of this project and is not treated as one.** It is
looked for, and when it is absent :class:`NoRuntime` says so and names what it
is for. Everything else in this codebase keeps working without it, which is why
this is a tool rather than part of the pipeline.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.harness.bridge import Bridge
from idleonwikibot.core.harness.environment import Environment
from idleonwikibot.core.harness.inject import ACCESSOR, BLOCK, receivers, scope_offset
from idleonwikibot.overrides.constants import bot_parameter

#: The runner, which ships with the package the way the jinja2 templates do.
#: Beside this module rather than spelled out from `PACKAGE_ROOT`. Nothing type
#: checks a `.js` path, so a spelled-out one still resolves after the package
#: moves -- to somewhere that does not exist. Anchoring on `__file__` means the
#: file travels with the module that runs it.
RUNNER = Path(__file__).resolve().parent / "runner.js"

#: How long the whole run may take. Loading the bundle is about a second and
#: every call after that is fast; a minute means something is looping.
TIMEOUT = 300.0


#: How much of what the runner printed an error carries.
TOLD = bot_parameter(800, why="the end of a stack trace, where its cause is")

#: `<name>.engine`, where the name is a whole variable and not a member of another.
ENGINE_READ = re.compile(rb"(?<![\w$.])([A-Za-z_$][\w$]*)\.engine\b")


class NoRuntime(Exception):
    """Node is not installed, so the game's code cannot be run."""


class Broken(Exception):
    """The runner could not load the game, or answered with nonsense."""


@dataclass(frozen=True, slots=True)
class Call:
    """One question for the game."""

    #: A name for the answer, so a caller can match it back up.
    name: str
    #: The rule function, without its `_customBlock_` prefix.
    function: str
    arguments: tuple[Any, ...]


@dataclass(frozen=True, slots=True)
class Answer:
    """What the game's own function returned, and whether it can be trusted.

    ``invented`` is the one to read first. It counts the attributes the stub
    could not supply from the save, and an answer that needed even one of them
    rests on an empty map somebody made up. Those are not checks.
    """

    name: str
    value: Any = None
    #: Set when the function threw. The game's own message.
    threw: str = ""
    #: Set when no function of that name exists in this build.
    missing: bool = False
    invented: int = 0
    #: Reads of the developer's cache that found nothing there. A rule that
    #: memoises fills it itself and this is 0; a rule that only reads it is
    #: answering as the game answers on a cold cache, which is a real answer to
    #: a different question than the recorded one asked.
    cold_cache: int = 0
    #: Every bridge name the call asked the host for, when a bridge was loaded.
    bridge: tuple[str, ...] = ()
    #: Those of them the snapshot could not answer. Each is counted in
    #: :attr:`invented` as well.
    unanswered: tuple[str, ...] = ()

    @property
    def usable(self) -> bool:
        return (
            not self.missing
            and not self.threw
            and self.invented == 0
            and self.cold_cache == 0
        )


@dataclass(frozen=True, slots=True)
class Run:
    """One batch: what the game answered, and what it knows how to answer."""

    answers: tuple[Answer, ...]
    #: Every rule function this build defines. 237 against the corpus's 57.
    functions: tuple[str, ...]
    #: Every attribute the stub had to invent, across the whole run.
    invented: tuple[str, ...]
    #: Every Firestore document, database path and callable function the
    #: host's bridge reached for, when one was loaded.
    reached: tuple[str, ...] = ()

    def by_name(self) -> dict[str, Answer]:
        return {one.name: one for one in self.answers}


def node() -> str:
    """Where Node is.

    Raises:
        NoRuntime: If it is not installed, naming what it would be used for.
    """
    found = shutil.which("node")
    if found is None:
        raise NoRuntime(
            "Node is not on PATH. The harness runs the game's own JavaScript, "
            "so it needs a JavaScript engine; everything else in this project "
            "works without one."
        )
    return found


def engine_holders(tree: Any, source: bytes) -> list[str]:
    """Every scope variable the game reaches its `Engine` instance through.

    Read off the bundle rather than named, and **all** of them rather than the
    first. That was a real defect and an instructive one: the first attempt took
    a single holder, and 308 of 353 recorded calls then threw
    ``Cannot read properties of undefined (reading 'getGameAttribute')``. The
    compiler gives each module its own alias for the same Stencyl class, so the
    41 rule functions on one object reach the engine through ``a`` while the 40
    on another reach it through a different letter entirely.

    Raises:
        Broken: If no rule reads the engine that way, which would mean the
            convention this rests on has gone.
    """
    found: list[str] = []
    for at in ENGINE_READ.finditer(source):
        name = at.group(1).decode("ascii")
        if name in found:
            continue
        node = tree.root_node.descendant_for_byte_range(at.start(1), at.end(1))
        if node is not None and node.type == "identifier":
            found.append(name)
    if not found:
        raise Broken("No `<name>.engine` read anywhere in the bundle.")
    return sorted(found)


def ask(
    source: bytes,
    environment: Environment,
    calls: list[Call],
    warm_up: bool = True,
    bridge: Bridge | None = None,
) -> Run:
    """Run the game's own functions and return what they answered.

    Args:
        source: The game's ``N.js``. Written out beside the job rather than
            passed by path: the installed copy lives *inside* ``app.asar``, and
            that path only resolves under Electron's patched filesystem.
        environment: The player's state and the shipped tables.
        calls: The questions.
        warm_up: Run every call once and throw the answers away first, so that
            the caches the game's own rules fill are filled *by them* before
            anything is measured. Sound because nothing but the game's code
            writes them; off for a test that wants the cold answer.
        bridge: The host's ``firebase.js`` and a snapshot to answer server
            values from. Without one, a rule that asks the host throws.

    Raises:
        NoRuntime: If Node is missing.
        Broken: If the runner could not load the game.
    """
    tree = parse(source)
    job: dict[str, Any] = {
        "inject": scope_offset(tree, source),
        "accessor": ACCESSOR,
        "prefix": BLOCK,
        "receivers": sorted(receivers(tree, source)),
        "engineHolders": engine_holders(tree, source),
        "warmUp": warm_up,
        "calls": [
            {"name": one.name, "function": one.function, "args": list(one.arguments)}
            for one in calls
        ],
        **environment.as_job(),
    }
    if bridge is not None:
        job["bridge"] = bridge.as_job()
    return _invoke(job, source)


def _invoke(job: dict[str, Any], source: bytes) -> Run:
    with tempfile.TemporaryDirectory() as scratch:
        bundle = Path(scratch) / "N.js"
        bundle.write_bytes(source)
        job["bundle"] = str(bundle)
        path = Path(scratch) / "job.json"
        path.write_text(json.dumps(job), encoding="utf-8")
        finished = subprocess.run(  # noqa: S603 -- this project's runner and job file
            [node(), str(RUNNER), str(path)],
            capture_output=True,
            timeout=TIMEOUT,
            check=False,
        )
    if finished.returncode != 0 and not finished.stdout:
        raise Broken(finished.stderr.decode("utf-8", "replace")[-TOLD:] or "no output")
    try:
        payload = json.loads(finished.stdout.decode("utf-8", "replace"))
    except json.JSONDecodeError as problem:
        raise Broken(
            f"the runner did not answer with JSON: "
            f"{finished.stdout[:200]!r} {finished.stderr[-400:]!r}"
        ) from problem
    if "error" in payload:
        raise Broken(str(payload["error"]))
    return Run(
        answers=tuple(
            Answer(
                name=one["name"],
                value=one.get("value"),
                threw=one.get("threw", ""),
                missing=bool(one.get("missing")),
                invented=int(one.get("invented", 0)),
                cold_cache=int(one.get("coldCache", 0)),
                bridge=tuple(one.get("bridge", ())),
                unanswered=tuple(one.get("unanswered", ())),
            )
            for one in payload.get("answers", [])
        ),
        functions=tuple(payload.get("functions", ())),
        invented=tuple(payload.get("invented", ())),
        reached=tuple(payload.get("reached", ())),
    )
