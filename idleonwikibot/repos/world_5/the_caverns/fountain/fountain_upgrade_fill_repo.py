"""What each Fountain upgrade's ``$`` is, run from the screen's own expressions in the rule environment."""

from __future__ import annotations

from idleonwikibot.core.logic.rule_environment import Path
from idleonwikibot.core.logic.run_rule import PlayerState
from idleonwikibot.facts.world_5.the_caverns.fountain.fountain_fills import FOUNTAIN_FILLS
from idleonwikibot.facts.world_5.the_caverns.fountain.fountain_rules import FOUNTAIN_RULES
from idleonwikibot.models.world_5.the_caverns.fountain.fountain_upgrade_fill import (
    FountainUpgradeFill,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides.saves import named_slot
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.screen_fill import Fitted, fill_at, fitted

#: What the screen shows where a fill reads the fountain's own running state.
OWN_FIGURES = "the fountain's own save and screen figures"
#: The fountain's own state a fill may read, with what the screen shows there.
STATE: dict[str | tuple[str, Path], PlayerState] = {
    **{f"Holes2.{name}": PlayerState(what) for name, what in {
        "FountainBar_REQ": "what the fountain's bar needs",
        "Fount_RoyalChance": "the fountain's royal chance",
        "Fount_LuckyCoinChance": "the fountain's lucky coin chance",
        "Fount_DuckMulti": "the fountain's duck multiplier",
        "Fount_DuckChance": "the fountain's duck chance",
    }.items()},
    "this": PlayerState(OWN_FIGURES),
    named_slot("Well sediment (slots 0-9)"): PlayerState(OWN_FIGURES),
}

#: The save slots holding every Fountain upgrade's level and marble level, by water and upgrade.
LEVELS, MARBLES = named_slot("Fountain upgrade levels"), named_slot("Fountain upgrade marbles")


def upgrade_key(fill: FountainUpgradeFill) -> tuple[int, int]:
    """The upgrade ``fill`` fills, as `FountainUpgradeRepo` keys it: its water (the row's ``group``) and index."""
    return int(fill.water), int(fill.index)


class FountainUpgradeFillRepo(Repository[FountainUpgradeFill]):
    """One row per Fountain upgrade the screen fills ``$`` for, keyed ``water:index``.

    Each fill is the screen's expression run in the build's environment with the upgrade's own level at each step
    (`Fountain upgrade levels`), every other upgrade and every save at a new account's value:
    ``Holes2("Fountain_BonTOT", water, index)`` is then the upgrade's own share. Each fill is fitted
    (:func:`models.common.level_curve.fit_level_curve`); one that reads the fountain's own state holds what the
    screen shows there, and one that lies on no curve holds none.
    """

    place = Place("The Caverns", "Fountain", plumbing=True)

    def build(self) -> None:
        fills, rules = self.fact(FOUNTAIN_FILLS), self.fact(FOUNTAIN_RULES)
        if fills is None or rules is None:
            return
        attribute, path = LEVELS
        for key, expression in fills.dollar.items():
            water, index = (int(one) for one in key.split(":"))
            try:
                one = fitted(self, f"upgrade {key}", fill_at(self, expression, (attribute, (*path, water, index)), STATE,
                                                            rules, others=(path, MARBLES[1])))
            except ArithmeticError:
                one = Fitted(None, None, ())
            self.add(key, FountainUpgradeFill(water=water, index=index, curve=one.curve, shows=one.shows))
