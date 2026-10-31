"""How the talents are arranged into tabs."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Figures, GameTexts
from idleonwikibot.models._core.types import shipped
from idleonwikibot.models.talents.talent_tree import TalentTree
from idleonwikibot.overrides.constants.talents import PER_CLASS, PER_SPECIAL, SPECIAL_TABS
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.talents.talent_repo import TalentRepo

#: How many talents a class tab shows, and how many a special tab shows. Both
#: are the game's layout and neither is stated anywhere in the data.

#: How many special tabs follow the class tabs.

#: The game's blank, used for a class slot it has not filled.
BLANK = "_"


class TalentTreeRepo(Repository[TalentTree]):
    """`TalentOrder` and `ClassNames`, keyed by the tab's name.

    `TalentOrder` is one flat run of talent ids: every class tab's fifteen, then
    every special tab's thirteen. The split is arithmetic, and it checks out
    exactly -- 41 classes at 15 is 615, plus 5 tabs at 13 is 680, which is the
    section's length. **The 615 is derived, never written down**, so a class
    added to the game moves the special tabs by itself.

    **A tab carries the talents themselves**, not their ids. An id is what a
    reader cannot use, and a tab is the only place a talent is reachable from:
    the 33 tabs lay out 428 of `TalentRepo`'s 680, and 221 of the 252 they leave
    out have no name at all. The 67 slots that repeat a talent already shown on
    another tab are the price, and they are the reason this held ids before.
    """

    talent_order = Section(Figures, "TalentOrder", one=True)
    class_names = Section(GameTexts, "ClassNames", one=True)
    columns_from = "TalentOrder"
    place = Place("Talents")

    talents: TalentRepo

    def build(self) -> None:
        order = [int(one) for one in self.talent_order.values]
        # The first entry of `ClassNames` is not a class: the game writes a `0`
        # there.
        classes = self.class_names.values[1:]

        wanted = len(classes) * PER_CLASS + SPECIAL_TABS * PER_SPECIAL
        if wanted != len(order):
            # Only trim the class list if that is what makes the arithmetic
            # work; otherwise say so and read what is there.
            fits = (len(order) - SPECIAL_TABS * PER_SPECIAL) // PER_CLASS
            if fits > 0 and fits * PER_CLASS + SPECIAL_TABS * PER_SPECIAL == len(order):
                classes = classes[:fits]
            else:
                self.version.problem(
                    f"TalentOrder holds {len(order)} ids, which is not "
                    f"{len(classes)} class tabs of {PER_CLASS} plus "
                    f"{SPECIAL_TABS} special tabs of {PER_SPECIAL}"
                )

        for index, name in enumerate(classes):
            if shipped(name) == BLANK:
                continue
            self._tab(
                name,
                order[index * PER_CLASS : (index + 1) * PER_CLASS],
                special=False,
            )

        start = len(classes) * PER_CLASS
        for tab in range(SPECIAL_TABS):
            at = start + tab * PER_SPECIAL
            self._tab(
                f"Special Talent {tab + 1}",
                order[at : at + PER_SPECIAL],
                special=True,
            )

    def _tab(self, name: str, ids: list[int], *, special: bool) -> None:
        """One tab, with the ids no talent answers to left out."""
        kept = []
        for raw in ids:
            found = self.talents.get(str(int(raw)))
            if found is None:
                continue
            kept.append(found)
        self.add(name, TalentTree(name=name, special=special, talents=kept))
