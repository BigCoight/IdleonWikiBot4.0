"""Ask the game's own functions about an account the game has loaded itself.

:mod:`harness.run` hands a formula the save's tables; here the game starts first:
its start-up scene, its cloud-save reader and the scripts of the map the character
stands on fill every cache a formula reads (``load_game.js``). An account is a save
file and a list of changes to it, so a bonus is tried by giving it to the account
and starting again, never by answering for the game.

**What nothing supplied is named, not zero.** :attr:`Loaded.absent` lists the
attributes, server values and host answers a call asked for and nothing held; an
answer with one is not a check.
"""

from __future__ import annotations

import json
import subprocess
import tempfile
from collections.abc import Sequence
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field, replace
from pathlib import Path

from pydantic import TypeAdapter

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.written_code import Fix, Written
from idleonwikibot.core.harness.inject import ACCESSOR, BLOCK, receivers, scope_offset
from idleonwikibot.core.harness.run import TIMEOUT, TOLD, Broken, engine_holders, node
from idleonwikibot.core.save.dating import GAME_VERSION, accepted_versions, taken_at
from idleonwikibot.models._core.plain_values import Shipped
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.declared_sections import value_of
from idleonwikibot.repos._core.version import Version

RUNNER = Path(__file__).resolve().parent / "loaded_runner.js"

#: How many accounts are started at once, unless a run says otherwise. Each is one process and about 1 GB.
AT_ONCE = bot_parameter(4, why="how many games run at once, for a machine in use")

#: The game counts time in thousandths of a second.
MILLISECONDS = bot_parameter(1000, why="JavaScript's clock, against the save's seconds")

#: What the bundle touches of a browser before it defines its functions.
BROWSER = ["document", "navigator", "location", "screen", "history", "localStorage", "sessionStorage", "indexedDB", "performance", "Image", "Audio", "XMLHttpRequest", "WebSocket", "fetch", "firebase", "Howl", "Howler", "HowlerGlobal", "Sound", "pako", "openfl", "saveAs", "steam", "requestAnimationFrame", "cancelAnimationFrame", "addEventListener", "removeEventListener", "alert", "AudioContext", "WebGLRenderingContext", "HTMLElement", "Element", "Node", "Event", "CustomEvent", "URL", "Blob", "FileReader", "getComputedStyle", "matchMedia", "devicePixelRatio", "innerWidth", "innerHeight", "$jscomp"]


#: The first step of a change to a server variable, which the game reads again on every map.
SERVER = "servervars"


@dataclass(frozen=True, slots=True)
class Change:
    """One value of the loaded account set by hand: ``("Research", 7, 9)`` to 12."""

    path: tuple[str | int, ...]
    value: Json

    @property
    def server_place(self) -> tuple[str, int] | None:
        """The server variable and the place in its list, for a path that starts at :data:`SERVER`."""
        if self.path[0] != SERVER:
            return None
        _, name, at = self.path
        return str(name), int(at)


@dataclass(frozen=True, slots=True)
class Account:
    """A save, and what is changed on it before the game goes to the map."""

    save: dict[str, Json]
    #: Server variables, by name; the save's own win over them.
    server: dict[str, Json] = field(default_factory=dict)
    who: int = 0
    changes: tuple[Change, ...] = ()
    #: Timed buffs switched on, by talent.
    buffs: tuple[int, ...] = ()

    def but(self, *changes: Change, **saved: Json) -> Account:
        """This account with more changes, and with entries of its save replaced."""
        return replace(self, changes=self.changes + changes, save={**self.save, **saved})


@dataclass(frozen=True, slots=True)
class Ask:
    """One question: a named function, the player-info screen of one skill, a value the game holds, or a piece of its code."""

    name: str
    function: str = ""
    arguments: tuple[Json, ...] = ()
    screen: int | None = None
    #: The place of a held value: an attribute, then the steps inside it.
    held: tuple[str | int, ...] = ()
    #: A piece of the game's code, whole letters and all (:mod:`core.extract.written_code`), for what no named function answers.
    code: str = ""
    #: What the piece's own variables hold, by name; ``this`` among them.
    given: dict[str, Json] = field(default_factory=dict)
    #: Every random number while it runs, or None for the fixed sequence.
    random: float | None = None
    #: Ask this many times, the random number moving evenly from 0 to 1, and answer the average.
    draws: int = 0
    #: Work finished totals out again instead of reading the map they are kept in.
    fresh: bool = False
    #: Bring back every named call the answer was made of, with its value.
    terms: bool = False

    def as_job(self) -> dict[str, Json]:
        job: dict[str, Json] = {
            "name": self.name,
            "function": self.function,
            "args": list(self.arguments),
            "fresh": self.fresh,
            "terms": self.terms,
        }
        if self.screen is not None:
            job["screen"] = self.screen
        if self.held:
            job["held"] = list(self.held)
        if self.code:
            job["code"] = self.code
            job["given"] = self.given
        if self.random is not None:
            job["random"] = self.random
        if self.draws:
            job["draws"] = self.draws
        return job


