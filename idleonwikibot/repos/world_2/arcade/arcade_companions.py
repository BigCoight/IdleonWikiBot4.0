"""The companions the arcade bonus rule reads, named from ``CompanionDB``, with what the rule applies with each."""

from __future__ import annotations

from idleonwikibot.facts.world_2.arcade.arcade_bonus_rule import ARCADE_BONUS
from idleonwikibot.models._core.types import Numeric
from idleonwikibot.models.account.pets.companion import Companion
from idleonwikibot.models.world_2.arcade.arcade_companion import ArcadeCompanion
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule
from idleonwikibot.repos._core.rule_terms import call_index
from idleonwikibot.repos.account.pets.companion_repo import CompanionRepo
from idleonwikibot.repos.world_2.arcade.arcade_levels import (
    FIRST,
    OWNED,
    ArcadeLevelStepRepo,
)

#: The game call a companion page input reads.
_CALL = "Companions("


class ArcadeCompanionInputRepo(Repository[ArcadeCompanion]):
    """Each companion ``ArcadeBonus`` reads in this build, keyed by the page input that sets it: `CompanionRepo`'s
    row whose ``CompanionDB`` order is the number the rule's ``Companions`` call passes. **A number no row
    holds, or a companion whose value owned is not the one the shop's rules are run with (``OWNED``), is a problem.**"""

    place = Place("Arcade", plumbing=True)

    companions: CompanionRepo
    steps: ArcadeLevelStepRepo

    def build(self) -> None:
        rules, steps = self.fact(ARCADE_BONUS), self.steps.as_list
        if rules is None or not steps:
            return
        held = self.companions.as_list
        for name, term in rules.rule("ArcadeBonus").page_inputs.items():
            if not term.startswith(_CALL):
                continue
            order = call_index(term)
            own = next((one for one in held if one.order == order), None)
            if own is None:
                self.version.problem(f"ArcadeBonus reads {term}, and no CompanionDB row is at {order}")
                continue
            if own.bonus != OWNED:
                self.version.problem(f"{term} gives {own.bonus} owned, and the shop's bonuses are run with {OWNED}")
            self.add(name, ArcadeCompanion(input=name, order=order, key=str(own.id), level=steps[-1].level, bonus=own.bonus,
                                           upgraded=own.bonus2))


class ArcadeCompanionRepoRow(ArcadeCompanion):
    """A companion with its ``CompanionDB`` row and ``ArcadeBonus`` at the shop's top with no companion, with it
    owned and with it upgraded; ``applied`` and ``applied_upgraded`` are what it multiplies a bonus by each way."""

    companion: Companion | None = None
    alone: Numeric | None = None
    owned_value: Numeric | None = None
    upgraded_value: Numeric | None = None

    @property
    def name(self) -> str:
        return self.companion.shown_name if self.companion else self.input

    @property
    def text_upgraded(self) -> str | None:
        held = self.companion.desc2 if self.companion else None
        return None if held is None else str(held)

    @property
    def applied(self) -> float | None:
        return _ratio(self.owned_value, self.alone)

    @property
    def applied_upgraded(self) -> float | None:
        return _ratio(self.upgraded_value, self.alone)

    def derived(self) -> dict[str, object]:
        """Its name and group, and what it multiplies a bonus by owned and upgraded."""
        return {"name": self.name, "group": self.companion.group if self.companion else "",
                "applied": self.applied, "applied_upgraded": self.applied_upgraded}


def _ratio(value: float | None, alone: float | None) -> float | None:
    """``value`` over ``alone``; None where either is missing or ``alone`` is 0."""
    return None if value is None or not alone else value / alone


def _at_top(value: str | None = None) -> Rule:
    """``ArcadeBonus`` at each companion's shop top, with the companion's input set to its ``value`` field, or unset."""
    return Rule(ARCADE_BONUS, "ArcadeBonus", over=ArcadeCompanionInputRepo, field="level", args=(), arguments=(FIRST,),
                page_by=None if value is None else ("input", value), mode=Mode.AT)


class ArcadeCompanionRepo(Combined[ArcadeCompanionRepoRow]):
    """`ArcadeCompanionInputRepo`'s companions with their ``CompanionDB`` row, and ``ArcadeBonus`` at the shop's top
    with no companion, with each owned and with each upgraded."""

    primary = ArcadeCompanionInputRepo
    joins = (
        Join(CompanionRepo, on="key", into="companion"),
        Join(_at_top(), drop=("level",), rename={"value": "alone"}),
        Join(_at_top("bonus"), drop=("level",), rename={"value": "owned_value"}),
        Join(_at_top("upgraded"), drop=("level",), rename={"value": "upgraded_value"}),
    )
