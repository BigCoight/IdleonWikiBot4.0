"""Eighth pass: the counts held up as evidence, and the first-person voice."""

from __future__ import annotations

import pathlib

FIX = {
    "wiki/Module_ItemSources.lua": [
        (
            "-- What goes in a Source cell: a link where we know a page, and plain words\n"
            "-- where we do not.\n",
            "-- What goes in a Source cell: a link where a page is known, and plain words\n"
            "-- where none is.\n",
        ),
        (
            "-- free text and ours is built from the game, so `Mining-Copper Vein` has to\n"
            "-- meet `Mining Copper` on something other than the exact string.\n",
            "-- free text and the read one is built from the game, so `Mining-Copper Vein`\n"
            "-- has to meet `Mining Copper` on something other than the exact string.\n",
        ),
        (
            "        -- A source an editor has written down replaces ours describing the same\n"
            "        -- thing: theirs links the section that explains it and names the exact\n"
            "        -- node, which is more than a name.\n",
            "        -- A written source replaces the read one describing the same thing: it\n"
            "        -- links the section that explains it and names the exact node.\n",
        ),
        (
            "            -- The label only. Their link and blurb replace our name; our chance\n"
            "            -- and quantity stay, and the row stays in the table that has a\n"
            "            -- Chance column.\n",
            "            -- The label only. The written link and blurb replace the read name;\n"
            "            -- the chance and quantity stay, and the row stays in the table that\n"
            "            -- has a Chance column.\n",
        ),
    ],
    "wiki/Module_ItemUsedIn.lua": [
        (
            "                -- parameter appends `.png` and an NPC is a `.gif`: 59 of the 61\n"
            "                -- quest-giving NPCs have one. The two that do not -- Dog Bone\n"
            "                -- has only a `.png`, Wavey Wayne has neither -- get no picture\n"
            "                -- rather than a broken one.\n",
            "                -- parameter appends `.png` and an NPC is a `.gif`. An NPC with\n"
            "                -- neither gets no picture rather than a broken one.\n",
        ),
    ],
    "wiki/Template_CompanionTable.wiki": [
        (
            "game's own banner headings and match this wiki's tabs one for one: every\n"
            "companion in each tab is in the group named, 35 of 35 across the three pulled\n"
            "banners.\n",
            "game's own banner headings and match this wiki's tabs one for one.\n",
        ),
        (
            "All three pulled banners carry them, and against this wiki's own figures they\n"
            "reproduce '''Legacy 11 of 11, Fallen Spirits 12 of 12 and Shallow Waters 12 of\n"
            "12'''.\n",
            "All three pulled banners carry them.\n",
        ),
    ],
    "wiki/Template_CompanionTable_row.wiki": [
        (
            "column for a companion and another for its upgraded copy. Every companion's\n"
            "upgraded power is higher, 93 of 93.\n",
            "column for a companion and another for its upgraded copy.\n",
        ),
    ],
    "wiki/Template_DialogueStore.wiki": [
        (
            "348 of the 1,550 lines carry a quest's title, because that is the line offering\n"
            "it. '''A title does not make a line a quest''': two lines carry one without\n"
            "being quests at all — Scripticus's <code>Git Gud</code> and Desert Davey's\n"
            "task-board introduction. That is why this table is not joined to the quest\n"
            "table and the title is stored as text.\n",
            "A line offering a quest carries its title. '''A title does not make a line a\n"
            "quest''': some lines carry one without being quests at all, which is why this\n"
            "table is not joined to the quest table and the title is stored as text.\n",
        ),
    ],
    "wiki/Template_GemShopNote.wiki": [
        (
            "found without an entry here. '''105 of the 109 find a file.'''\n",
            "found without an entry here.\n",
        ),
        (
            "'''It cannot add a row.''' The table shows what the shop sells today, and a\n"
            "purchase the game has stopped offering is not in the data at all. Six are on\n"
            "this wiki and not in the current build, all of them former Limited Specials:\n"
            "Arcanist Crown, Deathblossom Pendant, Demon Horns, Storage Chest, Summer\n"
            "Cooler and Summer Shovel Nametag. A record of those is a hand-written list on\n",
            "'''It cannot add a row.''' The table shows what the shop sells now, and a\n"
            "purchase the game has stopped offering is not in the data at all. A record of a\n"
            "withdrawn purchase is a hand-written list on\n",
        ),
    ],
    "wiki/Template_TalentTable.wiki": [
        (
            "A tab slot whose talent the game has not named is left out: 50 of the 485\n",
            "A tab slot whose talent the game has not named is left out: one of the\n",
        ),
    ],
    "wiki/Template_TalentTable_row.wiki": [
        (
            "an inner join, and 389 of the 485 tab slots have no note.\n",
            "an inner join, and most tab slots have no note.\n",
        ),
    ],
    "wiki/Template_TomeStore.wiki": [
        (
            "It reproduces all 118 levels this page used to list by hand. '''A line added in\n",
            "It carries every level the game defines. '''A line added in\n",
        ),
    ],
}

for path, pairs in FIX.items():
    f = pathlib.Path(path)
    t = f.read_text(encoding="utf-8")
    for old, new in pairs:
        if old in t:
            t = t.replace(old, new, 1)
        else:
            print("  MISS", path, repr(old.splitlines()[0][:60]))
    f.write_text(t, encoding="utf-8")
    print("done", path)
