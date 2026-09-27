"""Second pass: the comments that still tell the story of how a rule was found."""

from __future__ import annotations

import pathlib

FIX: dict[str, list[tuple[str, str]]] = {
    "wiki/Module_ItemSources.lua": [
        (
            "-- The label a reader sees for each `Kind`, taken from what the game does rather\n"
            "-- than invented here: `SourceKind` in the bot documents every one of these in a\n"
            "-- line, and these are those lines shortened to fit a cell.\n",
            "-- The label a reader sees for each `Kind`, from the bot's `SourceKind`\n"
            "-- shortened to fit a cell.\n",
        ),
        (
            "-- The words of a label, lowercased, the short ones dropped. Two labels have to\n"
            "-- meet somewhere other than on the exact string: theirs is free text an editor\n"
            "-- typed and ours is built from the game, so `Mining-Copper Vein` has to be\n"
            "-- recognised as `Mining Copper`.\n",
            "-- The words of a label, lowercased, the short ones dropped. A written label is\n"
            "-- free text and ours is built from the game, so `Mining-Copper Vein` has to\n"
            "-- meet `Mining Copper` on something other than the exact string.\n",
        ),
        (
            "-- **The box's Source row, built from this table rather than from the wiki's\n"
            "-- `ItemSources` blob.** That blob is a second copy of the answer, kept by hand;\n"
            "-- this is the one the tables below the box already draw, so the two cannot\n"
            "-- disagree.\n"
            "--\n"
            "-- Each source once, in the order the item lists them, drops first. A name\n"
            "-- nothing can link is still worth saying: the row is a summary, and a reader\n"
            "-- who wants the rates has the table underneath.\n",
            "-- Built from the same rows as the tables below the box, so the two cannot\n"
            "-- disagree. Each source once, in the order the item lists them, drops first.\n"
            "-- A name nothing can link is still drawn: the row is a summary and the rates\n"
            "-- are in the table underneath.\n",
        ),
        (
            "    -- Split on whether the row has a chance, not on whether it is a drop.\n"
            "    -- `{{detdrops}}`'s middle column is the chance and it draws `1 in INF` for\n"
            "    -- a row without one, which is a rate nobody has ever measured rather than\n"
            "    -- a missing value. 14 drop rows have no chance: they go in the other table,\n"
            "    -- where the Type column says Drop and nothing has to be invented.\n",
            "    -- Split on whether the row has a chance, not on whether it is a drop.\n"
            "    -- `{{detdrops}}` draws `1 in INF` for a row without one, which reads as a\n"
            "    -- rate. A chanceless drop goes in the other table, where the Type column\n"
            "    -- says Drop and no rate is claimed.\n",
        ),
        (
            "            -- **The written row replaces the label, not the row.** Dropping\n"
            "            -- ours and appending theirs moved a drop into the table that has no\n"
            "            -- Chance column, so a 100% drop lost its rate on the way. Their\n"
            "            -- link and blurb are better than our name; our chance and quantity\n"
            "            -- are better than nothing.\n",
            "            -- The label only. Their link and blurb replace our name; our chance\n"
            "            -- and quantity stay, and the row stays in the table that has a\n"
            "            -- Chance column.\n",
        ),
    ],
    "wiki/Module_ItemRecipeTable.lua": [
        (
            "-- **Read off the hand-written pages, not chosen.** A nested recipe there walks\n"
            "-- 3, 40, 80, 120, 160, 200, 240 -- so every level below the first is worth 40\n"
            "-- and the top level is 3 rather than 0. Prehistoric Bracers goes six deep and\n"
            "-- uses all seven.\n",
            "-- The top level is 3 and every level below it is worth 40, as the hand-written\n"
            "-- pages are numbered.\n",
        ),
        (
            "-- **A leaf is a step no deeper step follows** -- the tree read as a list, which\n"
            "-- is the same walk `Module:ItemBox` does to work out a craftable item's sell\n"
            "-- price. It is what the raw materials actually come to.\n"
            "--\n"
            "-- **Shallowest first, because that is the order the hand-written pages use.**\n"
            "-- The steps arrive depth-first, so taking the leaves as they come puts the\n"
            "-- deepest ingredient at the top and an editor's table has it at the bottom.\n"
            "--\n"
            "-- **An item can be a leaf at two depths, and then the shallower one places\n"
            "-- it.** Protectors Pride wants Distilled Water twice -- 15 for the ring it is\n"
            "-- built from and 35 for the ring itself -- and the editors list the 50 among\n"
            "-- the top-level ingredients, not among the deeper ones. Filing it by where it\n"
            "-- was first seen puts it in the wrong group on 16 of 410 recipes; filing it by\n"
            "-- its shallowest gets all 410.\n",
            "-- A leaf is a step no deeper step follows -- the raw materials, the same walk\n"
            "-- `Module:ItemBox` sums for a craftable item's sell price.\n"
            "--\n"
            "-- Shallowest first, as the hand-written pages order them: the steps arrive\n"
            "-- depth-first, which would put the deepest ingredient at the top.\n"
            "--\n"
            "-- An item that is a leaf at two depths is placed by its shallowest. Protectors\n"
            "-- Pride wants Distilled Water 15 deep and 35 at the top, and the 50 belongs\n"
            "-- with the top-level ingredients.\n",
        ),
        (
            "    -- Joined to `ItemData` for the name: the steps hold internal names and\n"
            "    -- `{{ItemDisplay}}` wants the name a reader knows. Checked on all 3,404\n"
            "    -- steps: every one of them has an `ItemData` row, so an inner join drops\n"
            "    -- nothing.\n",
            "    -- Joined to `ItemData` for the name: the steps hold internal names and\n"
            "    -- `{{ItemDisplay}}` wants the name a reader knows. Every step has an\n"
            "    -- `ItemData` row, so an inner join drops nothing.\n",
        ),
        (
            "        -- Silent on purpose. Most items are not craftable and a page saying so\n"
            "        -- on every one of them is noise; the sources table already says where\n"
            "        -- the item does come from.\n",
            "        -- Silent. Most items are not craftable, and the sources table above\n"
            "        -- already says where the item comes from.\n",
        ),
    ],
    "wiki/Module_ItemSections.lua": [
        (
            "-- **Read off a page, not guessed.** Sword Stamp is called with\n"
            "-- `stype=BaseDmg|ftype=add|x1=1|x2=0|i4=5|material=Spore Cap|i6=3|i7=5|i8=10|\n"
            "-- i9=1.2|i10=0|i11={} Base Damage|i12=3`, and every one of the thirteen matches\n"
            "-- a column of our row for `StampA1`. The `i` names are positions in the game's\n"
            "-- own stamp row, which is why they say nothing.\n",
            "-- The `i` names are positions in the game's own stamp row, which is why they\n"
            "-- say nothing on their own.\n",
        ),
        (
            "-- A trap box's tier times are seconds here and minutes there. Checked on\n"
            "-- Cardboard Traps: 1200, 3600, 28800 and 72000 are the 20, 60, 480 and 1200 the\n"
            "-- page is written with.\n",
            "-- A trap box's tier times are seconds here and minutes in the template.\n",
        ),
        (
            "    -- Appended one at a time rather than gathered into a table literal: a\n"
            "    -- literal holding nils has a hole, `ipairs` stops at the first one, and an\n"
            "    -- item is exactly one of these kinds -- so the first entry is nil on almost\n"
            "    -- every page and the loop would end before reaching the section that\n"
            "    -- exists.\n",
            "    -- Appended one at a time: an item is exactly one of these kinds, so a table\n"
            "    -- literal would hold nils and `ipairs` stops at the first.\n",
        ),
        (
            "        -- Silent. Most items have no section of their own, and 2,200 pages\n"
            "        -- saying so is 2,200 lines of nothing.\n",
            "        -- Silent. Most items have no section of their own.\n",
        ),
    ],
    "wiki/Module_ItemLookup.lua": [
        (
            "-- Shared rather than copied into each, because the rule below is a decision and\n"
            "-- five copies of a decision drift.\n",
            "-- Shared by the five item templates rather than copied into each.\n",
        ),
        (
            "-- Enough to hold every rival for a shared title. `Infinite Forge` is 23 gem\n"
            "-- shop services at once, which is the widest.\n",
            "-- Enough to hold every rival for a shared title: `Infinite Forge` names 23 gem\n"
            "-- shop services.\n",
        ),
        (
            "-- `SlabOrder` is `0` on Copper Ore, and `0` is a place in the Slab like any\n"
            "-- other. Comparing against the empty string rather than testing truthiness is\n"
            "-- what keeps the first item in the game from reading as absent.\n",
            "-- `SlabOrder` is `0` on the first item in the Slab, which is a place like any\n"
            "-- other, so this compares against the empty string rather than testing\n"
            "-- truthiness.\n",
        ),
    ],
}

for path, pairs in FIX.items():
    file = pathlib.Path(path)
    text = file.read_text(encoding="utf-8")
    for old, new in pairs:
        if old in text:
            text = text.replace(old, new, 1)
        else:
            print(f"  MISS {path}: {old.splitlines()[0][:70]}")
    file.write_text(text, encoding="utf-8")
    print(f"{path}: done")
