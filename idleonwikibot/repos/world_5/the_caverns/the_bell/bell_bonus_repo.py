"""The bonuses the Hole's bell can roll."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_5.the_caverns.the_bell.bell import BellBonus
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Value
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place

#: The entry of `HolesInfo` holding the bell's bonuses. The game's own logic
#: annotates it `BellBonuss`.
BELL_BONUSES = section_index("HolesInfo", "BellBonuss")


class BellBonusRepo(Repository[BellBonus]):
    """`HolesInfo[59]`, read two entries at a time.

    A description then its per-level value. An odd trailing entry is reported
    rather than paired with nothing -- the pairing is what makes the list
    readable, so a list that no longer pairs is a change worth seeing.
    """

    bonus_values = Value(Texts, "HolesInfo", entry=BELL_BONUSES)
    place = Place("The Caverns", "The Bell")

    def build(self) -> None:
        entries = self.bonus_values.values
        if len(entries) % 2:
            self.version.problem(
                f"HolesInfo[{BELL_BONUSES}] holds {len(entries)} entries, which "
                f"is not a whole number of description-and-value pairs"
            )
        for index in range(len(entries) // 2):
            self.add(
                str(index),
                BellBonus.model_validate({
                    "index": index,
                    "description": entries[index * 2],
                    "value": entries[index * 2 + 1],
                }),
            )
