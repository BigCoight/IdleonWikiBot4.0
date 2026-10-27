"""When a talent's enhancement turns on."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class TalentEnhancementThreshold(Model):
    """Talent ``talent``'s enhancement turns on once talent ``by``'s first bonus, the best across the
    account's characters, reaches ``bonus``: the ``talent_enhancement_thresholds`` code fact."""

    talent: Count
    bonus: Count
    by: Count

    def render(self) -> str:
        return f"talent {self.talent} at {self.bonus}"
