"""Every table a wiki module draws goes through Module:GameTable.

A module that writes `{|` wikitext or `mw.html.create('table')` itself skips
GameTable's layout, card view, pictures, notes and calculator cells. The modules
below drew their own before this check; the list only shrinks, and a count may
only fall.
"""

import re
from pathlib import Path

import pytest

pytestmark = pytest.mark.guard

WIKI = Path(__file__).resolve().parent.parent / "wiki"

OWN_TABLE = re.compile(r"""['"]\{\||\{\|\s|mw\.html\.create\(\s*['"]table""")

# Module page mirror -> tables it still draws by hand.
DRAWS_ITS_OWN = {
    "Module_GameTable.lua": 2,  # the library itself
    "Module_Changelog.lua": 1,
    "Module_FriendBonuses.lua": 1,
    "Module_ItemLookup.lua": 1,
    "Module_ItemRecipeTable.lua": 1,
    "Module_ItemSources.lua": 1,
    "Module_Lab_Rotation.lua": 1,
    "Module_Spelunking.lua": 1,
    "Module_Summoning.lua": 1,
    "Module_Talent.lua": 2,
}


def _own_tables() -> dict[str, int]:
    counts: dict[str, int] = {}
    for path in sorted(WIKI.glob("Module_*.lua")):
        found = sum(1 for _ in OWN_TABLE.finditer(path.read_text(encoding="utf-8")))
        if found:
            counts[path.name] = found
    return counts


def test_no_module_draws_a_table_of_its_own() -> None:
    over = {
        name: found
        for name, found in _own_tables().items()
        if found > DRAWS_ITS_OWN.get(name, 0)
    }
    assert not over, (
        "draw these tables with Module:GameTable (T.draw, T.subject; "
        f"Module:GameTable/doc), not hand-built wikitext: {over}"
    )


def test_the_exception_list_only_shrinks() -> None:
    found = _own_tables()
    lower = {
        name: (allowed, found.get(name, 0))
        for name, allowed in DRAWS_ITS_OWN.items()
        if found.get(name, 0) < allowed
    }
    assert not lower, f"lower DRAWS_ITS_OWN to what each module now draws: {lower}"
