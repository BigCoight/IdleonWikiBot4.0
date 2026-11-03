"""Every table a wiki module or template draws goes through Module:GameTable.

A module or template that writes `{|` wikitext or `mw.html.create('table')` itself skips
GameTable's layout, card view, pictures, notes and calculator cells. The pages
below drew their own before this check; the list only shrinks, and a count may
only fall.
"""

import re
from pathlib import Path

import pytest

pytestmark = pytest.mark.guard

WIKI = Path(__file__).resolve().parent.parent / "wiki"

OWN_TABLE = re.compile(r"""\{\||mw\.html\.create\(\s*['"]table""")
DOCUMENTATION = re.compile(r"<noinclude>.*?(</noinclude>|$)", re.S)
LUA_COMMENT = re.compile(r"--.*")

# Module or template mirror -> tables it still draws by hand (Module_GameTable.lua
# is the library itself; comments and a template's documentation are not counted).
DRAWS_ITS_OWN = {
    "Module_Changelog.lua": 1,
    "Module_FriendBonuses.lua": 1,
    "Module_GameTable.lua": 1,
    "Module_ItemLookup.lua": 1,
    "Module_ItemRecipeTable.lua": 1,
    "Module_ItemSources.lua": 1,
    "Module_Lab_Rotation.lua": 1,
    "Module_Spelunking.lua": 1,
    "Module_Summoning.lua": 1,
    "Module_Talent.lua": 2,
    "Template_AreaSection.wiki": 1,
    "Template_CompanionTable.wiki": 1,
    "Template_GemShopTable.wiki": 1,
    "Template_ItemDropHead.wiki": 1,
    "Template_ItemRecipeTabs.wiki": 2,
    "Template_PortalRequirementsTable_head.wiki": 1,
    "Template_SpelunkingBossTable.wiki": 1,
    "Template_SpelunkingHaulTable.wiki": 1,
    "Template_SpelunkingShopTable_Row.wiki": 1,
    "Template_TomeTable.wiki": 1,
}


def _own_tables() -> dict[str, int]:
    counts: dict[str, int] = {}
    for path in sorted(WIKI.glob("Module_*.lua")) + sorted(WIKI.glob("Template_*.wiki")):
        text = path.read_text(encoding="utf-8")
        comments = DOCUMENTATION if path.suffix == ".wiki" else LUA_COMMENT
        text = comments.sub("", text)
        found = sum(1 for _ in OWN_TABLE.finditer(text))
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
