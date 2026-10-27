"""The Lore Journal's levels per read and its curves, on build 1.22."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.world_7.spelunking.tables import spelunking_page_read_rows


def test_a_read_gives_one_more_level_each_breakpoint(cut: Callable[..., Version]) -> None:
    reads = spelunking_page_read_rows(Source.for_version(cut(0)))
    assert reads is not None
    rows = reads["rows"]
    # 100 pages, the least a read accepts, always give 1; 144 always give 2.
    assert rows[0] == {"levels": 1, "canFrom": 100, "alwaysFrom": 100}
    assert rows[1]["alwaysFrom"] == 144 and rows[2]["canFrom"] == 144
    # The stack cap, 2,050,000,000 pages, gives 48 or 49: 49 is the first count past it.
    assert reads["stackCap"] == 2_050_000_000
    first_past = next(one for one in rows if one.get("pastCap"))
    assert first_past["levels"] == 49 and not any(one.get("pastCap") for one in rows[:48])
    # The rows run to the nearest level at one quintillion pages; the last is never certain.
    assert rows[-1]["alwaysFrom"] is None and rows[-1]["canFrom"] <= 10**18 < rows[-1]["canFrom"] * 2
    # Each count can come from the stack that guarantees the one before it (exact below float precision).
    assert all(later["canFrom"] == earlier["alwaysFrom"] for earlier, later in zip(rows[1:48], rows[2:49], strict=False))
    assert reads["boostedBy"] == "{% extra Chapter LVs from Pages"


def test_a_chapter_is_padding_only_while_its_bonuses_are_filler(cut: Callable[..., Version]) -> None:
    from idleonwikibot.repos.world_7.spelunking.spelunking_lore.spelunking_chapter_repo import (
        SpelunkingChapterRepo,
    )

    # 1.22's seventh chapter holds three `Filler` bonuses and is left out; 1.23 fills them, and it is published.
    before = SpelunkingChapterRepo.load(cut(0))
    after = SpelunkingChapterRepo.load(cut(1))
    assert len(before.as_list) == len(after.as_list) == 7
    assert "Burning Crusade" not in before.by_key and "Burning Crusade" in after.by_key
    assert [len(one.bonuses) for one in after.by_key.values()] == [3, 4, 3, 4, 3, 3, 3]


def test_every_chapter_name_is_the_one_the_games_pages_carry(cut: Callable[..., Version]) -> None:
    from idleonwikibot.repos.world_7.spelunking.spelunking_lore.spelunking_chapter_repo import (
        SpelunkingChapterRepo,
    )

    for nth in (0, -1):
        version = cut(nth)
        build = version.version
        SpelunkingChapterRepo.load(version)
        mine = version.problems_by_repository().get("SpelunkingChapterRepo", [])
        assert [one for one in mine if "chapter" in one and "name" in one] == [], build
