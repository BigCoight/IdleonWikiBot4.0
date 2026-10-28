"""A Megafeather or a Megafish: what Orion's and Poppy's final resets give."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class MegaReward(Model):
    """One reward of a final reset, as the screen draws it.

    Orion's *The Great Mega Reset* gives a Megafeather and Poppy's *Greatest
    Catch* a Megafish, one per reset, in the order of the screen's names list
    (``facts.world_1.orion.mega_rewards``). The last one repeats: its description's
    ``{`` is ``repeat_first`` when first given and ``repeat_step`` more for each
    reset after.
    """

    #: ``orion`` or ``poppy``: whose screen gives it.
    owner: str
    #: Its place in the screen's list, from 0.
    index: Count
    #: The name as drawn: the list's word and the kind (``Maple_Megafeather``).
    name: DisplayText
    description: DisplayText
    repeat_first: Numeric | None = None
    repeat_step: Numeric | None = None

    class Meta:
        match_on = "name"
        hide = ("index",)

    def render(self) -> str:
        return str(self.name)
