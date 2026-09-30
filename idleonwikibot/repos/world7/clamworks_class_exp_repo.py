"""The Clamworks' class EXP multiplier, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.models.world7.clamworks_class_exp import ClamworksClassExp
from idleonwikibot.repos.base import Repository

#: What the record is filed under inside the section.
FACT = "clamworks_class_exp"

#: The one row.
ONLY = "clamworks"


class ClamworksClassExpRepo(Repository[ClamworksClassExp]):
    """The Clamworks' class EXP multiplier, from the class EXP calculation and
    the promotions screen: one row, ``clamworks``, from the
    ``clamworks_class_exp`` code fact.

    With ``P`` promotions won (`OptionsListAccount[464]`), class EXP is
    multiplied by ``1 + max(0, per * (P - above)) / 100``: every promotion past
    ``above`` adds ``per`` per cent. The promotions screen fills the ``}`` of its
    line with that multiplier to two decimals.

    A build extracted before the fact existed holds nothing here.
    """

    sections = ("_customblocks",)
    category = "Worlds/7"

    def build(self) -> None:
        if not self.sections_present():
            return
        found = self.section().get(FACT)
        if found is None:
            self.version.problem(f"{FACT} is not in _customblocks; the Clamworks' class EXP rule was not read")
            return
        self.add(ONLY, ClamworksClassExp(**found))
