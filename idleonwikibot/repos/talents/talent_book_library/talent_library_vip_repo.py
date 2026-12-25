"""The Talent Book Library's VIP shelf."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Figures, Texts
from idleonwikibot.models.talents.talent_book_library.talent_library_vip import (
    TalentLibraryVip,
)
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import RandoListRepo

#: The `RANDOlist` entry holding each book's membership threshold, by its name
#: in `overrides/tables/randolist.toml`.
THRESHOLDS = "vip_membership_star_talent"

#: The shelf's size. The `VIPlibbooksowned` rule counts at most this many, so
#: an eighth value is never a book.
BOOKS = section_column(7)

#: `TalentOrder` position of the first book's talent.
FIRST_TALENT = section_column(641)


class TalentLibraryVipRepo(Repository[TalentLibraryVip]):
    """`RANDOlist[57]` with `TalentOrder[641 + i]`, keyed by the talent's name."""

    randolist: RandoListRepo
    talent_order = Section(Figures, "TalentOrder", one=True)
    icon_names = Section(Texts, "TalentIconNames", one=True)
    columns_from = "TalentOrder"
    place = Place("Talent Book Library")

    def build(self) -> None:
        if self.randolist.get(THRESHOLDS) is None:
            self.version.problem(f"RandoListRepo has no entry {THRESHOLDS}: no VIP books on this build")
            return
        thresholds = self.randolist.elements(THRESHOLDS)
        order = self.talent_order.values
        names = self.icon_names.values
        for index, required in enumerate(thresholds[:BOOKS]):
            position = FIRST_TALENT + index
            if position >= len(order):
                self.version.problem(
                    f"TalentOrder has no position {position} for VIP book {index}"
                )
                continue
            talent = int(order[position])
            if talent >= len(names):
                self.version.problem(
                    f"TalentOrder[{position}] is talent {talent}, past the end of "
                    f"TalentIconNames"
                )
                continue
            try:
                entry = TalentLibraryVip(
                    index=index,
                    talent_id=talent,
                    talent_name=names[talent],
                    membership_required=float(required),
                )
            except ValueError as error:
                self.version.problem(f"VIP book {index}: {error}")
                continue
            self.add(str(entry.talent_name), entry)
