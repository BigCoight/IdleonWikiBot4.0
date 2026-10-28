"""Where each Superbit sits on the Gaming screen's pages."""

from __future__ import annotations

from idleonwikibot.facts.world_5.gaming.gaming_layout import GAMING_LAYOUT
from idleonwikibot.models.world_5.gaming.gaming_place import GamingPlace
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.gaming.gaming_superbits.gaming_superbit_repo import (
    GamingSuperbitRepo,
)


class GamingSuperbitPlaceRepo(Repository[GamingPlace]):
    """Every `GamingSuperbitRepo` upgrade's place, keyed by its index, from the
    ``gaming_layout`` code fact: page ``index // page``, then rows of
    ``columns``.

    A build extracted before the fact existed holds nothing here.
    """
    place = Place("Gaming", "Gaming Superbits", plumbing=True)

    superbits: GamingSuperbitRepo

    def build(self) -> None:
        found = self.fact(GAMING_LAYOUT)
        if found is None:
            return
        page, columns = found.superbits.page, found.superbits.columns_
        for index in range(len(self.superbits.as_list)):
            spot = index % page
            self.add(str(index), GamingPlace(index=index, page=index // page, row=spot // columns,
                                             column=spot % columns))
