# Task W64 — Build 1.23 on the wiki: every data page republished, and the new content placed

**Model:** Sonnet 5.5 · **Size:** L · **Touches:** every bot data page (`wiki-update --version 1.23`), subjects whose tables gain rows, articles that name new content, new item, monster, card and map pages, `Module:Bonuses/data.json`

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.** **Lean**: fewest calls, batched scripts, short reports.

## Source

Build 1.23 was captured 2026-10-17 (`generated/exported/latest/changelog.md`). The patch notes and their check against the build: `.claude/context/patch-notes-1.23.md` and `patch-notes-1.23-check.md` (13 confirmed, 7 partly, 2 not found, 13 display-only, plus content the notes do not mention).

## What it builds

1. **Every data page on 1.23**: `wiki-update --version 1.23`, dry run first; the changed pages listed with what changed; sent in batches with the maintainer's go. Pages that cannot render a new row (a new tier, a new column) get their subject or module fixed first.
2. **New content placed where it belongs**, each from the game's data:
   - the 5 new coins; Arcade's Omega tier (with Super's 2x; Omega Balls); the Bloodclot artifact (was Enigma Fragment) and its Jelly Operator bonus; the new sailing artifact tier and boat type;
   - one new purchase each in the Liquid Shop, Zenith Market, Jade Emporium and Zuperbit (Gaming); the new Dancing Coral; Research Grid E4 and F4;
   - the Magni Pufferfin (map Molten Edge, HP and EXP changes), its card; the new Coral Reef fish; the Spiked Drink vial; the Chlorine Lumi Gainer atom; the Burned Tunnel cave; the 16 new lab bonuses; 3 new Ninja upgrades; the Singularity Spiral and Celebration Gown items; the Top 0.01% Tome nametag; the new Gem Shop bundles; Companion and Legend Talent changes;
   - each new item, monster, card and map with its page where items of its kind have one.
3. **Changed rules shown as the game now has them**: Royal Armory cost types (Wool Ball); sailing loot (the captains' LOOT bonus as its own multiplier: the check found it still inside the additive bracket, so read it in the code first); No Meal Left Behind's Lv.150 cap and the free What's Under The Log 75% cap (not found in the data: look in the 1.23 bundle's code; the archive holds no code, so read the bundle from the Steam install as `update` does).
4. **The bonus lists**: `Module:Bonuses/data.json` on 1.23, so new bonuses (Menagerie boosts once W63 has their repository, the new card, coral, atom, Omega tier) list where they boost a stat.

## How it runs

1. **Read-only, a stop**: the dry run's changed pages and what changes on each; the new content and where each goes; the code lookups for item 3.
2. **Fixes and new pages**, set by set, each with the maintainer's go.

## Acceptance

Every data page on 1.23; every new row renders; every new item, monster, card and map has its page or a row where its kind does; item 3's rules as the code has them. **CHECK, DON'T RECALL.**
