"""The note on a Skill EXP multiplier: the skills it does not reach."""

from __future__ import annotations

from idleonwikibot.core.wiki.words import listed
from idleonwikibot.models.general.skills.skill_exp import SkillExpMultiplier


def missed_skills_note(found: SkillExpMultiplier | None) -> str | None:
    """The skills the multiplier does not reach and its text does not say so of; None where its text names
    them all, or for a bonus that multiplies no skill's EXP."""
    unsaid = found.unsaid if found is not None else []
    if found is None or not unsaid:
        return None
    note = f"The game's code does not multiply the EXP of {listed(unsaid)} by this."
    if found.shown_only:
        note += f" The Skills screen shows it for {listed(found.shown_only)}, but the EXP gained is not raised."
    return note
