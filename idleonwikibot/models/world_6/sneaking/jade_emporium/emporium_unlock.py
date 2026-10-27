"""What a Jade Emporium upgrade unlocks elsewhere."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class EmporiumUnlock(Model):
    """Upgrade ``upgrade``'s unlocks, from the ``emporium_unlocks`` code fact.

    A lab bonus by its index in the lab's bonuses (``NinjaInfo[row][0]``); a
    list's cell set to a value (``IslandInfobox`` ``[14, 2]`` to 4: The Edge's
    artifact count); a run of options passed over without the upgrade.
    """

    upgrade: Count
    lab_bonus: Count | None = None
    set_list: str = ""
    set_at: list[Count] = []
    set_value: Count | None = None
    range_from: Count | None = None
    range_to: Count | None = None

    def render(self) -> str:
        return f"upgrade {self.upgrade}"
