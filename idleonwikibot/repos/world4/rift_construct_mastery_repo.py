"""Construct Mastery in the Rift."""

from __future__ import annotations

from idleonwikibot.facts.world4.skill_mastery import SKILL_MASTERY
from idleonwikibot.models.world4.rift_construct_mastery import RiftConstructMastery
from idleonwikibot.repos.base import Repository

#: The record the facts pass writes the Rift's mastery under.
FACT = "skill_mastery"


class RiftConstructMasteryRepo(Repository[RiftConstructMastery]):
    """`_customblocks.skill_mastery`'s Construct lines, keyed by line."""
    category = "Worlds/4"

    def build(self) -> None:
        found = self.fact(SKILL_MASTERY)
        if found is None:
            return
        for row in found.construct_:
            try:
                mastery = RiftConstructMastery.model_validate(
                    {"line": row.line, "level_required": row.level, "bonus": row.text}
                )
            except ValueError as error:
                self.version.problem(f"{FACT} construct {row.line}: {error}")
                continue
            self.add(str(mastery.line), mastery)
