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
from idleonwikibot.facts._core.rules import RuleBranch
from idleonwikibot.facts.shapes.anchors import Screen
from idleonwikibot.facts.shapes.composite import Within
from idleonwikibot.facts.shapes.holes import Int, Named, Number, Raw
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.facts.shapes.rules import BranchRule
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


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


#: A chapter's row of bonuses, ``SpelunkChapters[chapter]``.
CHAPTER = "CustomLists.h.SpelunkChapters[$_]"

LORE_PAGE_READ = Fact(
    name="lore_page_read",
    at=WHOLE_FILE,
    about="what reading a stack of Spelunky Pages raises: the tries, the page counts, the fallback",
    read=Join(
        {
            "test": Pieces(
                (
                    # Each try, last bonus first, or the fallback whenever it is reached.
                    f"$expression > random.randomFloat() && ItemQuantity[$_] >= {CHAPTER}"
                    f"[round({CHAPTER}.length - ($input + $tried_from_end))][$pages_column] || $fallback_bonus == round($_)",
                    # The stack size below which a read is refused, before the chapters are read.
                    Same("if ($refused_below > ItemQuantity[$_]) { $$$ } else { $$$chapters }", alike=("refused_below",)),
                ),
                {
                    "expression": Raw(), "input": Named(), "pages_column": Int(), "tried_from_end": Int(),
                    "fallback_bonus": Int(), "refused_below": Number(),
                    "chapters": Within("CustomLists.h.SpelunkChapters", {}),
                },
                anchor=Screen(named="scripts.ActorEvents_38"),
                layout={"try_chance": ("input", "expression")},
                checks=("chapters",),
            ),
            "daily_reads": BranchRule("Spelunk", "MaxDailyPageReads"),
            "levels_gained": BranchRule("Spelunk", "PageReadingLVgains"),
        },
        spread=("test",),
    ),
    gives=LorePageReadRecord,
    place=Place("Spelunking", "Spelunking Lore"),
)
