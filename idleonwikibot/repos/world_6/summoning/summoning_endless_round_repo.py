"""Summoning's endless mode, round by round."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_6.summoning.summoning_endless_round import (
    SummoningEndlessRound,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Value
from idleonwikibot.repos._core.entries import in_step
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place

#: The entries of `SummonEnemies` read at the round, and the one read at the
#: modifier.
BONUS, AMOUNT, MODIFIER, MODIFIERS = section_indexes(
    "SummonEnemies",
    "SummoningEndlessRoundBonus",
    "SummoningEndlessRoundAmount",
    "EndlessModifierID",
    "SummoningEndlessRoundModifiers",
)


class SummoningEndlessRoundRepo(Repository[SummoningEndlessRound]):
    """`SummonEnemies[9..11]`, keyed by the round, with the modifier from `[12]`.

    `Summoning("WinBonus")` adds `SummonEnemies[10][r]` to win bonus
    `SummonEnemies[9][r] - 1` for each round `r` won, counting `r mod 40`;
    `Summoning("EndlessModifierID")` is `SummonEnemies[11][r mod 40]`, and the
    screen splits `SummonEnemies[12][id]` on `|` into the modifier's name and
    its description.
    """

    sections = ("SummonEnemies",)
    modifier_texts = Value(Texts, "SummonEnemies", entry=MODIFIERS)
    place = Place("Summoning")

    def build(self) -> None:
        found = in_step(self, "SummonEnemies", BONUS, AMOUNT, MODIFIER)
        if found is None:
            return
        modifiers = [one.split("|", 1) for one in self.modifier_texts.values]
        for index, (bonus, amount, modifier) in enumerate(zip(*found, strict=True)):
            try:
                name, said = modifiers[int(str(modifier))]
                row = SummoningEndlessRound.model_validate({
                    "index": index,
                    "win_bonus": int(str(bonus)) - 1,
                    "amount": amount,
                    "modifier": name,
                    "modifier_description": said.replace("|", " "),
                })
            except (IndexError, ValueError) as error:
                self.version.problem(f"SummonEnemies[{BONUS}][{index}]: {error}")
                continue
            self.add(str(index), row)
