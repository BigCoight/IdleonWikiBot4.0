# Forge cards and Spelunking's Auto mode

Read for task W17. Numbers are global across this directory. Measured on build
1.22 (`N.js` sha `49a106e5ea60`, offsets in bytes) and the live wiki,
2026-09-30.

---

## What the game does

**479. A forge card is rolled when finished bars leave a slot, on every tab.**
- `_event_ForgeItem`, branch `"ForgeToInventory"` (8,326,839): the moved item
  must be a bar (its name holds `bar` and not `barr`) and more than 3 must move.
  It drops when `ceil(CardChanceBONUS) * moved^0.6 > randomInt(1, CardChance(slot))`,
  one roll and at most one card per collection.
- The card (8,327,061): slot `< 4` is `CardsC16` (Fire Forge), any other slot
  `CardsD16` (Cinder Forge).
- `ForgeEtcDetails("CardChance", t)` (4,096,724): `t < 4` 100, `t < 8` 400,
  `t < 16` 100,000. A tab shows slots `t + 4 * MenuType2TabSelected` (6,830,729).
- `CardChanceBONUS = 1 + ForgeStats(5)/100`, `ForgeStats(5) = 2 * FurnaceLevels[5]`
  (4,090,245): Puff Puff Go gives +2% a level, shown as `CARD_DROP_CHANCE;_+{2 x LV}%`
  (6,854,478), and the roll uses it rounded up: x1 at level 0, x2 at 1 to 50,
  x3 at 51 to 60. Its maximum, 60, is `RANDOlist[42][5]`.
- The article's "the last two tabs do not drop cards" and "one or more cards"
  are both wrong; its upgrade row "+1% ... 60%" is wrong.

**480. Auto mode acts on a counter the engine's update loop runs down.**
- Available when the Shop's `Auto_Button` (SpelunkUpg row 12) or at least one
  `SUPER_AUTO_MODE` (`GemItemsPurchased[43]`, at most 4) is owned and the
  tutorial is done (`OptionsListAccount[478] >= 15`): `Spelunk("CanWeUseAUTO")`
  (10,966,302).
- The button (12,649,220): off to on at tier 0; on, a click raises the tier
  while it is below the Super Auto Mode count, and otherwise turns Auto off.
- `ActorEvents_713._event_4` runs on `whenUpdated`, 100 times a second
  (`STEP_SIZE = 10` ms, 1,589,175). Each update subtracts `1 + t + floor(t/4)`
  from a counter; below -35 it resets to 0 and acts: every 36, 18, 12, 9 or 6
  updates for tiers 0 to 4. An elixir sets it to -15; uncovering the hole sets
  it to 130 (12,580,088).
- An action (12,588,217) uses the first elixir whose rule holds, or swings at
  the best of 25 random spots and steps down one tool when that spot hits fewer
  objects than the tool's stamina cost; once the hole is found it descends,
  after every object is broken when "Full Clear Spelunking Mode"
  (`OptionsListAccount[538]`) is on.
- Elixir rules (12,587,155 to 12,588,072), by position: 1 and 3 when not
  active; 2 once a depth; 4 once the delve's stamina used passes 0.6 of the
  crew's; 5 after a swing fails for POW, when off or decayed below 1x; 6 on a new
  depth at 0.007 per floor cell of the last one; 7 and 8 at once; 9 once a
  depth, not while 6's chain runs; 10 to 12 never.

**481. The Summoning [Expand] toggle is closed as fixed.** Captions carry the
site's `nowrap` class since 2026-09-29; offline renders of the live page (the
wiki's CSS, makeCollapsible and Timeless's table handler replayed, Chrome and
Firefox, 900 and 1366 px) show the toggle whole. The maintainer confirmed it
fixed.

## The maintainer's answers

**482. The values are code facts, built in this task.**
- `forge_card_drop` and `spelunking_auto_mode` in `core/extract/`, each with a
  repository; the wiki reads the repositories.
- Spelunking: an `auto` key on `Module:Spelunking/data.json`, drawn by new
  functions in `Module:Spelunking`. Forging: a new subject publishing
  `Module:Forging/data.json`, drawn by a new `Module:Forging`.
- The articles are one-off edits. Their prose takes every number from the
  module (`value` calls), so no game number is typed into an article.

**483. The Forge Cards section shows the tabs and a table of examples.** The
four tabs with slots, card and roll; the multiplier by Puff Puff Go level; the
chance per collection for real stack sizes at x1 and x3. A chance of 1 is
written "Certain", never `{{Chancedisplay|1}}`.

**484. The Puff Puff Go row is corrected in the same edit**, its numbers from
the forge fact through inline `{{#invoke:Forging|value|...}}` calls.

**485. Notes do not add rows.** `Module:GameTable` applies a note only to a row
the game drew; a note naming another row is reported as matching none. Puff
Puff Go's numbers are game facts and come from the fact, not a note. Filed as
follow-ups for the architect, not built here: a generated Forge upgrade table
(all six upgrades from the game, the wiki's wording in `Data:Forging Notes`),
and `Module:GameTable` letting a notes page add rows the game does not have.

## Written to the wiki, 2026-10-01

**486. `Module:Spelunking/data.json` takes `auto` in place, not a regeneration.**
The live page is build 1.21; regenerating it from 1.22 would also have
published 20 chapter rows and 5 shop rows from other tasks. Both facts and the
Super Auto Mode row read the same from the 1.21 bundle, so the rows are true
for that page. The patch was checked to parse to the live rows plus `auto`.

**487. A draft module is checked against its real `mw.loadJsonData` once the
data page exists.** The loaded tables are read-only proxies whose `#` is 0; a
draft fed a decoded table passes and then fails on the wiki. Lists are counted
with `ipairs`.

**488. Pictures in a generated table are given a size.** The elixir pictures
are 92 px and looked squashed on a phone at their own size; they are held to a
height (`x40px` in a table, `x20px` inside a sentence), which keeps their shape.
