"""The spelunking chapters."""

from __future__ import annotations

from idleonwikibot.models.world7.spelunking.chapter import (
    SpelunkingChapter,
    SpelunkingChapterBonus,
)
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.overrides import load


class SpelunkingChapterRepo(Repository[SpelunkingChapter]):
    """`SpelunkChapters`, one entry per chapter.

    The section carries no names, so a chapter is its group's position and the
    name comes from `overrides/tables/spelunking_chapters.toml`. The count is checked:
    a chapter added to the game would otherwise be published unnamed, or worse,
    under the name of the one before it.
    """

    sections = ("SpelunkChapters",)
    category = "Worlds/7"

    def build(self) -> None:
        groups = self.section()
        names = load("spelunking_chapters").get("chapter", [])

        if len(names) != len(groups):
            self.version.problem(
                f"SpelunkChapters holds {len(groups)} chapter(s) but "
                f"overrides/tables/spelunking_chapters.toml names {len(names)}"
            )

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
            self.add(
                str(names[index]["name"]),
                SpelunkingChapter(
                    index=index, name=str(names[index]["name"]), bonuses=bonuses
                ),
            )

    def is_placeholder(self, key: str, value: SpelunkingChapter) -> bool:
        """The game pads the list with a chapter called `FILLER`.

        Marked in the override rather than sniffed from the name, so a real
        chapter that happens to be called something odd is never dropped.
        """
        names = load("spelunking_chapters").get("chapter", [])
        if value.index < len(names):
            return bool(names[value.index].get("placeholder"))
        return False
