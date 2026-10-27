"""A trap box's efficiency table, one page per box.

The only page this project writes that is a plain wiki table rather than a
template call: the header is literal markup because the wiki has no template for
it, and it is reproduced exactly rather than tidied.
"""

from __future__ import annotations

from idleonwikibot.core.wiki import template
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.world_3.trapping.trapping_trap_box_repo import (
    TrappingTrapBoxRepo,
)

#: The table's own opening markup, as the wiki's pages carry it.
HEADER = (
    '{| class="wikitable mw-collapsible sortable" id="Trap Efficiency"\n'
    "|+Trap Data\n"
    "!Time\n"
    "!Qty Multi\n"
    "!XP Multi\n"
    "!Shiny Multi\n"
    "!Efficiency\n"
    "|-\n"
)


def pages(source: Source) -> list[tuple[str, str]]:
    """Every trap box's table, by the box's own name."""
    written = []
    for _key, box in source.repo(TrappingTrapBoxRepo).items():
        rows = [
            template.inline(
                "Traps/row",
                "",
                f"minutes={one.time}",
                f"qty={one.qty_x}",
                f"exp={one.exp_x}",
            )
            + "\n"
            for one in box.times
        ]
        written.append(
            (str(box.display_name or _key), template.table(HEADER, rows))
        )
    return written
