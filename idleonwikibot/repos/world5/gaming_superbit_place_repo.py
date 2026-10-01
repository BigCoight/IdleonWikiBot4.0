"""Where each Superbit sits on the Gaming screen's pages."""

from __future__ import annotations

from idleonwikibot.models.world5.gaming_place import GamingPlace
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.world5.gaming_superbit_repo import GamingSuperbitRepo


class GamingSuperbitPlaceRepo(Repository[GamingPlace]):
    """Every `GamingSuperbitRepo` upgrade's place, keyed by its index, from the
    ``gaming_layout`` code fact: page ``index // page``, then rows of
    ``columns``.

    A build extracted before the fact existed holds nothing here.
    """

    sections = (FACTS,)
    category = "Worlds/5"

    superbits: GamingSuperbitRepo

    def build(self) -> None:
        found = code_fact(self, "gaming_layout")
        if found is None:
            return
        page, columns = found["superbits"]["page"], found["superbits"]["columns"]
        for index in range(len(self.superbits.as_list)):
            spot = index % page
            self.add(str(index), GamingPlace(index=index, page=index // page, row=spot // columns,
                                             column=spot % columns))
