"""Does the loaded game reproduce what a live client answered?

The harness starts the game offline, on a real save, with a host and an engine that
stand in for the real ones. The stand-ins are the risk: get one wrong and the
harness computes something confidently and wrongly. So before it is used to check
anything, it is checked itself, against the 431 answers recorded from a *running*
client in ``tests/fixtures/outside_data/oracle/``.

**Nothing here is about the deciphered rules.** No rule of this project's takes
part, so a difference is about the environment the harness was given.

The save was written some hours after the recording. ``recording_moment.json``
holds what the account had at the time, and the comparison is made on that; with
``--as-saved`` it is made on the save as it is.
"""

from __future__ import annotations

import argparse
import collections
import dataclasses
import json
from pathlib import Path

from pydantic import TypeAdapter

from idleonwikibot import paths
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.harness.loaded import (
    ENTRIES,
    VALUE,
    Account,
    Ask,
    Loaded,
    LoadedGame,
)
from idleonwikibot.core.save.evidence import newest_save
from idleonwikibot.core.server import snapshot
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.tools.checks.oracle import Recorded, compare, read_answers
from idleonwikibot.repos._core.version import Version

#: The verdicts, in the order a reader should meet them.
ORDER = (
    "no such function in this build",
    "threw",
    "asked for something nothing supplied",
    "differ",
    "agree",
)

#: The server variables' document in a snapshot.
VARIABLES = "_vars/_vars"


@dataclasses.dataclass(frozen=True)
class _Change:
    entry: str
    path: tuple[int, ...]
    value: int


@dataclasses.dataclass(frozen=True)
class _Moment:
    set: tuple[_Change, ...]


_MOMENT = TypeAdapter(_Moment)


class _Options(argparse.Namespace):
    version: str = "1.20b"
    as_saved: bool = False


@dataclasses.dataclass
class Verdicts:
    """How the harness did against a live client's own answers."""

    counted: collections.Counter[str] = dataclasses.field(default_factory=collections.Counter)
    #: Name, the client's answer, and the harness's or why it has none.
    differing: list[tuple[str, object, object]] = dataclasses.field(default_factory=list)


def judge(recorded: list[Recorded], answers: dict[str, Loaded]) -> Verdicts:
    """One verdict per recorded call. Not-a-number was recorded as nothing."""
    verdicts = Verdicts()
    for one in recorded:
        answer = answers[one.name]
        if answer.missing:
            verdict: str = "no such function in this build"
        elif answer.threw:
            verdict = "threw"
        elif compare(one.result, answer.value) or (one.result is None and answer.value == "NaN"):
            verdict = "agree"
        else:
            verdict = "asked for something nothing supplied" if answer.absent else "differ"
        verdicts.counted[verdict] += 1
        if verdict != "agree":
            told = answer.threw or ", ".join(answer.absent) or answer.value
            verdicts.differing.append((one.name, one.result, told))
    return verdicts


def calls_for(recorded: list[Recorded]) -> list[Ask]:
    """The recorded calls, as questions for the harness."""
    return [
        Ask(one.name, one.function, (one.branch, *one.arguments) if one.branch else one.arguments)
        for one in recorded
    ]


def at_the_recording(save: dict[str, Json], moment: Path) -> dict[str, Json]:
    """The save with the entries ``recording_moment.json`` names set back."""
    found = dict(save)
    for change in _MOMENT.validate_json(moment.read_text(encoding="utf-8")).set:
        held = found[change.entry]
        value = VALUE.validate_json(held if isinstance(held, str) else json.dumps(held))
        at = value
        for step in change.path[:-1]:
            at = at[step] if isinstance(at, list) else None
        if not isinstance(at, list):
            raise ValueError(f"no such place in {change.entry}: {change.path}")
        at[change.path[-1]] = change.value
        found[change.entry] = json.dumps(value) if isinstance(held, str) else value
    return found


def game_and_account(label: str) -> tuple[LoadedGame, Account]:
    """One archived build and the newest save, with the newest server values behind the save's own."""
    archive = Archive(paths.ARCHIVE_ROOT)
    entry = next(one for one in archive.entries() if one.label == label)
    version = Version(label)
    save = newest_save(paths.SAVES_ROOT, version)
    if save is None:
        raise SystemExit(f"No saves in {paths.SAVES_ROOT}")
    read = snapshot.newest(paths.SERVER_ARCHIVE_ROOT).decoded()
    server = ENTRIES.validate_python(read.get(VARIABLES, {}))
    return LoadedGame(archive.read_bundle(entry.sha256), version), Account(ENTRIES.validate_python(save.raw), server)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", help="Which build to start.")
    parser.add_argument("--as-saved", action="store_true", help="Do not set the save back to the recording.")
    options = parser.parse_args(namespace=_Options())

    recorded = read_answers(paths.ORACLE_ROOT)
    game, account = game_and_account(options.version)
    if not options.as_saved:
        moment = paths.OUTSIDE_DATA / "recording_moment.json"
        account = dataclasses.replace(account, save=at_the_recording(account.save, moment))
    [answers] = game.ask([account], calls_for(recorded))
    verdicts = judge(recorded, answers)
    print(f"{len(recorded)} recorded calls, build {options.version}")
    for reason in ORDER:
        if verdicts.counted[reason]:
            print(f"  {verdicts.counted[reason]:5}  {reason}")
    for name, expected, got in verdicts.differing:
        print(f"    {name}: client {expected!r}, harness {got!r}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
