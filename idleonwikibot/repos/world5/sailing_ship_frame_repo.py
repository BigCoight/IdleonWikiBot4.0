"""The frames a ship's level draws, run from the game's own rule."""

from __future__ import annotations

from idleonwikibot.models.world5.sailing_ship_frame import SailingShipFrame
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS
from idleonwikibot.repos.code_rules import GameRule, RuleRefused, game_rules

FACT, RULE = "sailing_rules", "BoatFrame"

#: The Research grid square the last frame waits on, as the rule reads it.
GRID_SQUARE = 'ResearchStuff("Grid_Bonus",105,1)'

#: The levels the rule is run over: past every threshold it tests.
LEVELS = range(0, 2001)


class SailingShipFrameRepo(Repository[SailingShipFrame]):
    """One row per frame, keyed by the frame, with the least level that draws it.

    The rule reads the ship's level as ``Boats[t][3] + Boats[t][5]`` and draws
    the next frame at each threshold. The last is drawn only with grid square
    105, so the rule is run without the square and with it.
    """

    sections = (FACTS,)
    category = "Worlds/5"

    def build(self) -> None:
        rules = game_rules(self, FACT)
        if rules is None:
            return
        try:
            without = self._firsts(rules[RULE], owned=0)
            owned = self._firsts(rules[RULE], owned=1)
        except RuleRefused as error:
            self.version.problem(f"{FACT}: {error}")
            return
        for frame, level in sorted(owned.items()):
            row = SailingShipFrame(
                frame=frame, level_from=level, needs_grid_square=frame not in without
            )
            self.add(str(frame), row)

    @staticmethod
    def _firsts(rule: GameRule, owned: int) -> dict[int, int]:
        """The least level drawing each frame."""
        firsts: dict[int, int] = {}
        for level in LEVELS:
            bindings = {"Boats": [[0, 0, 0, level, 0, 0]], "DNSM": {"h": {}}, GRID_SQUARE: owned}
            frame = int(rule.run(0, 0, bindings=bindings, with_statements=True))
            firsts.setdefault(frame, level)
        return firsts
