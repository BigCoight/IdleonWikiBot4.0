"""The frames a ship's level draws, run from the game's own rule."""

from __future__ import annotations

from idleonwikibot.core.extract.evaluated import Evaluated
from idleonwikibot.facts._core.rules import GameRule, RuleRefused
from idleonwikibot.facts.world_5.sailing.sailing_rules import SAILING_RULES
from idleonwikibot.models.world_5.sailing.sailing_ship_frame import SailingShipFrame
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

RULE = "BoatFrame"

#: The Research grid square the last frame waits on, as the rule reads it.
GRID_SQUARE = 'ResearchStuff("Grid_Bonus",105,1)'

#: The Menagerie unlock the last frame waits on, as the rule reads it.
UNLOCK = 'MenagerieStuff("UnlockOwned",13,0)'

#: The levels the rule is run over: past every threshold it tests.
LEVELS = bot_parameter(range(0, 2001), why="an argument or range the bot chooses when it runs the game's rule or samples a table")


class SailingShipFrameFacts(Repository[SailingShipFrame]):
    """One row per frame, keyed by the frame, with the least level that draws it.

    The rule reads the ship's level as ``Boats[t][3] + Boats[t][5]`` and draws
    the next frame at each threshold. The last frames are drawn only with grid
    square 105 and a Menagerie unlock, so the rule is run without each and with both.
    """
    place = Place("Sailing")

    def build(self) -> None:
        rules = self.rules(SAILING_RULES)
        if rules is None:
            return
        try:
            without = self._firsts(rules[RULE], square=1, unlock=0)
            owned = self._firsts(rules[RULE], square=1, unlock=1)
            no_square = self._firsts(rules[RULE], square=0, unlock=1)
        except RuleRefused as error:
            self.refused(f"{SAILING_RULES.name}", error)
            return
        for frame, level in sorted(owned.items()):
            row = SailingShipFrame(
                frame=frame,
                level_from=level,
                needs_grid_square=frame not in no_square,
                needs_menagerie_unlock=frame not in without,
            )
            self.add(str(frame), row)

    @staticmethod
    def _firsts(rule: GameRule, square: int, unlock: int) -> dict[int, int]:
        """The least level drawing each frame, with the grid square and the unlock owned (1) or not (0)."""
        firsts: dict[int, int] = {}
        for level in LEVELS:
            bindings: dict[str, Evaluated] = {"Boats": [[0, 0, 0, level, 0, 0]], "DNSM": {"h": {}}, GRID_SQUARE: square, UNLOCK: unlock}
            frame = int(rule.run(0, 0, bindings=bindings, with_statements=True))
            firsts.setdefault(frame, level)
        return firsts
