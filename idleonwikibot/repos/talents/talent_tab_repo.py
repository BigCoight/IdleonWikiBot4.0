"""Each talent's tab, by the talent's number, from the tabs `TalentTreeRepo` lays out."""

from __future__ import annotations

from idleonwikibot.models.talents.talent_tab import TalentTab
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.talents.talent_tree_repo import TalentTreeRepo


class TalentTabRepo(Repository[TalentTab]):
    """One row per talent a tab lays out, keyed by its number. **A talent on two tabs takes the first**:
    the class tabs come before the special ones, so a class's talent is never given a special tab."""

    place = Place("Talents")

    trees: TalentTreeRepo

    def build(self) -> None:
        for tree in self.trees.as_list:
            for talent in tree.talents:
                if self.get(str(talent.id)) is None:
                    self.add(str(talent.id), TalentTab(tab=tree.name, special=tree.special))
