"""What chopping in Grandfrog's Gazebo summons at a stage."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class FrogChopSummon(Model):
    """What ``DungAction("ChopTree")`` summons at a stage.

    ``stage`` is `None` for the arm the game gives every stage it does not name.
    """

    stage: Count | None = None
    #: Compared with the chop's argument, ``i >= threshold``; what the argument
    #: measures is not established.
    threshold: Count
    #: The popup's key, ``<hatchet>_hatchet_needed``.
    hatchet: str
    #: The monster the chop creates, by its id.
    summons: str

    def render(self) -> str:
        return f"stage {self.stage}: {self.summons} ({self.hatchet})"
