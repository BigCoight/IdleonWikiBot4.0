"""What each Legend Talent's ``$`` is, run from the screen's own expressions."""

from __future__ import annotations

from functools import partial

from idleonwikibot.core.logic.run_rule import (
    ReadsSave,
    player_state,
    run_rule,
)
from idleonwikibot.facts.world_7.legend_talents.legend_talent_fills import (
    LEGEND_TALENT_FILLS,
)
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_7.legend_talents.legend_talent_fill import (
    LegendTalentFill,
)
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.screen_fill import FORMATTING, fitted, number_part

SECTION = "LegendTalents"

#: The column of ``LegendTalents`` holding the bonus a level gives.
PER_LEVEL = section_column(2)


class LegendTalentFillRepo(Repository[LegendTalentFill]):
    """One row per talent the screen fills ``$`` for, keyed by its index.

    The screen's ``this._DN1`` is the talent's bonus: its bonus per level
    (``LegendTalents[index][2]``) times its level. Each expression is run with
    that bound at several levels and fitted; one that reads anything else is
    refused, and its row holds no curve.
    """

    talent_rows = Section(Texts, SECTION)
    place = Place("Legend Talents", plumbing=True)

    def build(self) -> None:
        fills = self.fact(LEGEND_TALENT_FILLS)
        if fills is None:
            return
        talents = self.talent_rows
        for index, expression in fills.dollar.items():
            at = int(index)
            per = float(talents[at].values[PER_LEVEL]) if at in talents else 0.0
            one = fitted(self, f"talent {at}", partial(_run, number_part(expression), per))
            self.add(index, LegendTalentFill(index=at, curve=one.curve, shows=one.shows))


def _run(expression: str, per: float, level: int) -> float:
    """``expression`` with the talent's bonus at ``per * level``.

    Raises:
        RuleRefused: The expression reads the player, or returns no number.
    """
    value = run_rule(expression, bindings={
        "this._DN1": per * level,
        **FORMATTING,
        **player_state("the player's own totals", "WorkbenchStuff(...)", "Thingies(...)"),
    })
    if isinstance(value, bool) or not isinstance(value, int | float):
        raise ReadsSave(f"the fill is {value!r}, not a number")
    return float(value)
