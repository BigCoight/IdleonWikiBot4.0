"""An expression a fact records as the game writes it (a roll's state test, its computed amount), run in the
rule environment as a branch taking no arguments: every term it reads comes from the environment or the
page's inputs."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

from idleonwikibot.core.logic.rule_environment import Environment, GameValue, run_branch


@dataclass(frozen=True, slots=True)
class Recorded:
    """One recorded expression, as the environment runs a stored branch."""

    expression: str
    inputs: tuple[str, ...] = ()
    statements: tuple[str, ...] = ()


def run_recorded(expression: str, environment: Environment, inputs: Mapping[str, GameValue] | None = None) -> GameValue:
    """What ``expression`` is in ``environment``, with the page's ``inputs`` by the term each sets (a pack's
    pass counter).

    Raises:
        RuleRefused: As :func:`run_branch`.
    """
    return run_branch(Recorded(expression), (), environment, inputs=inputs)
