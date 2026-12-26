"""The game's two link rules run on an account holding one source of a god's bonuses: which bonuses it has.

The account has two characters, neither linked unless a run says so; a source one character has is the
first's, so what the second has is what the source gives the account.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field

from idleonwikibot.core.logic.environment_values import GameValue, Path
from idleonwikibot.core.logic.rule_environment import Environment
from idleonwikibot.facts._core.rules import GameRule, RuleBranch
from idleonwikibot.facts.world_5.divinity.divinity_link_rules import SOURCES
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.overrides.saves import named_slot, save_spans

#: The two characters: the one with the source, and another.
HOLDER, OTHER = bot_parameter((0, 1), why="two characters are the fewest that tell an account's bonus from one character's")
#: ``Bonus_Minor``'s character for the sum over the account's.
ACCOUNT = bot_parameter(-1, why="the rule's own name for every character, as divinity_minor_reads reads it in its calls")
#: The names the save keeps the two under.
NAMES = ("holder", "other")
#: What the minor bonus's amount is answered by: 1 for any character and god, as a run asks only whether it is given.
AMOUNT, ONE = "Divinity.DivMinorBonus", RuleBranch(inputs=["i", "s"], statements=[], expression="1")
#: Each character's talents, as the save names them.
TALENTS = "SkillLevels"
#: The save's places a run sets, as the save indexes name them: each character's god, and the gods unlocked.
LINKED, UNLOCKED = "The god each character is linked to", "Gods unlocked"
#: A list long enough for every index the rules read in it.
ROOM = bot_parameter(1000, why="longer than any list of the save the link rules index")
UNLINKED = bot_parameter(-1, why="what the save holds for a character linked to no god, which both rules test for")


@dataclass(frozen=True, slots=True)
class Given:
    """What an account holds for one run: page inputs by name, save slots, a talent's level, and the
    god (its row) the holder is linked to."""

    inputs: Mapping[str, float] = field(default_factory=dict[str, float])
    slots: Mapping[tuple[str, Path], GameValue] = field(default_factory=dict[tuple[str, Path], GameValue])
    talent: tuple[int, int] | None = None
    linked: int = UNLINKED
    #: The bonus indices the Pocket Divinity holds.
    pocket: frozenset[int] = frozenset()


@dataclass(frozen=True, slots=True)
class LinkRuns:
    """The two rules on one build. ``summed`` is the bonus indices the game reads a minor bonus of for the
    account rather than for one character."""

    major: GameRule
    minor: GameRule
    built: Environment
    gods: int
    summed: frozenset[int]

    def majors(self, given: Given, bonuses: Sequence[int], character: int = HOLDER) -> frozenset[int]:
        """The bonus indices whose major bonus ``character`` has.

        Raises:
            RuleRefused: If the rule reads a term nothing answers.
        """
        flags: list[GameValue] = [0] * ROOM
        screen: GameValue = {"_GenINFO": flags}
        return frozenset(one for one in bonuses
                         if self.major.at(self._account(given), character, one, **self._inputs(self.major, given, one), screen=screen))

    def minors(self, given: Given, bonuses: Sequence[int], character: int = HOLDER) -> frozenset[int]:
        """The bonus indices whose minor bonus is above 0 where the game reads it: the account's sum for
        one of ``summed``, else ``character``'s.

        Raises:
            RuleRefused: If the rule reads a term nothing answers.
        """
        return frozenset(one for one in bonuses
                         if self.minor.at(self._account(given), ACCOUNT if one in self.summed else character, one,
                                          **self._inputs(self.minor, given, one)))

    def _inputs(self, rule: GameRule, given: Given, bonus: int) -> dict[str, GameValue]:
        """Each source the build's rule reads: held where ``given`` holds it, else 0."""
        held = {**given.inputs, "pocket": int(bonus in given.pocket)}
        return {name: held.get(name, 0) for name in SOURCES if name in rule.page_inputs}

    def _account(self, given: Given) -> Environment:
        talents: list[GameValue] = [0] * ROOM
        none: list[GameValue] = [0] * ROOM
        if given.talent is not None:
            talents[given.talent[0]] = given.talent[1]
        characters: dict[str, GameValue] = {
            name: {"h": {TALENTS: held}}
            for name, held in zip(NAMES, (talents, none), strict=True)
        }
        container, first, last = next(key for key, span in save_spans().items() if span.name == LINKED)
        links: dict[tuple[str, Path], GameValue] = {(container, (at,)): UNLINKED for at in range(first, last + 1)}
        links |= {(container, (first + HOLDER,)): given.linked, named_slot(UNLOCKED): self.gods}
        save: dict[str, GameValue] = {"GetPlayersUsernames": [*NAMES], "PlayerDATABASE": {"h": characters}}
        return self.built.with_calls({AMOUNT: ONE}).with_profile(save).with_slots({**links, **given.slots})
