"""How the talents are arranged into tabs."""

from __future__ import annotations

from idleonwikibot.models.talent.talent_tree import TalentTree
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.talent.talent_repo import TalentRepo

#: How many talents a class tab shows, and how many a special tab shows. Both
#: are the game's layout and neither is stated anywhere in the data.
PER_CLASS, PER_SPECIAL = 15, 13

#: How many special tabs follow the class tabs.
SPECIAL_TABS = 5

#: The game's blank, used for a class slot it has not filled.
BLANK = "_"


class TalentTreeRepo(Repository[TalentTree]):
    """`TalentOrder` and `ClassNames`, keyed by the tab's name.

    `TalentOrder` is one flat run of talent ids: every class tab's fifteen, then
    every special tab's thirteen. The split is arithmetic, and it checks out
    exactly -- 41 classes at 15 is 615, plus 5 tabs at 13 is 680, which is the
    section's length. 3.0 wrote the 615 down as a literal; it is derived here, so
    a class added to the game moves the special tabs by itself.

    A tab carries talent *ids*. 3.0 embedded a full copy of each talent -- name,
    description, both formulas, and its attack move -- in every tab that showed
    it, so a talent on two tabs was two copies to keep in step.
    """

    sections = ("TalentOrder", "ClassNames")
    columns_from = "TalentOrder"
    category = "Talents"

    talents: TalentRepo

    def build(self) -> None:
        order = self.section("TalentOrder")
        # The first entry of `ClassNames` is not a class: the game writes a `0`
        # there and 3.0 dropped it the same way.
        classes = [str(name) for name in self.section("ClassNames")[1:]]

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
            if name == BLANK:
                continue
            self._tab(
                str(name).replace("_", " ").strip(),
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
            which = int(raw)
            if self.talents.get(str(which)) is None:
                continue
            kept.append(which)
        self.add(name, TalentTree(name=name, special=special, talents=kept))
