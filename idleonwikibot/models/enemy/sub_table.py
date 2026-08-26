"""Which monsters feed a shared drop table, and how often."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Numeric


class SubTableSource(Model):
    """One way into a shared drop table.

    ``chance`` and ``quantity`` are that source's own -- a monster whose list
    holds ``["DropTable1", "0.003", "1"]`` reaches the table three times in a
    thousand. For a mega-rare table reached *through* a rare one, both are
    already multiplied through the chain, so the number reads as the odds from
    the monster rather than from the intermediate table.
    """

    name: str
    chance: Numeric
    quantity: Numeric

    class Meta:
        leaf = True
        match_on = "name"

    def render(self) -> str:
        return f"{self.name} ({self.chance:g})"


class SubTable(Model):
    """Every source that reaches one drop table.

    The reverse of a monster's own drop list: `EnemyTableRepo` answers "what
    does this monster drop", and this answers "who drops this table". The wiki
    needs both, and only one of them is a section.
    """

    name: str
    sources: list[SubTableSource] = []

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return f"{self.name}: {len(self.sources)} sources"
