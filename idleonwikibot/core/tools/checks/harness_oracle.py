"""Does the harness reproduce what a live client answered?

The harness runs the game's own functions offline, over a real save, with a stub
engine. The stub is the risk: get it wrong and the harness computes something
confidently and wrongly, and nothing downstream could tell. So before the
harness is used to check anything, it is checked itself -- against the 431
answers recorded from a *running* client in ``tests/fixtures/outside_data/oracle/``.

**Nothing here is about the deciphered rules.** No rule of this project's takes
part, so a
difference cannot mean a rule is wrong. It means the environment the harness was
given is not the environment the client had, and the four buckets below say in
what way.

Read the buckets before the agreements:

``read a cache the game fills at load``
    The developer's cache is filled during the game's load sequence, not by the
    rules. ``Companions`` reads ``DNSM.CompanionBon`` and returns 0 when it is
    cold -- correctly, that being what the game does on a cold cache -- and the
    bonuses that multiply by it come out exactly three times small. Not a
    defect, and not an answer to the question the recording asked.

``needed an invented read``
    An attribute the save does not carry and nothing can supply:
    ``PixelHelperActor`` is live actor state, ``SkillLevels`` is built at load.

``threw``
    The same causes reaching the game's own code as an error rather than a zero.

``differ``
    What is left, and the only bucket worth a person's time. Two known causes
    and no others established: the recordings run 2026-08-24 to 08-25 and the
    save is 2026-08-25 00:32, so up to sixteen hours of play separates them; and
    the environment may still be missing something nobody has noticed.
"""

from __future__ import annotations

import argparse
import collections
import dataclasses
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.core.extract.source import load_bundle
from idleonwikibot.core.harness import environment, run
from idleonwikibot.core.save.dating import served_version, taken_at
from idleonwikibot.core.save.evidence import newest_save
from idleonwikibot.core.tools.checks.oracle import Recorded, compare, read_answers
from idleonwikibot.repos._core.version import Version

#: The verdicts, in the order a reader should meet them: what could not be
#: checked, then what was checked and differed, then what agreed.
ORDER = (
    "no such function in this build",
    "threw",
    "needed an invented read",
    "read a cache the game fills at load",
    "differ",
    "agree",
)


@dataclasses.dataclass
class Verdicts:
    """How the harness did against a live client's own answers."""

    counted: collections.Counter[str] = dataclasses.field(
        default_factory=collections.Counter
    )
    differing: list[tuple[str, object, object]] = dataclasses.field(
        default_factory=list
    )
    threw: collections.Counter[str] = dataclasses.field(
        default_factory=collections.Counter
    )


def judge(recorded: list[Recorded], answers: dict[str, run.Answer]) -> Verdicts:
    """One verdict per recorded call."""
    verdicts = Verdicts()
    for one in recorded:
        answer = answers.get(one.name)
        if answer is None or answer.missing:
            verdicts.counted["no such function in this build"] += 1
        elif answer.threw:
            verdicts.counted["threw"] += 1
            verdicts.threw[answer.threw[:60]] += 1
        elif answer.invented:
            verdicts.counted["needed an invented read"] += 1
        elif answer.cold_cache:
            verdicts.counted["read a cache the game fills at load"] += 1
        elif compare(one.result, answer.value):
            verdicts.counted["agree"] += 1
        else:
            verdicts.counted["differ"] += 1
            verdicts.differing.append((one.name, one.result, answer.value))
    return verdicts


def calls_for(recorded: list[Recorded]) -> list[run.Call]:
    """The recorded calls, as questions for the harness."""
    return [
        run.Call(
            name=one.name,
            function=one.function,
            arguments=(one.branch, *one.arguments) if one.branch else one.arguments,
        )
        for one in recorded
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default="1.20b", help="Which build's tables.")
    parser.add_argument("--saves", type=Path, default=paths.SAVES_ROOT)
    parser.add_argument("--oracle", type=Path, default=paths.ORACLE_ROOT)
    arguments = parser.parse_args()

    version = Version(arguments.version)
    save = newest_save(arguments.saves, version)
    if save is None:
        raise SystemExit(f"No saves in {arguments.saves}")
    print(f"save taken {taken_at(save.raw)}, server serving "
          f"GameVERSION {served_version(save.raw)}")

    recorded = read_answers(arguments.oracle)
    world = environment.build(save, version)
    print(f"{len(recorded)} recorded calls, {len(world.sections)} shipped tables, "
          f"{len(world.attributes)} attributes")

    try:
        found = run.ask(load_bundle().data, world, calls_for(recorded))
    except run.NoRuntime as problem:
        raise SystemExit(str(problem)) from problem

    print(f"the game defines {len(found.functions)} rule functions; "
          f"the deciphered corpus covers 57 of them")
    print()
    verdicts = judge(recorded, found.by_name())
    for reason in ORDER:
        count = verdicts.counted.get(reason, 0)
        if count:
            print(f"  {count:5}  {reason}")
    print()
    print("  the game's code was asked for, and could not be given:")
    for name in found.invented:
        print(f"           {name}")
    if verdicts.threw:
        print("  what the throws said:")
        for message, count in verdicts.threw.most_common(5):
            print(f"           {count:5}  {message}")
    print("  differences, which are about the environment and never about a rule:")
    for name, expected, got in verdicts.differing[:20]:
        print(f"           {name}: client {expected!r}, harness {got!r}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
