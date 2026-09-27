"""Replace the narrative comments in the item modules with plain statements.

Documentation says what the thing does and what rule it follows. How the rule
was arrived at, and how many rows agreed, belongs in the commit that made it.
"""

from __future__ import annotations

import pathlib
import re

FIX: dict[str, list[tuple[str, str]]] = {
    "wiki/Module_ItemSources.lua": [
        (
            "-- **Measured, not assumed.** Of the non-drop rows, `TaskUnlock` names a page on\n"
            "-- 48 of 48 and `Quest` names one on 5 of 595 -- a quest is not a page, its NPC\n"
            "-- is, which is why `Quest` links the reference instead. Every other kind is\n"
            "-- under a fifth: `Vendor` names a town on 26 of 149, and `GemShop`,\n"
            "-- `PostOffice`, `Bundle` and `Refinery` name a page on none at all. Linking\n"
            "-- those would put red links on pages that have never had one.\n",
            "-- A quest is not a page and its NPC is, which is why `Quest` links the\n"
            "-- reference instead. A shop, the Post Office, a bundle and the refinery name\n"
            "-- no page, so their names are drawn as words.\n",
        ),
        (
            "-- **`ExtraSourceData` is mostly sources the game's own tables do not hold.**\n"
            "-- Measured across the wiki: of 1,224 usable rows, 140 name a source we already\n"
            "-- publish and the rest do not -- 816 for items that have some other source here,\n"
            "-- 236 for items that have none at all. Copper Ore is the plain case: the bot\n"
            "-- sees the chest that drops it, and an editor wrote down the vein it is mined\n"
            "-- from.\n",
            "-- Mostly sources the game's tables do not hold: Copper Ore's chest is read from\n"
            "-- the game, and the vein it is mined from is written here.\n",
        ),
        (
            "        -- `{{{Item}}}` is an unsubstituted parameter from a call somebody got\n"
            "        -- wrong; six rows of the table are that and belong to no item.\n",
            "        -- An unsubstituted parameter belongs to no item.\n",
        ),
        (
            "    -- **Capped, because the row is a line and some items have 224 of these.**\n"
            "    -- Silver Pen and Lucky Lad drop from every monster in the game. The median\n"
            "    -- item has one source and the mean is three, so a cap at six leaves 92% of\n"
            "    -- them whole.\n"
            "    --\n"
            "    -- **The overflow is a link to the table, not a count.** `and 34 more` tells\n"
            "    -- a reader nothing they can act on; the tables this module draws are on the\n"
            "    -- same page and hold every source with its rate, so the row points at them.\n"
            "    -- Only capped when the tail hides more than it costs: standing in for a\n"
            "    -- single source is not worth a line of its own.\n",
            "    -- Capped: an item can have 224 sources and the row is one line. The\n"
            "    -- overflow links the tables on the same page, which hold all of them with\n"
            "    -- their rates. Not capped to hide a single source.\n",
        ),
        (
            "-- **`{{detdrops}}` draws it, not this.** The template takes source, chance and\n"
            "-- quantity positionally and every hand-written drop table on the wiki calls it\n"
            "-- that way, so a table built here renders identically to one an editor typed --\n"
            "-- by construction, rather than by a stylesheet kept in step.\n",
            "-- `{{detdrops}}` draws it, taking source, chance and quantity positionally.\n",
        ),
        (
            "-- **A name is not a page title and this does not pretend otherwise.** `Page` is\n"
            "-- hand-written in the bot's overrides and is the only column that promises to\n"
            "-- be one, so it wins wherever it is filled. A quest links the NPC that gives it\n"
            "-- because that is the page a reader wants and the quest itself has none.\n",
            "-- `Page` is the only column that promises to be a page title, so it wins\n"
            "-- wherever it is filled.\n",
        ),
    ],
    "wiki/Module_ItemUsedIn.lua": [
        (
            "-- The words the Type column uses, taken from the wiki's own vocabulary rather\n"
            "-- than invented: `Module:Usedin` calls a recipe `Smithing` and a quest\n"
            "-- `Quests`, and `UsedinExtraData` -- the table editors fill by hand -- already\n"
            "-- spells Post Office, Construction, Refining, Chip Repository Purchase, Jewel\n"
            "-- Spinner Purchase and Alchemy Bubble.\n",
            "-- The words the Type column uses, as `Module:Usedin` and `UsedinExtraData`\n"
            "-- spell them.\n",
        ),
        (
            "-- Kinds whose `Reference` is an item's internal name and has to be joined to\n"
            "-- `ItemData` before a reader sees it. **Measured**: 1,067 of 1,067 recipe rows\n"
            "-- and 39 of 39 refinery rows resolve, and no other kind resolves at all.\n",
            "-- Kinds whose `Reference` is an item's internal name, joined to `ItemData`\n"
            "-- before a reader sees it.\n",
        ),
        (
            "-- Kinds whose `Reference` is already a page title. `Building` names all 27 of\n"
            "-- its constructions and nothing else names anything.\n",
            "-- Kinds whose `Reference` is already a page title.\n",
        ),
        (
            "-- `{{Numdisplay}}` renders `<BAD NUMBER>` for anything it cannot parse, and\n"
            "-- passes through exactly two literals: `Lots`, which the hand-written rows have\n"
            "-- always used, and this one, which was added beside it.\n",
            "-- `{{Numdisplay}}` passes this and `Lots` through and calls anything else a bad\n"
            "-- number.\n",
        ),
        (
            "-- **Which kinds, read off the wiki rather than guessed.** `UsedinExtraData` is\n"
            "-- unanimous per type: Alchemy Bubble says `Lots` on all 162 rows, Post Office on\n"
            "-- all 118, Refining on all 24, Prayers on all 19, and every other type writes a\n"
            "-- number on every row -- Construction 58, Vials 84, Chips 22, Jewels 21. The\n"
            "-- salt lick is not in their table and the game's own column is named\n"
            "-- `base_cost`, which settles it the same way.\n"
            "--\n"
            "-- **The number stays in the data.** `ItemUses.Quantity` is what the game says\n"
            "-- and a page that wants the base can still ask; this is the reading of it.\n",
            "-- The number stays in `ItemUses.Quantity`; this is the reading of it.\n",
        ),
        (
            "-- **`UsedinExtraData` is mostly this table's own facts with a picture on\n"
            "-- them.** For Fly it holds five rows -- the Post Office, the chip, the bubble,\n"
            "-- the refinery, the vial -- which are the five `ItemUses` already has, written\n"
            "-- out with an icon and a link to the section that explains them. Measured\n"
            "-- across the wiki: 369 item-and-kind pairs appear in both and 363 hold the same\n"
            "-- number of rows, so pairing them up adds presentation and claims nothing new.\n"
            "--\n"
            "-- What it holds beyond that is real and is drawn as written: Bonus Levels,\n"
            "-- Smithing Points, Forging and one Secret, 73 rows no table of the game's\n"
            "-- describes.\n",
            "-- Mostly the same facts `ItemUses` holds, with an icon and a link to the\n"
            "-- section that explains them, which supply the presentation for a matching\n"
            "-- row. What it holds beyond them -- Bonus Levels, Smithing Points, Forging --\n"
            "-- is drawn as written.\n",
        ),
        (
            "-- Which picture an NPC has, or nil for the two that have none.\n"
            "--\n"
            "-- `mw.title(...).file.exists` is an expensive parser call and a page is allowed\n"
            "-- 100, so the answer is remembered: a page has one or two quest rows and the\n"
            "-- same NPC can give several of them.\n",
            "-- Which picture an NPC has, `gif` or `png`, or nil for one that has neither.\n"
            "-- Remembered per NPC: `file.exists` is an expensive parser call.\n",
        ),
        (
            "        -- The hand-written row for the same thing, found by the label both\n"
            "        -- draw: ours says `Power Cauldron: WYOMING BLOOD` and theirs\n"
            "        -- `Wyoming Blood`, and the part after the colon is the half that\n"
            "        -- matches.\n",
            "        -- The written row for the same thing, matched on the label both draw:\n"
            "        -- `Power Cauldron: WYOMING BLOOD` meets `Wyoming Blood` after the\n"
            "        -- colon.\n",
        ),
    ],
    "wiki/Module_ItemLookup.lua": [
        (
            "-- **A shared title is settled by the Slab.** 69 titles are shared by more than\n"
            "-- one item, and in 63 of them exactly one rival is in the Slab; in the other\n"
            "-- six none are, and in none are two. So an item page -- which exists because\n"
            "-- its item is in the Slab -- always names exactly one Slab item, and the\n"
            "-- template needs no argument to find it.\n"
            "--\n"
            "-- The rivals are trophy and nametag replicas, gem shop services, `REPLACE ME`\n"
            "-- and the like: things that get no page of their own. Making every one of the\n"
            "-- 63 pages pass an internal name would be asking an editor to disambiguate\n"
            "-- against items the wiki does not write about.\n",
            "-- A shared title is settled by the Slab: an item page exists because its item\n"
            "-- is in the Slab, and no title is shared by two Slab items. The rivals are\n"
            "-- trophy and nametag replicas, gem shop services and the like, which get no\n"
            "-- page.\n",
        ),
        (
            "    -- The last segment of the title, not the whole of it. **No item's name\n"
            "    -- holds a slash** -- checked on all 2,461 -- so on an item page this is the\n"
            "    -- title and nothing changes. On `User:Someone/sandbox/Copper Ore` it is\n"
            "    -- `Copper Ore`, which is what lets a draft of a page be written and read\n"
            "    -- exactly as the page itself will be, with no argument the real page would\n"
            "    -- not carry.\n",
            "    -- The last segment of the title. No item's name holds a slash, so on an\n"
            "    -- item page this is the title; on `User:Someone/sandbox/Copper Ore` it is\n"
            "    -- `Copper Ore`, so a draft reads as the page will.\n",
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
            print(f"  MISS {path}: {old.splitlines()[0][:64]}")
    file.write_text(text, encoding="utf-8")
    left = [
        line for line in text.splitlines()
        if re.search(r"Measured|measured|\bof \d\d+\b|always used|used to|would have", line)
    ]
    print(f"{path}: {len(left)} narrative line(s) left {left[:2]}")
