---
task: W22
bump: minor
format: true
renderer: true
---
- **Three code facts** (`core/extract/`): `killroy_shop` (the bonus rule
  `RandomEvent("KillroyBonuses")`, the tiers' `RiftStuff` rules and the
  offers they open, each bonus offer's purchase and any roll on it, the
  term the shop prints, every reader with the term around its call, the
  `#` roll of a dropped item); `killroy_room` (the end-of-run choice: first
  slot, runs slot, unlock rule, number offered; each upgrade slot's
  effect and drops); `lore_page_read` (a stack read's tries, page column,
  fallback bonus, refused stack size, daily reads, levels gained).
  `core/extract/rule_readers.py` finds every call of a dispatch branch and
  the term around it. Facts pass on 1.22: 89 records, 3 new, the other 86
  unchanged.
- **`KillroySkullShopRepo`** replaces `SkullShopItemRepo` (renamed in
  `renamed.toml`, fields `baseCost`→`price`, `costInc`→`dropsItem`,
  `qty`→`quantity`): column 2 is the drop flag, not a cost step;
  `rewardId` is null on the 14 offers that drop nothing; `rewards` rolls
  `Timecandy#` out (1 HR 0.45, 2 HR 0.5, 4 HR 0.05); `tier`, `unlockedBy`,
  `unlockedAt` (Rift 50, Billroy step 3); `bonus` with its curve
  (`base + gain·L/(half + L)`, solved from the rule and checked at seven
  counts), print rule and readers. Rows 16 and 17 read `Disagrees`: 1.44x
  shown, ×1.01433 applied at 100 purchases, ×1.023 at the cap.
- **`KillroyRoomUpgradeRepo`**, new: six rows keyed by slot 106–111, names
  and wiki pictures from `overrides/tables/killroy_room_upgrades.toml`;
  runs to unlock 0, 2, 16, 36, 64, 100; Skull drops capped at level 900;
  the Talent Point order, 36 drops long.
- **`SpelunkingChapterRepo`** gains `tryChance`, `leastPages`,
  `readChances` per bonus and `thresholds` per chapter. Chapter 4's fourth
  bonus is 0.125; Chapter 6's first bonus needs 100 pages, not the listed
  5,000.
- **`ItemSourceRepo`** reads the shop's rolled-out rewards: the 14 filler
  `Timecandy1` rows and `Timecandy#` are no longer sources; 2 HR and 4 HR
  Time Candy gain the Skull Shop.
- **`repos/rule_text.py`** prints a stored rule as a formula with named
  symbols.
- **Save slots** 228–230 and 467–471 renamed "Killroy Skull Shop purchases,
  …" from the shop's own write (`source = "write"`); the idleon-efficiency
  names ("… podiums") kept in the evidence. `test_save_slots` pins 110
  corroborated transcriptions instead of 117.
- **Wiki subject `killroy`** (`Module:Killroy/data.json`); `wiki/Module_Killroy.lua`,
  `wiki/Data_Killroy_Notes.wiki`; `Module:Spelunking`'s `p.chapters` reads
  its JSON (the Cargo table lacks `Form`, `X1`, `X2`, and the live table drew
  nothing).
- **Developer questions** (`written_questions.toml`): is offer 19 used
  outside the client; are offers 16 and 17 meant to apply as shown.

**Wiki writes**, each with the maintainer's go: `Module:Killroy/data.json`
99467, `Module:Killroy` 99468 and 99473 (the "no reader" line removed),
`Data:Killroy Notes` 99469, `Module:Spelunking/data.json` 99470 (140 fields
added to the 20 chapter rows, nothing else, still 1.21),
`Module:Spelunking` 99471, `User:BigCoight/sandbox/Killroy` 99472,
`Killroy's Slaughterhouse` 99474 (three tables replaced, three sentences
corrected), `Spelunking` 99475 (the chapter table moved under "Lore
Journal"). After a purge: both articles 0 errors, 0 `<BAD NUMBER>`, 0
`1 in INF`, 0 leaked braces; Killroy 20 cards, 0 red links, 16
`ExtraSourceData` rows stored; Spelunking's 3 red links predate the change.
The sandbox page stays; deleting it is the maintainer's.

**Not done:** `reports/save-slots.md` still prints the old names (built from
bundle `84cff975ded2`; a rerun on 1.22 rewrites far more than these rows).
`Module:ItemSource/data.json` is not republished. Main needs
`extract --version 1.22 --facts-only` before the new repositories hold
their code-held fields.

`format: true`: `SkullShopItemRepo` → `KillroySkullShopRepo`, keys
`baseCost`, `costInc`, `qty` removed, `offer`, `price`, `dropsItem`,
`quantity`, `rewards`, `tier`, `unlockedBy`, `unlockedAt`, `bonus` added;
`SpelunkingChapterRepo` adds `bonuses[].leastPages`, `readChances`,
`tryChance` and `thresholds`; `KillroyRoomUpgradeRepo` is new (1.22
export, before and after). `renderer: true`: the eight save slots print
their new names in the deciphered logic (`logic RandomEvent KillroyBonuses`).

**Decisions** 560–569 in `context/decisions/killroy.md`; W20 holds 530–540,
so the architect may renumber. **Rules for the guide** (the maintainer's,
2026-10-02): counts through `{{Numdisplay}}`, a decimal bonus the game
prints (1.44x) as it prints it and an applied multiplier to four decimals
(×1.0143); a claim that nothing uses a value is not published, because the
client's code is not the whole game.

**Suite.** Run in the worktree `wt-W22` with `generated/sections/1.22`
copied from the main checkout and its facts re-extracted: 4,684 passed, 131
skipped (builds 1.00–1.21 not held), 1 failed:
`test_wiki_titles.py::test_a_new_page_is_named_in_title_case` on
`Template:CompanionTable/price`, which fails the same way on `main`.
`ruff check idleonwikibot tests`: clean. `mypy`: 80 errors in 7 files, the
same count and files as `main`; none in a file this task added.
