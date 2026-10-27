"""Which monsters feed a shared drop table, and how often."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric


class DropTableSourceEntry(Model):
    """One way into a shared drop table.

    ``chance`` is that source's own -- a monster whose list holds
    ``["DropTable1", "0.003", "1"]`` reaches the table three times in a
    thousand. For a mega-rare table reached *through* a rare one, it is already
    multiplied through the chain, so the number reads as the odds from the
    monster rather than from the intermediate table.

    **``rolls`` is how many times the table is rolled, not a count of items.**
    It is the column an item row uses for its quantity. `GenerateMonsterDrops`
    passes `round(rolls * successes)` as the number of attempts on the table,
    and each item the table gives keeps its own quantity, so it is never
    multiplied into one. `Template:DropTable/append` names the same column
    ``rolls``.
    """

    name: str
    chance: Numeric
    rolls: Numeric = 1
    #: The table this source's own list names, which is the one it rolls. For a
    #: mega-rare table reached through a rare one it is still the rare table:
    #: that is what the monster does, and what tells its rows apart.
    through: str = ""

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return f"{self.name} ({self.chance:g})"


class DropTableSource(Model):
    """Every source that reaches one drop table.

    The reverse of a monster's own drop list: `MonsterDropRepo` answers "what
    does this monster drop", and this answers "who drops this table". The wiki
    needs both, and only one of them is a section.
    """

    name: str
    sources: list[DropTableSourceEntry] = []

    class Meta:
        match_on = "name"
        hide = ("sources",)

    def render(self) -> str:
        return f"{self.name}: {len(self.sources)} sources"
