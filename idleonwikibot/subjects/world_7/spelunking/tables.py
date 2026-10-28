"""Spelunking's smaller tables: elixirs, hauls, amber and chapter bonuses."""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.core.wiki.curves import whole
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.items.stack_cap import STACK_CAP
from idleonwikibot.facts.world_7.spelunking.spelunking_lore.lore_page_read import (
    LORE_PAGE_READ,
)
from idleonwikibot.repos.items.item_repo import ItemRepo
from idleonwikibot.repos.world_7.spelunking.elixirs.spelunking_elixir_repo import (
    SpelunkingElixirRepo,
)
from idleonwikibot.repos.world_7.spelunking.spelunking_amber_repo import (
    SpelunkingAmberRepo,
)
from idleonwikibot.repos.world_7.spelunking.spelunking_haul_repo import SpelunkingHaulRepo
from idleonwikibot.repos.world_7.spelunking.spelunking_lore.spelunking_chapter_repo import (
    SpelunkingChapterRepo,
)
from idleonwikibot.repos.world_7.spelunking.spelunking_page_read_facts import (
    CAP,
    SpelunkingPageReadFacts,
)
from idleonwikibot.subjects._core.shared import name_key, scaling


def spelunking_elixir_rows(source: Source) -> list[dict[str, Any]]:
    """The twelve elixirs, in the order the game lists them.

    The game names none of them -- its name list is twelve copies of ``Name0``
    -- so the position is the identity. The description keeps the game's ``{``
    where the quantity goes and its ``@`` where a line breaks; filling either in
    is presentation.
    """
    return [
        {
            "position": int(one.position),
            "description": str(one.description),
            "quantity": whole(one.quantity),
        }
        for _key, one in source.repo(SpelunkingElixirRepo).items()
    ]


def spelunking_haul_rows(source: Source) -> list[dict[str, Any]]:
    """The twelve things a spelunking object can drop.

    ``colour`` is the game's own three numbers, comma-separated, as it writes
    them. Turning them into a hex code here would decide for a page what it
    wants; the three numbers are what the bundle holds.
    """
    return [
        {
            "position": int(one.position),
            "name": str(one.name),
            "nameKey": name_key(str(one.name)),
            "colour": str(one.colour),
            "x1": whole(one.uses_per_run),
        }
        for _key, one in source.repo(SpelunkingHaulRepo).items()
    ]


def spelunking_amber_rows(source: Source) -> list[dict[str, Any]]:
    """The five amber tiers, base first.

    ``denominator`` goes out as a string. It reaches 1e36, and a page that has
    to print it exactly cannot be handed a float -- Lua's number is one, and
    would write 1e+36.
    """
    return [
        {
            "tier": int(one.tier),
            "denominator": str(one.denominator),
            "colour": str(one.colour),
            "unlockedBy": str(one.unlocked_by),
        }
        for _key, one in source.repo(SpelunkingAmberRepo).items()
    ]


def _quoted(name: str) -> str:
    """A chapter's words, however they are cased or quoted.

    `Chapter One 'The Fear Within'` and the game's own `The fear within` are the
    same chapter said two ways, and this is what makes them match.
    """
    inside = name.split("'")[1] if "'" in name else name
    return " ".join(inside.lower().split())


#: The chapter bonus the levels' rule multiplies by: ``Spelunk("ChapterBonus", chapter, bonus)``.
CHAPTER_BONUS = re.compile(r'_customBlock_Spelunk\("ChapterBonus",(\d+),(\d+)\)')


def spelunking_page_read_rows(source: Source) -> dict[str, Any] | None:
    """The fewest pages a read needs for each count of lore levels, and what raises the count.

    ``rows`` holds, per count, the fewest pages that can give it and the fewest
    that always give at least it (`SpelunkingPageReadFacts`), with no chapter
    bonus to the levels; ``boostedBy`` names the chapter bonus the rule
    multiplies by, read from the rule itself. A row no single stack reaches has
    ``pastCap``, and ``stackCap`` is the most one stack holds.
    """
    repo = source.repo(SpelunkingPageReadFacts)
    rows = [
        {"levels": one.levels, "canFrom": one.can_from, "alwaysFrom": one.always_from,
         **({"pastCap": True} if one.past_cap else {})}
        for one in repo.as_list
    ]
    if not rows:
        return None
    caps = repo.rules(STACK_CAP)
    read = repo.fact(LORE_PAGE_READ)
    found = CHAPTER_BONUS.search(read.levels_gained.expression if read is not None else "")
    boosted = None
    if found:
        chapters = source.repo(SpelunkingChapterRepo).as_list
        chapter, bonus = int(found.group(1)), int(found.group(2))
        if chapter < len(chapters) and bonus < len(chapters[chapter].bonuses):
            boosted = str(chapters[chapter].bonuses[bonus].name).replace("_", " ")
    return {"rows": rows, "boostedBy": boosted, "stackCap": int(caps[CAP].run()) if caps else None}


def spelunking_chapter_rows(source: Source) -> list[dict[str, Any]]:
    """Every chapter bonus, one row each, in the chapter's own order.

    A chapter is not a row -- it is a heading over three to four bonuses -- so
    what is published is the bonuses, each carrying the chapter it belongs to.
    A page draws the heading by grouping on it.

    ``form``, ``x1`` and ``x2`` are the game's own curve for the bonus: the
    function it grows along and the two arguments that function takes. **All
    three or none.** What ``x2`` means depends on the function beside it -- a
    rate under ``add``, an interval under ``intervalAdd`` -- so a page handed one
    without the other has a number it cannot read.

    They are here because the bonus's own sentence needs them. It is written
    with the game's marks -- ``+{% Total Spelunking Efficiency``, ``}x Total
    Amber Found`` -- and both marks are the row's own curve: ``{`` where the
    game writes it as a percentage or a flat number, ``}`` where it writes it as
    a multiplier. Without the curve a page can only drop the mark, and the
    sentence then reads *"x Total Spelunking POW"*.

    ``thresholds`` are the stack sizes at which a read's chances change, the
    chapter's own, and ``readChances`` this bonus's chance for a stack of at
    least each: a page draws one column per threshold. ``leastPages`` is the
    fewest pages that can raise the bonus, which for the first bonus is not
    ``requiredPages``: the game never checks that one.
    """
    #: The chapter's own item -- `Chapter One 'The Fear Within'` -- which is what
    #: a reader collects and what the wiki has a page for. Matched on the words
    #: inside the quotes rather than by position, so an item inserted in the
    #: list cannot shift every chapter onto the wrong page.
    items = {
        _quoted(str(one.display_name)): str(one.display_name)
        for _key, one in source.repo(ItemRepo).items()
        if one.display_name and str(one.display_name).startswith("Chapter ")
    }

    rows: list[dict[str, Any]] = []
    for index, (_key, chapter) in enumerate(source.repo(SpelunkingChapterRepo).items()):
        item = items.get(_quoted(str(chapter.name)), "")
        for order, bonus in enumerate(chapter.bonuses, start=1):
            rows.append(
                {
                    "chapter": index + 1,
                    "chapterName": str(chapter.name),
                    "chapterItem": item,
                    "order": order,
                    "bonus": str(bonus.name),
                    **scaling(bonus.scaling),
                    "requiredPages": whole(bonus.required_pages),
                    "leastPages": bonus.least_pages,
                    "tryChance": bonus.try_chance,
                    "thresholds": list(chapter.thresholds),
                    "readChances": list(bonus.read_chances),
                }
            )
    return rows
