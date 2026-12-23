"""A card pack's state tests and amounts, run in the rule environment for a new account.

A pack's code tests the pass it is on (``3!=s``: the fourth card is the boss card) and the player's state
(a boss card's level, an account slot). Both are run as the game writes them: the pass number is the page's
input, a card's level a new account's (it holds no card: 0), an account slot the fresh-account profile's.
A test is the player's when it reads one of those states; any other is a test of the pass.
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Mapping

from idleonwikibot.core.extract.arithmetic import real
from idleonwikibot.core.extract.evaluate_values import js_truthy
from idleonwikibot.core.extract.rule_reads import rule_reads
from idleonwikibot.core.logic.recorded import run_recorded
from idleonwikibot.core.logic.rule_environment import Environment, Path
from idleonwikibot.core.logic.run_rule import (
    PlayerState,
    ReadsSave,
    RuleRefused,
    parsed_expression,
)
from idleonwikibot.core.text import distinct
from idleonwikibot.models.account.guild_bonuses.roll_outcome import RollOutcome
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.rule_runs import ReadsFacts, environment

#: The names the code gives a pack's pass counter.
PASS_COUNTERS = ("s", "u")

#: The call a pack's tests read a card's level through, which a new account answers at 0 (no card held).
CARD_LEVEL = "RunCodeOfTypeXforThingY.CardLv"

#: The save attribute a pack's tests read the account's own slots from.
ACCOUNT = "OptionsListAccount"

#: How far a pass test is run when finding the passes it singles out: past any pack's card count.
PASS_PROBE = bot_parameter(32, why="a bound, step or probe of the bot's own search, not a value of the game")

#: The player's states a pack's tests read, each refused where a test of the pass is told from them.
PLAYER: Mapping[str | tuple[str, Path], PlayerState] = {
    CARD_LEVEL: PlayerState("a card's level"),
    (ACCOUNT, ()): PlayerState("an account slot"),
}


class PackTests:
    """A pack's tests and amounts run for a new account, each test's answer kept once worked out."""

    def __init__(self, repository: ReadsFacts) -> None:
        self.fresh: Environment = environment(repository).with_fresh(frozenset({CARD_LEVEL}))
        self.player = self.fresh.with_states(PLAYER)
        self._held: dict[tuple[str, int], bool] = {}

    def holds(self, test: str, at: int) -> bool:
        """Whether ``test`` holds on pass ``at`` for a new account.

        Raises:
            RuleRefused: If the test reads a term the environment does not answer.
        """
        key = (test, at)
        if key not in self._held:
            self._held[key] = js_truthy(run_recorded(test, self.fresh, dict.fromkeys(PASS_COUNTERS, at)))
        return self._held[key]

    def of_player(self, test: str) -> bool:
        """Whether ``test`` reads the player's state rather than only the pass number."""
        try:
            run_recorded(test, self.player, dict.fromkeys(PASS_COUNTERS, 0))
        except ReadsSave:
            return True
        except RuleRefused:
            # Probe: a test refused for any other term is no player's state; its refusal is raised where it is run (`holds`).
            return False
        return False

    def player_tests(self, one: RollOutcome) -> list[str]:
        """The outcome's tests of the player's state, in the code's order."""
        return [test for test in one.states if self.of_player(test)]

    def pass_holds(self, one: RollOutcome, at: int) -> bool:
        """Whether every test of the pass on the outcome's path holds on pass ``at``."""
        return all(self.holds(test, at) for test in one.states if not self.of_player(test))

    def amount(self, code: str | None, literal: float | None, requirement: float | None) -> float | None:
        """The copies a pull gives: its ``literal`` (1 where none is stated), or its ``code`` run with the card's
        first-star ``requirement``; None where the code reads anything else.

        The code's one local is the requirement: the pack's code reads ``CardStuff`` column 2 into it just before
        (``_ = c.asNumber(DummyList2[2])``), under whatever name the bundle gives it.
        """
        if not code:
            return literal if literal is not None else 1.0
        _tree, node = parsed_expression(code)
        local = rule_reads(node, ()).unknown
        if requirement is None or len(local) != 1:
            return None
        try:
            return real(run_recorded(code, self.fresh, dict.fromkeys(local, requirement)))
        except (RuleRefused, TypeError, ValueError):
            # Probe: an amount the environment cannot work out is published as its code.
            return None

    def passes_named(self, outcomes: list[RollOutcome]) -> int | None:
        """One more than the highest pass a test singles out; None with no pass test.

        A pass test holds on every pass but a few, or on a few only; the few are the passes it singles out.
        A test whose value never moves with the pass number is a test of something else.
        """
        highest: int | None = None
        for test in distinct(test for one in outcomes for test in one.states):
            if self.of_player(test):
                continue
            try:
                values = [self.holds(test, at) for at in range(PASS_PROBE)]
            except RuleRefused:
                # Probe: a test that cannot be run singles out no pass; its refusal is reported where the outcome's path is run.
                continue
            if len(set(values)) < 2:  # noqa: PLR2004 -- a test that never moves singles out no pass
                continue
            common = Counter(values).most_common(1)[0][0]
            singled = max(at for at, value in enumerate(values) if value != common)
            highest = singled if highest is None else max(highest, singled)
        return None if highest is None else highest + 1


def pack_cards(one: RollOutcome) -> list[str]:
    """The card an outcome names, or every member of its set less the excepted."""
    if one.item:
        return [one.item]
    if one.family is None or one.family_low is None or one.family_high is None:
        return []
    return [
        f"{one.family}{at}"
        for at in range(one.family_low, one.family_high + 1)
        if f"{one.family}{at}" not in one.family_except
    ]
