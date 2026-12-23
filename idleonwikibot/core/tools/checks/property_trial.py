"""The property run on bonuses whose answer is known: does it find the faults and pass the right texts?

``python -m idleonwikibot.core.tools.checks.property_trial --version 1.27a``. The
bonuses, and the state of a save that turns each one on, are
``tests/fixtures/property_trial.json``.
"""

from __future__ import annotations

import argparse
import random
from dataclasses import replace
from pathlib import Path

from pydantic import BaseModel, ConfigDict, Field

from idleonwikibot import paths
from idleonwikibot.core.bonuses.property_run import Case, Finding, Given, draws, run
from idleonwikibot.core.harness.loaded import Ask, Change
from idleonwikibot.core.tools.checks.harness_oracle import game_and_account

CASES = paths.REPO_ROOT / "tests" / "fixtures" / "property_trial.json"


class _Row(BaseModel):
    model_config = ConfigDict(extra="forbid")


class _State(_Row):
    set: list[tuple[list[str | int], int | str]] = Field(default_factory=list)
    companions: tuple[str, ...] = ()
    buffs: tuple[int, ...] = ()

    def given(self) -> Given:
        return Given(tuple(Change(tuple(path), value) for path, value in self.set), self.companions, self.buffs)


class _Ask(_Row):
    function: str = ""
    arguments: tuple[int | str, ...] = ()
    held: tuple[int | str, ...] = ()
    screen: int | None = None


class _Case(_Row):
    name: str
    text: str
    measured: tuple[str, ...]
    without: _State = Field(default_factory=_State)
    having: _State
    peer: _State | None = None
    printed: str = ""
    shown: str = ""
    #: Whether the text is right.
    right: bool = False
    why: str = ""


class Trial(_Row):
    """The questions and the bonuses of a trial file."""

    why: str
    asks: dict[str, _Ask]
    case: list[_Case]

    def questions(self) -> list[Ask]:
        return [
            Ask(name, one.function, one.arguments, screen=one.screen, held=one.held, fresh=True)
            for name, one in self.asks.items()
        ]

    def cases(self) -> list[Case]:
        return [
            Case(
                one.name, one.text, one.without.given(), one.having.given(), one.measured,
                printed=one.printed, shown=one.shown, peer=one.peer.given() if one.peer else None,
            )
            for one in self.case
        ]


def read_trial(path: Path = CASES) -> Trial:
    return Trial.model_validate_json(path.read_text(encoding="utf-8"))


def told(found: Finding) -> str:
    size = f"{len(found.kept)} systems kept"
    return f"{found.case.name} [{size}] {found.measured}: {found.without:.6g} to {found.having:.6g}, {found.problem}"


class _Options(argparse.Namespace):
    version: str = "1.27a"
    sizes: tuple[int, ...] = ()
    seed: int = 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version")
    parser.add_argument("--sizes", type=int, nargs="*", help="Drawn accounts, by how many systems each keeps.")
    parser.add_argument("--seed", type=int)
    options = parser.parse_args(namespace=_Options())
    trial = read_trial()
    game, account = game_and_account(options.version)
    # The first character stands in a cave where the game puts a fixed drop rate in place of the account's.
    account = replace(account, who=1)
    kept = draws(random.Random(options.seed), options.sizes)  # noqa: S311 -- a draw to repeat, not a secret
    found, failed = run(game, account, trial.cases(), trial.questions(), kept)
    broken = {one.case.name for one in found}
    for one in trial.case:
        verdict = "breaks" if one.name in broken else "holds"
        print(f"{verdict}, {'as' if (one.name not in broken) == one.right else 'NOT as'} known: {one.name}")
    for line in [told(one) for one in found] + [f"could not be run: {line}" for line in failed]:
        print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
