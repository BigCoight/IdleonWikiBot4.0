# Task W64 — Build 1.23 on the wiki: every data page republished, and the new content placed

**Model:** Sonnet 5.5 · **Size:** L · **Touches:** `StatBonusRepo` and the stat facts (from W57), every bot data page (`wiki-update --version 1.23`), subjects whose tables gain rows, articles that name new content, new item, monster, card and map pages, `Module:Bonuses/data.json`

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

5. **Absorbed from W57 (bonus stats split by branch and item, issue #5's two items)**, done on 1.23 with item 4:

**W55's follow-ups** (bonus list hand rows and stacking, merged 2026-10-14; its change note `.claude/changes/W55-skilling-hand-rows.md`):

1. **A Talent Max Level stat**: the 14 talents raising a talent's max level (Str Summore, Agi Again, Wis Wumbo, …) left Talent Points and have no list.
2. **A notes page of its own for the 31 kept mechanic rows** now on `Data:Skilling Bonus Notes`.
3. **Per-branch stats**: `ExpMulti`'s Alchemy EXP branch (the Class EXP list carries Alchemy-only bonuses today), and `ForgeStats`' branches (forge speed, extra bar).
4. **An all-skill AFK stat.**
5. **Equipment and obol totals split by item**, not one row each.

**GitHub issue #5** (`BigCoight/IdleonWikiBot4.0`, "Claude To-Do List (Part 4)"), added 2026-10-14:

6. Every `Data:<Subject> notes` page with `notes` lowercase moved to `Notes`, nothing breaking (readers, Cargo, links; redirects left).
7. Gaming, the Mutation upgrade card: the Chance to Evolve chip shows the level-0 chance by default, not nothing.

8. **Hand-listed bonuses get their stacking** (the maintainer, 2026-10-15): a list's `bonuses=` names a bonus its stat's formula does not read, so it draws no Stacks chip. Broken Time is read by `Town Skill Production`, but `Anvil Production Speed` and `Bubble Cauldron Speed` neither list it nor `include` that stat, though `Template:Skillingbonus/Smithing` (Anvil Production) and `/Alchemy` (Bubble Cauldrons) name it. Trace whether those speeds read the town-skill term; where they do, the stat `includes` it and the chip follows. Then list every `bonuses=` name on the Skillingbonus subpages that draws no chip, and resolve each the same way.

6. **Sneaking's Floors redesigned** (the maintainer, 2026-10-17, with phone screenshots): one card per floor: the boss picture beside the floor number; the loot as a grid of item pictures with names under them (not a bulleted list wrapping every name); stealth as one line (Base) with the Mastery Rank values in a fold-out. Drafted at 375 px and desktop for the maintainer's go.

7. **`old=yes` on `{{ArcadeShop}}`** (the maintainer, 2026-10-17): `{{ArcadeShop|ids=64,37,13,9,73,63,59,71,47|old=yes}}` draws each upgrade's older value where it has one (the value before a build changed it), the current value otherwise. `Module:Arcade/data.json` holds only the current values today (`bonuses`: effect, maxBonus, costToMax, curve…): the bot publishes each changed bonus's previous values and the build they ended in (from the archived builds), and `Module:Arcade`'s `shop` takes `old`. 1.23 changed the Arcade (the Omega tier), so read which bonuses changed in which builds.

## How it runs

1. **Read-only, a stop**: the dry run's changed pages and what changes on each; the new content and where each goes; the code lookups for item 3.
2. **Fixes and new pages**, set by set, each with the maintainer's go.

## Acceptance

Every data page on 1.23; every new row renders; every new item, monster, card and map has its page or a row where its kind does; item 3's rules as the code has them. **CHECK, DON'T RECALL.**
