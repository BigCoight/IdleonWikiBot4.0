"""The colour the Research screen tints an observation by its level, from the ``observation_colours`` fact."""

from __future__ import annotations

from idleonwikibot.facts.world_7.research.observation_colours import (
    OBSERVATION_COLOURS,
    ObservationColoursRecord,
)
from idleonwikibot.models.world_7.research.observation_colour import ObservationColour
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


def colour_at(rules: ObservationColoursRecord, level: int) -> tuple[int, int, int]:
    """The tint at ``level``: the level's colour (the last past the list), each channel falling
    ``step`` a level past ``past``, never below 0."""
    base = rules.colours[min(rules.last, level, len(rules.colours) - 1)]
    fall = rules.step * max(0.0, level - rules.past)
    red, green, blue = (int(max(0.0, channel - fall)) for channel in base)
    return red, green, blue


class ObservationColourRepo(Repository[ObservationColour]):
    """One row per observation level from 0, keyed by the level, up to the first level whose tint the
    next level keeps: past it the colour no longer changes."""

    place = Place("Research", plumbing=True)

    def build(self) -> None:
        rules = self.fact(OBSERVATION_COLOURS)
        if rules is None:
            return
        if rules.step < 0:
            self.version.problem(f"ObservationColourRepo: a fall of {rules.step} a level never settles")
            return
        level = 0
        while True:
            red, green, blue = colour_at(rules, level)
            settled = level >= rules.last and colour_at(rules, level + 1) == (red, green, blue)
            self.add(str(level), ObservationColour(level=level, red=red, green=green, blue=blue, settled=settled))
            if settled:
                return
            level += 1
