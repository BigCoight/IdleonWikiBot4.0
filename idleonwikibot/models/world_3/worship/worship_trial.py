"""One Worship totem's tower-defence trial, whole."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText
from idleonwikibot.models.world_3.worship.worship import WorshipTotem
from idleonwikibot.models.world_3.worship.worship_wave import WorshipWave


class WorshipTrial(Model):
    """A totem, its thirty waves and the path its enemies walk.

    The game reads `WorshipBASEinfos`, `WorshipInfo` and `WorshipNODESnETC` at
    the same index, `WorshipStuff("TrialType", map)`, which `WorshipMapType`
    gives for the totem's map. So entry `t` of each is the same trial and they
    are joined here by position; the three must agree in length.

    The totem and its waves are the rows `WorshipTotemRepo` and
    `WorshipWaveRepo` hold, nested rather than read a second time.
    """

    #: Which trial: the index shared by the three tables.
    index: Count
    #: The totem's name, as the prayers that ask for a wave there spell it.
    #: `None` for a totem `RANDOlist[10]` has no name for: the list holds seven
    #: names and the game eight totems.
    name: DisplayText | None = None
    totem: WorshipTotem
    waves: list[WorshipWave]
    #: The map nodes the enemies walk, in order: `WorshipNODESnETC[t][0]`. The
    #: first is where they enter and the last where they reach the totem.
    path_nodes: list[int]
    #: One per node of `path_nodes`: `WorshipNODESnETC[t][1]`. Where it is 1 the
    #: game tests the enemy's position against the node's far end
    #: (`NodeLength`) before moving it on; what a 0 node does instead is not
    #: settled by the code, and the column is asked about.
    path_node_flags: list[int]

    class Meta:
        match_on = "index"
        title = "name"
        hide = ("index",)

    def render(self) -> str:
        return f"Trial {self.index}: {self.name or self.totem.monster}"
