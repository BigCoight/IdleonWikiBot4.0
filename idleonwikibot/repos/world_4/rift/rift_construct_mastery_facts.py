"""Construct Mastery in the Rift."""

from __future__ import annotations

from idleonwikibot.facts.world_4.rift.skill_mastery.skill_mastery import SKILL_MASTERY
from idleonwikibot.models._core.plain_values import whole_of
from idleonwikibot.models.world_4.rift.rift_construct_mastery import RiftConstructMastery
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class RiftConstructMasteryFacts(Repository[RiftConstructMastery]):
    """`_customblocks.skill_mastery`'s Construct lines, keyed by line."""
    place = Place("Rift")

    def build(self) -> None:
        found = self.fact(SKILL_MASTERY)
        if found is None:
            return
        for row in found.construct_:
            try:
                mastery = RiftConstructMastery(
                    line=row.line,
                    level_required=whole_of(row.level),
                    bonus=row.text,
                )
            except ValueError as error:
                self.version.problem(f"{SKILL_MASTERY.name} construct {row.line}: {error}")
                continue
            self.add(str(mastery.line), mastery)
