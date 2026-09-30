"""What a monster drops in Tempest Form, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.models.misc.tempest_drops import TempestDrops
from idleonwikibot.repos.base import Repository

#: What the record is filed under inside the section.
FACT = "tempest_drops"

#: The one row.
ONLY = "tempest"


class TempestDropsRepo(Repository[TempestDrops]):
    """What a monster drops in Tempest Form, from ``_customBlock_Windwalker``: one
    row, ``tempest``, from the ``tempest_drops`` code fact.

    Every rule is keyed by the quantity of the monster's first drop, its coins.
    ``dust_types`` and ``dust_quantities`` give the Compass dust it drops and how
    much (`TempestDrops.dust_type`); ``weapons`` and ``rings`` which Tempest bow
    and ring it can drop; ``weakness_per`` and ``weakness_modulo`` its weakness,
    ``round(coins / per) % modulo``. The four ``*_chance`` values are the
    weapon, ring, stone and Novadust odds before the player's bonuses, and a
    medallion's odds are ``1 / (medallion_base * (1 + floor(map /
    medallion_per)) ** medallion_power)``. A fighting monster needs accuracy of
    its defence over ``accuracy_low_divide`` to be hit 5% of the time, and
    ``accuracy_high_times`` its defence to be hit always.

    A build extracted before the fact existed holds nothing here.
    """

    sections = ("_customblocks",)
    category = "Misc"

    def build(self) -> None:
        if not self.sections_present():
            return
        found = self.section().get(FACT)
        if found is None:
            self.version.problem(f"{FACT} is not in _customblocks; the Tempest drops were not read")
            return
        self.add(ONLY, TempestDrops(**found))
