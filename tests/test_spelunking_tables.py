"""The Lore Journal's levels per read and its curves, on build 1.22."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.spelunking.tables import spelunking_page_read_rows
from idleonwikibot.repos.version import Version


def test_a_read_gives_one_more_level_each_breakpoint(extracted: Callable[[str], Version]) -> None:
    reads = spelunking_page_read_rows(Source.for_version(extracted("1.22")))
    assert reads is not None
    rows = reads["rows"]
    # 100 pages, the least a read accepts, always give 1; 144 always give 2.
    assert rows[0] == {"levels": 1, "canFrom": 100, "alwaysFrom": 100}
    assert rows[1]["alwaysFrom"] == 144 and rows[2]["canFrom"] == 144
    # The stack cap, 2,050,000,000 pages, gives 47 or 48: 48 is never certain.
    assert rows[-1]["levels"] == 48 and rows[-1]["alwaysFrom"] is None
    # Each count can come from the stack that guarantees the one before it.
    assert all(later["canFrom"] == earlier["alwaysFrom"] for earlier, later in zip(rows[1:-1], rows[2:], strict=False))
    assert reads["boostedBy"] == "{% extra Chapter LVs from Pages"
