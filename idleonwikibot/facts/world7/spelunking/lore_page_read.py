"""What reading a stack of Spelunky Pages raises, which the game keeps in code.

A stack is read in the inventory's handler (``scripts.ActorEvents_38``), when a
``SPELUNKY_PAGE`` item is dropped on the reading spot::

    99.9 > ItemQuantity[slot] -> refused
    for (i = 0; i < SpelunkChapters[ch].length; i++)
        if (c.randomFloat() < Math.min(.5, (i + .5) / 4)
                && ItemQuantity[slot] >= SpelunkChapters[ch][length - (i + 1)][5]
            || 0 == Math.round(length - (i + 1))) { raise that bonus; break }

``ch`` is the page item's ``ID``. **The bonuses are tried last first**, each
with the chance the ``Math.min`` gives its try, and only where the stack holds
the bonus's own page count; **the first bonus is the fallback**, taken
whenever the loop reaches it, so its page count is never decisive.

The record keeps the try's chance as the game's expression, with the loop
variable it reads, for the repository to run; the column holding a bonus's
page count; how far from the end the first try starts; which bonus is the
fallback; and the stack size below which a read is refused. The daily limit
and the levels a read adds are the ``Spelunk`` branches beside them.
"""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.rules import RuleBranch
from idleonwikibot.facts.shapes.one.lore_pages import LorePageRead
from idleonwikibot.models._core.base import Model


class TryChance(Model):
    """``LorePageReadRecord.try_chance``."""

    input_: str = Field(alias='input')
    expression: str


class LorePageReadRecord(Model):
    """The ``lore_page_read`` record."""

    try_chance: TryChance
    pages_column: int
    tried_from_end: int
    fallback_bonus: int
    refused_below: float
    daily_reads: RuleBranch
    levels_gained: RuleBranch


LORE_PAGE_READ = Fact(
    name="lore_page_read",
    at=WHOLE_FILE,
    about="what reading a stack of Spelunky Pages raises: the tries, the page counts, the fallback",
    read=LorePageRead(),
    gives=LorePageReadRecord,
)
