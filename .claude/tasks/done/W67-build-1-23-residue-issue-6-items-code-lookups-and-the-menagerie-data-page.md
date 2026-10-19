# Task W67 — Finish build 1.23 on the wiki: every new feature, table and picture

**Model:** Opus · **Size:** L · **Touches:** `Module:Arcade` and its data, `Module:Menagerie` and its data, Breeding's arena tables, Sailing's loot, Royal Armory, the bonus lists' stacking

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, and W64's record: `.claude/context/decisions/build-1-23-open-items.md` (what is done and open) and `fact-breaks-build-1-23.md`. **Lean**: fewest calls, batched scripts, short reports.

## Source

W64 (build 1.23 on the wiki) stopped for usage on 2026-10-17 and was merged as far as it got. Its open items, as it wrote them:

1. **Issue #6**
   - Arcade values by rotation: `Module:Arcade/data.json` keeps each upgrade's older values with the rotations that held them; `{{ArcadeShop|ids=#|rotation=73}}` draws them. Not started.
   - `Luminous Menagerie` unlocks, "The Mobs Drop Omega Arcade Balls": a calculator from the balls found to the chance (the unlock repository already computes the chance at none owned: `OMEGA_COUNT = OptionsListAccount[626]`). Not started.
   - `Breeding#Arena_Bonuses`: the Crucible bonuses as a table of their own. The arena data (`BreedingArenaBonusRepo`, 32 rows) and the Crucible health rule (`hp_hard_by_cycle`) are in the data; no table is drawn. Not started.
   - `Coral Reef`: the Molten Edge fish's animated sprite (needs the game's frames as a GIF, an upload with the maintainer's go) and the table sorted by POW Required. Not started.
2. **Item 3 code lookups.** Royal Armory cost types (Wool Ball id not checked); the captains' LOOT bonus as its own multiplier (1.23 has `Sailing("LootMulti")` and `CaptainEXPmulti`, so the split is in the code: the stat now follows `CaptainEXPmulti`; `LootMulti` has no stat name); No Meal Left Behind's Lv.150 cap and the free What's Under The Log 75% cap were not found in the changed logic and not looked for in the bundle.
3. **Brief extras not done:** a Talent Max Level notes page of its own (the `feeds` lines of the talents now carry the stat); the stacking chips for Broken Time (Anvil Production Speed, Bubble Cauldron Speed) and the other `bonuses=` names without a chip; issue #5 item 7 (Gaming's Mutation card chip) and the `Notes` capitalisation sweep (item 6).
4. **Held:** "(White 1)" and "(White 2)" on the two new Legend Talents: not in the game's data or the code strings searched; belongs on the developer question list or the notes page. Pictures: `File:Legend Talent 41.png`, `42.png` and the new items' pictures are not uploaded (no go given).
5. **Item pages for Singularity Spiral and Omega Arcade Ball** were skipped on purpose: items of their kinds have no pages.
6. **The Menagerie data page** (`Module:Menagerie/data.json`): compare the build from `main` with the live page before any send.
7. **Not mine, failing the same on `main`:** `test_every_registered_repository_builds` on 1.22 (`MenagerieMissionRepo` builds empty with no problem recorded) and on 1.20b (`CardPackCardRepo`).
8. **Local state:** `generated/sections` in `wt-W64` holds copies of 1.22 and 1.23 (gitignored). The shared `generated/sections/1.23` in the main checkout was overwritten once by another worker's facts run: extract into a worktree's own sections root.

Also from issue #6 (2026-10-17):

- `Module:Arcade/data.json`: the bonus and effect fields carry the game's `{` and `}` placeholders; publish them filled or marked as the other subjects' texts are, so no raw `{`/`}` reaches a page.
- Spelunking's Lore Journal section gains Chapter 7, from the game's data.
- Legend Talents, `Big Sig Fig`: "Max Level increased by" shows one source where there are two; every talent's max-level sources listed in full.

The Coral Reef sort and sprite are in W62 (pictures read from the game), not here.

## Also 1.23, from issue #6 (read 2026-10-19)

