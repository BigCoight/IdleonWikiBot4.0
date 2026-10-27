"""Which picture the game draws as a skill's icon."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class SkillIcons(Model):
    """A skill's icon is ``ClassIcons<offset + n>``, ``n`` the skill's experience type (Mining 1)."""

    offset: int
