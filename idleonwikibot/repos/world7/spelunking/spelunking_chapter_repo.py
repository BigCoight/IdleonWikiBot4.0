"""The spelunking chapters, and what reading a stack of their pages raises."""

from __future__ import annotations

import math
import re

from idleonwikibot.core.logic.run_rule import RuleRefused, run_rule
from idleonwikibot.facts.world7.spelunking.lore_page_read import (
    LORE_PAGE_READ,
    LorePageReadRecord,
)
from idleonwikibot.models.world7.spelunking.chapter import (
    SpelunkingChapter,
    SpelunkingChapterBonus,
)
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.item.item_detail_repo import ItemDetailRepo
from idleonwikibot.repos.overrides import load
from idleonwikibot.repos.places import Place

#: The column :attr:`SpelunkingChapterBonus.required_pages` reads, which the
#: game's read must compare a stack with.
PAGES_COLUMN = 5

#: The type of the item a chapter's pages are, whose id is the chapter's place and whose display
#: name carries the chapter's name between quotes: ``Chapter Seven 'Burning Crusade'``.
PAGE_TYPE = "Spelunky Page"
CHAPTER_NAME = re.compile(r"'([^']+)'")
#: What the game calls a chapter it pads the list with, before it fills it in.
PADDING = "filler"

#: Decimal places a worked chance is kept to.
PLACES = 12


class SpelunkingChapterRepo(Repository[SpelunkingChapter]):
    """`SpelunkChapters`, one entry per chapter.

    The section carries no names, so a chapter is its group's position and the
    name comes from `overrides/tables/spelunking_chapters.toml`. The count is checked:
    a chapter added to the game would otherwise be published unnamed, or worse,
    under the name of the one before it.

    **A read raises one bonus, and its chance depends on the stack.** The read
    (``facts.world7.spelunking.lore_page_read``) tries the bonuses last first, each with
    its own chance and only where the stack holds that bonus's page count, and
    takes the first bonus whenever it gets that far. So a bonus is likelier
    from a stack too small to try the ones after it; the chances are worked
    for a stack at each size where they change. A build read before the facts
    pass held the read has the chapters without them.
    """

    sections = ("SpelunkChapters",)
    place = Place("Spelunking", "Spelunking Lore")
    facts_optional = True

    details: ItemDetailRepo

    def build(self) -> None:
        groups = self.section()
        names = load("spelunking_chapters").get("chapter", [])
        read = self.fact(LORE_PAGE_READ)
        if read is not None and int(read.pages_column) != PAGES_COLUMN:
            self.version.problem(
                f"{LORE_PAGE_READ.name} compares a stack with column {read.pages_column}, "
                f"not the {PAGES_COLUMN} `required_pages` reads"
            )
            read = None

        if len(names) != len(groups):
            self.version.problem(
                f"SpelunkChapters holds {len(groups)} chapter(s) but "
                f"overrides/tables/spelunking_chapters.toml names {len(names)}"
            )

        self._check_names([str(one["name"]) for one in names])

        for index, rows in enumerate(groups):
            if index >= len(names):
                continue
            bonuses = []
            for position, row in enumerate(rows):
                try:
                    bonuses.append(SpelunkingChapterBonus.from_row(row))
                except ValueError as error:
                    self.version.problem(
                        f"SpelunkChapters[{index}] row {position}: {error}"
                    )
            chapter = SpelunkingChapter(
                index=index, name=str(names[index]["name"]), bonuses=bonuses
            )
            if read is not None and bonuses:
                try:
                    chapter = _with_reads(chapter, read)
                except RuleRefused as error:
                    self.version.problem(f"{LORE_PAGE_READ.name}, chapter {index}: {error}")
            self.add(str(names[index]["name"]), chapter)

    def _check_names(self, names: list[str]) -> None:
        """Each name against the item its pages are: the game names a chapter in that item's display name.

        A chapter the game still pads is called `Filler` there, whatever the override says."""
        pages = {int(one.item_id): one for one in self.details.as_list if str(one.type) == PAGE_TYPE}
        for index, name in enumerate(names):
            page = pages.get(index)
            found = CHAPTER_NAME.search(str(page.display_name)) if page is not None else None
            if found is None:
                self.version.problem(f"chapter {index} ({name}) has no {PAGE_TYPE} item to check its name against")
            elif found.group(1).casefold() not in {name.casefold(), PADDING}:
                self.version.problem(
                    f"overrides/tables/spelunking_chapters.toml names chapter {index} {name!r}; "
                    f"the game's pages call it {found.group(1)!r}"
                )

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
        chance = float(run_rule(str(rule.expression), (str(rule.input_),), (attempt,), {}))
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