- The Clamworks: a Scurgeworks section, its upgrades and bonuses, with calculators.
- Luminous Menagerie: the Red Jellyfish explained in more detail, from the game's code.
- `Module:AtomCollider/data.json`: `opens_heading` links `[[Luminous Menagerie]]`, not `[[MenagerieStuff]]`.
- `Module:Companion/data.json`: `DESC2` keeps CompanionDB's value when it equals `DESC` (Sheepie: both "All big bubbles in Alchemy count as equipped"); in `Module:Companion`, an `effectUpgraded` equal to `effect` shows both, the upgraded one ending " (no change in bonus)".
- Construction, Tiny Cog Tiers: the chance for a Tier 11 tiny cog (blank today), from the `tiny_cog_roll` fact.
- Sailing: an upscaled `Sailing Ship Tier 8.png`, and `Sailing Ship Tier 7.png` redone at the size of tiers 1 to 6.
- Spelunking, Lore Journal: Levels per Read expanded from 2 billion pages to 1 quintillion (nearest level).
- Coral Reef: the fish table sorted by POW Required, smallest first; the Molten Edge fish's sprite (`Coral Fishy Orange.gif`) made from its frames; PR #7 (tomxc) merged or superseded.

## How it runs

1. **Read-only, a stop**: each open item's state re-checked on `main` and the live wiki; the Menagerie data page diffed with the live one.
2. **Build and publish** item by item, each with the maintainer's go, every send diffed table by table first.

## Acceptance

Each open item done, or listed with why it stays open; issue #6's boxes ticked as their items land. **CHECK, DON'T RECALL.**

---

## Also from issue #6 (read 2026-10-19, later)

- `Module:SailingShips/data.json`, Ships `f_heads`: the parenthesised parts become tooltips so columns stay narrow: `400 {{Tooltip|(with its grid square)|*}}`, `600 {{Tooltip|(with its grid square and Menagerie unlock)|*}}`.
- Sailing, Sailing Bonuses: a Sailing Loot Value section (1.23 makes the captains' LOOT bonus its own multiplier).
- Construction, Tiny Cogs: under the tiers table, how bonuses raise the chance of a higher-tier cog, the formula, and every source that does, from the game's code.

---

## State at the first hand-off (2026-10-19, merged to main)

Done on the branch, now on `main`: the Scurgeworks `$` fills, the Scurge kill monster, the Red Jellyfish loop and days, the Omega ball drop and the chapter names, read from the game's code by facts. Records: `.claude/changes/W67-residue.md`, `.claude/context/decisions/build-1-23-residue.md`.

**Built, not sent (each needs the maintainer's go, diffed against the live page first):**
- data: `Module:Clamworks/data.json`, `Module:Menagerie/data.json`;
- modules: Clamworks, Menagerie, Breeding, Construction;
- the stacking chips: `Module:Bonuses/data.json`, then `Module:Bonuses`, then purge 82 pages and 2 Skillingbonus templates (review page: `User:BigCoight/sandbox/Build 1.23 Residue/Stacking Chips`).

**Not started:** the Sailing Loot Value section; the Tiny Cogs section on raising a higher-tier chance.

**Still hand-written:** the Multikill text and Clamworks cost formulas (`subjects/clamworks.py`); the jellyfish colours, banner words and panel texts; the 80 hand-listed bonus names (`.claude/context/decisions/stacking-chip-names.md`).

---

## The remaining work, as one Opus task (the maintainer, 2026-10-19)

Everything above that is not yet live, in this order:

1. **Review what the first hand-off read from the code**, against the 1.23 bundle, before any of it is sent: the Omega Arcade Ball chance, the Tier 10 and 11 tiny cog chances, the Scurge EXP rule and Scurgeworks levels, the Red Jellyfish days and re-read multiplier, the Crucible rounds, White 1 and 2, the captains' loot multiplier. Each one confirmed with its code line, or corrected.
2. **The two unstarted sections**, from the code: Sailing Loot Value; Tiny Cogs, how bonuses raise a higher-tier chance, with the formula and every source.
3. **What is still hand-written** (the Multikill text, the Clamworks cost formulas, the jellyfish colours, banner words and panel texts, the 80 hand-listed bonus names): read from the game where the game holds it; the rest kept with its reason.
4. **Send**, batch by batch, each diffed table by table against the live page and sent with the maintainer's go: Clamworks and Menagerie data, the four modules, the stacking chips (with the 82-page purge), the remaining 1.23 data pages, the pictures (one go per upload plan), PR #7 merged or closed.
5. Issue #6's boxes ticked as their items go live.
