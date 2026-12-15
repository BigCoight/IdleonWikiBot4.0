"""One talent with the super talent tests' answers and the tab it is laid out on."""

from __future__ import annotations

from idleonwikibot.models.talents.talent import Talent


class SuperTalentAnswers(Talent):
    """A talent; ``banned``: no super can be put on it; ``needs_unlock``: it can be made super only
    once its unlock is bought; ``tab``: the first tab laying it out, ``special`` where that is a
    special tab (``None`` for a talent no tab lays out)."""

    banned: bool | None = None
    needs_unlock: bool | None = None
    tab: str | None = None
    special: bool | None = None