@dataclass(frozen=True, slots=True)
class Loaded:
    """What the game answered on one account."""

    name: str
    value: Json = None
    threw: str = ""
    missing: bool = False
    absent: tuple[str, ...] = ()
    terms: dict[str, Json] = field(default_factory=dict)

    @property
    def usable(self) -> bool:
        return not self.missing and not self.threw and not self.absent


@dataclass(frozen=True, slots=True)
class _Payload:
    answers: tuple[Loaded, ...]


_Answers = TypeAdapter(_Payload)

#: JSON values, read from their text: a map of them, and any one.
ENTRIES = TypeAdapter(dict[str, Json])
VALUE: TypeAdapter[Json] = TypeAdapter(Json)


class LoadedGame:
    """One build, ready to be started on any number of accounts."""

    def __init__(self, source: bytes, version: Version) -> None:
        self._version = version
        self.at_once = AT_ONCE
        tree = parse(source)
        self.source = source
        self.accepts = max(accepted_versions(tree))
        self.job: dict[str, Json] = {
            "inject": scope_offset(tree, source),
            "accessor": ACCESSOR,
            "prefix": BLOCK,
            "receivers": [*sorted(receivers(tree, source))],
            "engineHolders": [*engine_holders(tree, source)],
            "browser": [*BROWSER],
        }
        self.starts: Json = value_of(version, Shipped, "_gameattributes").values
        self.scenes: dict[str, Json] = {str(ID): name for ID, name in version.scene_names().items()}

    def fixed(self, fixes: Sequence[Fix]) -> LoadedGame:
        """The same build with pieces of its code replaced, to see what a proposed fix does."""
        source = Written(self.source.decode("utf-8")).fixed(list(fixes))
        found = LoadedGame(source.encode("utf-8"), self._version)
        found.at_once = self.at_once
        return found

    def ask(self, accounts: Sequence[Account], calls: Sequence[Ask]) -> list[dict[str, Loaded]]:
        """Every question on every account, each account a game started afresh.

        Raises:
            Broken: If the game could not be started on one of them.
        """
        with tempfile.TemporaryDirectory() as scratch:
            bundle = Path(scratch) / "N.js"
            bundle.write_bytes(self.source)

            def one(at: int, account: Account) -> dict[str, Loaded]:
                path = Path(scratch) / f"job-{at}.json"
                job: dict[str, Json] = {
                    **self.job,
                    "bundle": str(bundle),
                    "load": self._load(account),
                    "calls": [call.as_job() for call in calls],
                }
                path.write_text(json.dumps(job), encoding="utf-8")
                return _run(path)

            with ThreadPoolExecutor(self.at_once) as pool:
                return list(pool.map(one, range(len(accounts)), accounts))

    def _load(self, account: Account) -> dict[str, Json]:
        moment = taken_at(account.save)
        if moment is None:
            raise Broken("the save does not say when it was taken")
        served = account.save.get("servervars") or {}
        held = ENTRIES.validate_json(served if isinstance(served, str) else json.dumps(served))
        for change in account.changes:
            if change.server_place is not None:
                name, at = change.server_place
                listed = held[name]
                if not isinstance(listed, list):
                    raise Broken(f"the server variable {name} is no list")
                held[name] = [*listed[:at], change.value, *listed[at + 1 :]]
        return {
            "save": account.save,
            "server": {**account.server, **held, GAME_VERSION: self.accepts},
            "starts": self.starts,
            "scenes": self.scenes,
            "now": moment.timestamp() * MILLISECONDS,
            "who": account.who,
            "changes": [{"path": list(one.path), "value": one.value} for one in account.changes if one.server_place is None],
            "buffs": list(account.buffs),
        }


def _run(job: Path) -> dict[str, Loaded]:
    finished = subprocess.run(  # noqa: S603 -- this project's runner and job file
        [node(), str(RUNNER), str(job)], capture_output=True, timeout=TIMEOUT, check=False
    )
    if finished.returncode != 0:
        raise Broken(finished.stderr.decode("utf-8", "replace")[-TOLD:] or "no output")
    return {one.name: one for one in _Answers.validate_json(finished.stdout).answers}
