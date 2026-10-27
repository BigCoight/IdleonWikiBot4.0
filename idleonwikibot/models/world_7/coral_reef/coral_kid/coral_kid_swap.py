"""A Coral Kid upgrade whose text changes for a companion's owner."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class CoralKidSwap(Model):
    """Upgrade ``upgrade``'s text, with ``phrase`` replaced by ``replacement`` once companion ``companion``
    (its place in the companion list) is owned: the ``coral_kid_swaps`` code fact."""

    upgrade: Count
    companion: Count
    phrase: str
    replacement: str

    def render(self) -> str:
        return f"upgrade {self.upgrade} with companion {self.companion}"
