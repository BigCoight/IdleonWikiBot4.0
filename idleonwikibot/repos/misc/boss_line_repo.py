"""What the bosses say."""

from __future__ import annotations

from idleonwikibot.models.misc.boss_line import BossLine
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.misc.rando_list_repo import RandoListRepo

#: The Massive Troll's three line lists, by their names in
#: `overrides/tables/randolist.toml`, in the order the fight uses them.
TROLL_LINES = ("troll_boss_openers", "troll_minigames", "troll_dying")
#: The speaker the game passes to its dialogue box for those lines.
TROLL = "Massive_Troll"


class BossLineRepo(Repository[BossLine]):
    """Boss dialogue, keyed ``boss:group:index``.

    The Massive Troll's lines are `RANDOlist[73..75]`, read by name; ``group``
    is that name. An empty string is no line and is left out; the lines around
    it keep their positions.
    """

    sections = ()
    category = "Enemies"

    randolist: RandoListRepo

    def build(self) -> None:
        for group in TROLL_LINES:
            try:
                lines = self.randolist.elements(group)
            except KeyError:
                self.version.problem(
                    f"RANDOlist has no entry named {group!r}, so the Massive "
                    f"Troll's {group} cannot be read"
                )
                continue
            for index, text in enumerate(lines):
                if not text:
                    continue
                self.add(
                    f"{TROLL}:{group}:{index}",
                    BossLine(boss=TROLL, group=group, index=index, text=text),
                )
