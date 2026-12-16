"""Ninja Twin slots."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts, number_of, whole_of
from idleonwikibot.models.world_6.sneaking.sneaking_twin import SneakingTwin
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section

#: The `NinjaInfo` entries holding one value per character slot.
UNTIE_BAR_X_OFFSET, START_FLOOR, UNTIE_REQUIRED = section_indexes(
    "NinjaInfo", "SneakingTwinUntieBarXOffset", "SneakingTwinStartFloor", "ActionDisp"
)


class SneakingTwinRepo(Repository[SneakingTwin]):
    """`NinjaInfo[6..8]`, keyed by the character slot.

    The three entries share one index; the starting floors fix how many slots
    there are. A slot a shorter entry does not reach is reported and left out.
    """

    twin_lists = Section(Texts, "NinjaInfo", entries=(START_FLOOR, UNTIE_REQUIRED, UNTIE_BAR_X_OFFSET))
    place = Place("Sneaking", plumbing=True)

    def build(self) -> None:
        found = self.twin_lists
        if found is None:
            self.version.problem(
                f"NinjaInfo has no entry {UNTIE_REQUIRED}; the Ninja Twin slots were at "
                f"{UNTIE_BAR_X_OFFSET}-{UNTIE_REQUIRED}. The array's layout may have changed."
            )
            return
        floors, required, offsets = (one.values for one in found)
        for slot, floor in enumerate(floors):
            try:
                twin = SneakingTwin(
                    slot=slot,
                    start_floor=whole_of(floor),
                    untie_required=number_of(required[slot]),
                    untie_bar_x_offset=number_of(offsets[slot]),
                )
            except (ValueError, IndexError) as error:
                self.version.problem(f"Ninja Twin slot {slot}: {error}")
                continue
            self.add(str(slot), twin)
