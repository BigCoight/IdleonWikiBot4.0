"""The spelunking chapters, and what reading a stack of their pages raises."""

from __future__ import annotations

import math
import re

from idleonwikibot.core.extract.arithmetic import real
from idleonwikibot.core.logic.run_rule import RuleRefused, run_rule
from idleonwikibot.facts.world_7.spelunking.spelunking_lore.lore_page_read import (
    LORE_PAGE_READ,
    LorePageReadRecord,
)
from idleonwikibot.models._core.plain_values import TextRows, values_by_position
from idleonwikibot.models.world_7.spelunking.spelunking_lore.chapter import (
    SpelunkingChapter,
    SpelunkingChapterBonus,
)
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.overrides.constants.world_7.spelunking import PAGES_COLUMN
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.items.item_detail_repo import ItemDetailRepo

#: The column :attr:`SpelunkingChapterBonus.required_pages` reads, which the
#: game's read must compare a stack with.

#: The type of the item a chapter's pages are, whose id is the chapter's place and whose display
#: name carries the chapter's name between quotes: ``Chapter Seven 'Burning Crusade'``.
PAGE_TYPE = "Spelunky Page"
CHAPTER_NAME = re.compile(r"'([^']+)'")
#: What the game calls a chapter it pads the list with, before it fills it in.
PADDING = "filler"

#: Decimal places a worked chance is kept to.
PLACES = bot_parameter(12, why="decimal places the bot rounds a fitted value to")


class SpelunkingChapterRepo(Repository[SpelunkingChapter]):
    """`SpelunkChapters`, one entry per chapter.

    The section carries no names, so a chapter is its group's position, and its
    name is the one the game writes on its pages: the item of type ``Spelunky Page``
    whose id is that position, between the quotes of its display name. A chapter
    with no such item is reported and left out rather than published unnamed.

    **A read raises one bonus, and its chance depends on the stack.** The read
    (``facts.world_7.spelunking.spelunking_lore.lore_page_read``) tries the bonuses last first, each with
    its own chance and only where the stack holds that bonus's page count, and
    takes the first bonus whenever it gets that far. So a bonus is likelier
    from a stack too small to try the ones after it; the chances are worked
    for a stack at each size where they change. A build read before the facts
    pass held the read has the chapters without them.
    """

    sections = ("SpelunkChapters",)
    spelunk_chapters_lists = Section(TextRows, "SpelunkChapters")
    place = Place("Spelunking", "Spelunking Lore")
    facts_optional = True

    details: ItemDetailRepo

    def build(self) -> None:
        groups = values_by_position(self.spelunk_chapters_lists)
        names = self._names()
        read = self.fact(LORE_PAGE_READ)
        if read is not None and int(read.pages_column) != PAGES_COLUMN:
            self.version.problem(
                f"{LORE_PAGE_READ.name} compares a stack with column {read.pages_column}, "
                f"not the {PAGES_COLUMN} `required_pages` reads"
            )
            read = None

        for index, rows in groups.items():
            if index not in names:
                self.version.problem(f"chapter {index} has no {PAGE_TYPE} item naming it")
                continue
            bonuses = []
            for position, row in enumerate(rows):
                try:
                    bonuses.append(SpelunkingChapterBonus.from_row(row))
                except ValueError as error:
                    self.version.problem(
                        f"SpelunkChapters[{index}] row {position}: {error}"
                    )
            chapter = SpelunkingChapter(index=index, name=names[index], bonuses=bonuses)
            if read is not None and bonuses:
                try:
                    chapter = _with_reads(chapter, read)
                except RuleRefused as error:
                    self.refused(f"{LORE_PAGE_READ.name}, chapter {index}", error)
            self.add(names[index], chapter)

    def _names(self) -> dict[int, str]:
        """Each chapter's name by its position, from the quoted part of its page item's display name."""
        names = {}
        for one in self.details.as_list:
            found = CHAPTER_NAME.search(str(one.display_name)) if str(one.type) == PAGE_TYPE else None
            if found is not None:
                names[int(one.item_id)] = found.group(1)
        return names

    def is_placeholder(self, key: str, value: SpelunkingChapter) -> bool:
        """The game pads the list with a chapter whose bonuses are called `Filler`.

        Decided from the bonuses of the build in hand, never from a flag the
        override carries: a flag outlives the padding, and on 1.23 it kept the
        seventh chapter off the wiki after the game filled it. A chapter whose
        bonuses are all `Filler` is padding; one with a real bonus is published.
        """
        return bool(value.bonuses) and all("filler" in str(one.name).lower() for one in value.bonuses)


def _with_reads(chapter: SpelunkingChapter, read: LorePageReadRecord) -> SpelunkingChapter:
    """``chapter`` with each bonus's try chance, least pages and chances by stack.

    Raises:
        RuleRefused: If the try's chance cannot be run, or the tries never
            reach the fallback bonus.
    """
    count = len(chapter.bonuses)
    fallback = int(read.fallback_bonus)
    least_stack = math.ceil(float(read.refused_below))
    rule = read.try_chance
    tries: list[tuple[int, float]] = []
    for attempt in range(count):
        bonus = count - (attempt + int(read.tried_from_end))
        chance = real(run_rule(str(rule.expression), (str(rule.input_),), (attempt,), {}))
        tries.append((bonus, chance))
    if fallback not in {bonus for bonus, _ in tries}:
        raise RuleRefused(f"the tries never reach bonus {fallback}")
    least = [
        least_stack if position == fallback else max(least_stack, math.ceil(float(one.required_pages)))
        for position, one in enumerate(chapter.bonuses)
    ]
    thresholds = sorted(set(least))
    chances = [_chances(tries, fallback, least, stack) for stack in thresholds]
    try_chances = dict(tries)
    bonuses = [
        one.model_copy(
            update={
                "try_chance": None if position == fallback else try_chances[position],
                "least_pages": least[position],
                "read_chances": [round(by_stack[position], PLACES) for by_stack in chances],
            }
        )
        for position, one in enumerate(chapter.bonuses)
    ]
    return chapter.model_copy(update={"bonuses": bonuses, "thresholds": thresholds})


def _chances(tries: list[tuple[int, float]], fallback: int, least: list[int], stack: int) -> list[float]:
    """The chance a read of ``stack`` pages raises each bonus, by bonus."""
    found = [0.0] * len(least)
    left = 1.0
    for bonus, chance in tries:
        if bonus == fallback:
            found[bonus] += left
            break
        if stack >= least[bonus]:
            found[bonus] += left * chance
            left *= 1 - chance
    return found
