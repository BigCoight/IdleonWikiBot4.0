"""The Rift's rewards."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_4.rift.rift_bonus import RiftBonus
from idleonwikibot.overrides.constants.world_4.rift import STRIDE
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section

#: Which of the section's seven lists holds the bonuses, and how many values
#: each one takes. The game itself divides the list's length by this.
BONUSES = section_index("RiftStuff", "RiftBonusBonuses")


class RiftBonusRepo(Repository[RiftBonus]):
    """`RiftStuff`'s second list, read five values at a time.

    The stride is the game's own: it loops ``RiftStuff[1].length / 5`` times and
    reads ``5i``, ``5i+1`` and ``5i+2`` of each five. A list whose length is not
    a multiple of five is reported and the remainder left, because a short tail
    means the stride has changed and reading it anyway would misalign every
    bonus after the first.
    """

    sections = ("RiftStuff",)
    bonus_values = Section(Texts, "RiftStuff", entry=BONUSES, one=True, optional=True)
    place = Place("Rift")

    def build(self) -> None:
        held = self.bonus_values
        if held is None:
            self.version.problem(f"RiftStuff has no list {BONUSES}, where the bonuses are")
            return
        flat = held.values
        if len(flat) % STRIDE:
            self.version.problem(
                f"RiftStuff[{BONUSES}] holds {len(flat)} value(s), which is not "
                f"a multiple of the {STRIDE} the game reads per bonus"
            )
        for index in range(len(flat) // STRIDE):
            start = index * STRIDE
            try:
                bonus = RiftBonus.from_row(flat[start : start + STRIDE], index=index)
            except ValueError as error:
                self.version.problem(f"RiftStuff[{BONUSES}] bonus {index}: {error}")
                continue
            self.add(str(bonus.name), bonus)
