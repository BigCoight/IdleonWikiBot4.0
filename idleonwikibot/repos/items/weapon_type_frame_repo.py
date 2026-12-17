"""Each weapon type's first frame on the weapon's one-frame animations."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import FiguresByKey, whole_of
from idleonwikibot.models.items.weapon_sheet import WeaponTypeFrame
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class WeaponTypeFrameRepo(Repository[WeaponTypeFrame]):
    """One row per weapon type, keyed by the type as the game spells it: ``NumberOfWeaponsMAP``."""

    offsets = Section(FiguresByKey, "NumberOfWeaponsMAP", one=True)
    place = Place("Items", plumbing=True)

    def build(self) -> None:
        for key, offset in self.offsets.values.items():
            self.add(str(key), WeaponTypeFrame(weapon_type=str(key), offset=whole_of(offset)))
