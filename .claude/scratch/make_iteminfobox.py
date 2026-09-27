"""Derive Template:ItemInfoBox from Template:InfoItem, and say what changed.

A copy rather than a rewrite: the box has to look exactly as it does today, and
the only way to be sure of that is to start from the markup that draws it. Every
change below is applied to the saved original and listed.
"""

from __future__ import annotations

import pathlib
import re

SRC = pathlib.Path(".claude/scratch/infoitem.wiki")
OUT = pathlib.Path("wiki/Template_ItemInfoboxLayout.wiki")

text = SRC.read_text(encoding="utf-8")
changes: list[str] = []


def change(what: str, pattern: str, to: str, count: int = 0) -> None:
    global text
    new, n = re.subn(pattern, to, text, count=count, flags=re.S)
    if n == 0:
        raise SystemExit(f"no match: {what}")
    text = new
    changes.append(f"{n:3}  {what}")


# 1. The declaration stays with {{InfoItem}}. A Cargo table has one declaring
#    page and `Items` is theirs; this one only stores into it, which is what
#    keeps {{ItemDetails}} working on its 1,504 pages.
change(
    "drop the #cargo_declare",
    r"<noinclude><!--\n\n### Cargo Declare ###\n-->\{\{#cargo_declare:_table=Items.*?\n\}\}</noinclude>",
    "<noinclude>The '''Items''' table this stores into is declared by "
    "[[Template:InfoItem]]. A Cargo table is declared once.</noinclude>",
    1,
)

# 1b. The store only fires in the article namespace.
#
#     {{InfoItem}} stores from wherever it is called, so drafting an item page
#     in userspace writes a row into the live `Items` table as though the draft
#     were the article -- 200 of them, before this was noticed. {{Fishingaccessory}}
#     already guards the same way and stored nothing.
#
#     `SlabNumGrab` is left outside the guard: it queries `SlabOrder` and sets a
#     variable, and writes nothing.
change(
    "guard the #cargo_store by namespace",
    r"(\{\{#invoke:SlabStuff\|SlabNumGrab\|Item=[^\n]*?\}\})(\{\{#cargo_store:_table=Items)",
    r"\1{{#if:{{NAMESPACE}}||\2",
    1,
)
change(
    "close the namespace guard",
    r"(\|SetName=\{\{\{setname\|Null\}\}\}\n\}\})<!--",
    r"\1}}<!--",
    1,
)

# 2. The set effect comes from ItemSets now, not from a list typed by hand. The
#    hand list is missing Prehistoric and carries `The = +727% Wiki Lies`.
change("set effect switch -> {{{seteffect}}}",
       r"<format>\{\{#switch:\{\{\{setname\|\}\}\}\|Copper=.*?\}\}</format>",
       "<format>{{{seteffect|N/A}}}</format>", 1)

# 3. The Source row comes from our own table.
change("SourcesQuery -> {{{sources}}}",
       r"<default>\{\{#invoke:SourcesQuery\|PullSourcesFromList\|item=.*?\}\}</default>",
       "<default>{{{sources|}}}</default>", 1)

# 4. The anvil block goes: {{ItemRecipe}} draws the recipe now.
change("drop the AnvilCraft query",
       r"\{\{#cargo_query:tables=AnvilCraft.*?\n\}\}\n", "", 1)

# 5. The used-in table goes: {{ItemUsedIn}} draws it now, and drawing both is
#    the same table twice.
change("drop {{Usedin}}", r"\{\{Usedin\}\}\n", "", 1)

# 6. The item's own name, not the page's. Done last, because the targeted
#    replacements above match markup that holds a {{PAGENAME}} of its own.
change("PAGENAME -> {{{name|{{PAGENAME}}}}}",
       r"\{\{PAGENAME\}\}", "{{{name|{{PAGENAME}}}}}")

# 7. The name this template is documented under.
change("rename in the usage block", r"\{\{InfoItem\n", "{{ItemInfoBox\n", 1)

text = text.replace(
    "[[category:infobox templates]]",
    "[[category:infobox templates]]\n"
    "<!-- Derived from Template:InfoItem by scratch/make_iteminfobox.py.\n"
    "     Changes: the item's name rather than the page's, the set effect and\n"
    "     the source row from the bot's tables, and no anvil or used-in block\n"
    "     because {{ItemRecipe}} and {{ItemUsedIn}} draw those. Everything else\n"
    "     is that template's markup unaltered. -->")

OUT.write_text(text, encoding="utf-8")
print(f"{OUT}: {len(text):,} bytes (from {len(SRC.read_text(encoding='utf-8')):,})")
print("\nchanges applied:")
for one in changes:
    print("   ", one)
