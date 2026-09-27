# Naming things the game does not name

Asset families, section indices, save slots, the developer question list.
Decision numbers are global across this directory.

**Every entry keeps three things and nothing else:** the rule that binds, the
measurement behind it, and what was tried and failed so it is not retried.

---

## The naming pillar

**22 / 24 (in `foundations.md`) govern this whole file.** A proposal is never a
binding; a plausible name on well-behaved data is the failure mode. Repeated
below only where a decision turns on it.

**67. What the bundle cannot settle goes to `reports/questions-for-the-developer.md`, with its evidence.**
- Asked in one go, not a question at a time. The bar is `overrides/`: a question
  carries what is known, so the answer is a confirmation, not an explanation.

---

## Save slots

**76. A container's shipped namesake must never name its slots.** *Still binds.*
- `save.Research[12]` is the player's research levels, not row 12 of the shipped
  `Research` table.
- Measured: of the three containers sharing a name with a shipped section, the
  slots the logic uses fall *inside* the shipped row count **13 times in 14** —
  confident wrong labels on data that looks perfectly well behaved.

**76b. 76's conclusion — "the numbered save slots are a dead end" — is overruled** (2026-08-27).
- The developer has no documentation on save indexes, so decision 67 has no
  answer waiting; inference is the only route, not the lazy one.
- 76's proposed route was mis-measured: it said start from the game's *writes*
  and implied the rules corpus. The corpus holds **22** indexed writes (it holds
  formulas, which read); the **bundle** holds **8,138 across 949 slots**. Anyone
  following 76's sentence would have found nothing and closed it again.

**76c. `idleon-efficiency` is a second opinion, never a source.**
- Supplied by the maintainer 2026-08-27; its author gave express permission and
  was a 3.0 maintainer, so licence is closed and the weight is "well-informed
  inference", not documentation.
- **The agreement is genuinely independent** — checked: 3.0 never named a save
  index, so nothing we hold shares an origin with their atlas.
- Its `Holes`/`Spelunk` are *player state*; our `HolesInfo`/`Spelunky` are
  shipped tables. The similar names are exactly 76's confusion, so it does not
  answer the three deferred off-by-ones.
- Agreement is strong evidence; disagreement is a finding, not a tie broken in
  their favour. A name from them alone is still a proposal. Provenance is
  recorded per name and **never blended**.

**77. The three suspected off-by-ones stay bound and stay open.**
- `Spelunky[34]`, `Spelunky[37]`, `HolesInfo[52]` keep `evidence = "rule"`.
  Maintainer: *"leave them for now."* Deferred, not missed.

### The save-key table (Task A24)

**The mapping is extracted, not inferred.** The game's own serialiser calls
`addSaveEntryList("OptLacc", getGameAttribute("OptionsListAccount"))`.
- **199 calls yield 175 entries across 174 keys** — 118 literal, 57 per-character.
- Written as a section, `_savekeys.json`, so a key added or renamed shows up in
  the patch report. Deriving on demand would read whatever Steam last overwrote.
- This displaced the brief's route: of `idleon-efficiency`'s 156 `data.get` keys
  **only 69 are real save keys**; the other 87 are its own domain-model names.

**The atlas was harvested by hand; no TypeScript parser was added.**
- **759 of their 774 `.ts`/`.tsx` files fail to parse** under our JavaScript
  grammar, and a regex over source is the banned failure in another language.
  Remaining routes were a new dependency or a person; the maintainer chose the
  person.
- Reading by hand caught what a harvester would swallow: `OptLacc[230]` is read
  as a podium count *and* a boolean unlock in one file, so it was left out.

**A slot's name lives in `overrides/names/save_indexes/` with a verdict, and only `confirmed` binds.**
- A generated document cannot hold hand-transcribed data without being
  overwritten; a second file would split one subject in two.
- `tests/test_save_slots.py` asserts the confirmed set is empty, so a bulk
  promotion must change a test on purpose.

**Ranking rules, each measured rather than assumed:**
- **Counter-shape outranks a value-write.** `OptionsList[1]` is incremented *and*
  assigned `OptionsListAccount[0] - 1`; ranking value-writes first named it after
  the place a starting number came from.
- **A slot written only with a literal is counted, never proposed** — 368 of 949,
  282 of them only ever 0 or 1. Reporting the count makes "unnameable this way" a
  measurement rather than a shrug.
- **Scratch state is never offered as a name.** `x[211] = DNSM.something` is a
  cached computation (decision 65); five transcribed slots would have become
  "DNSM".
- **Where the two routes disagree the report raises it and decides nothing.** The
  test is deliberately weak; most of what it raises is compatible, because the
  container is often the *system* a slot belongs to rather than its meaning.

### Depth (Task A27)

**A slot is keyed by a path of any depth; `index = N` still means `path = [N]`.**
- `save.Breeding[2][4]` was previously inexpressible, and the annotator put
  `Holes[11]`'s row name on the wrong bracket.
- Measured: **1,051 two-dimensional reads, 486 paths, 45 containers** — 1,009 two
  deep, 35 three, 7 four. The synonym leaves all 135 existing entries untouched.

**`find_slot_writes`/`find_slot_reads` walk the chain.** They required the
subscript's object to be `getGameAttribute("X")` directly, so every deep write
was invisible.
- **8,867 writes across 1,420 slots**, from 8,077 across 949. **471 new ones are
  deep**; 2,687 deep reads across 711 slots.

**`Holes[11]` is removed from the atlas; `Holes[9]` is narrowed.**
- `Holes[11]` is a grab-bag — jars, kills, best score, highest round, max time,
  cavern layers — all at different indices. `schematic.extraCalculations` takes
  the whole row; that is a consumer, not a meaning. No name belongs at that depth.
- `Holes[9]` is two blocks in one row (`wellSediment`, and `noteData` at
  `.slice(10, 20)`). Narrowed to the slots it is true of.
- Fourteen of the sixteen transcribed `Holes` entries were fine.

**Two of that brief's stated reasons were wrong; the conclusions survived.**
`GemItemsPurchased` is written at 39 indices (not 0–7) but not at 125;
`Breeding` has deep writes but not at `(2,4)`. So `save.Breeding[2][4]` became
*expressible* without becoming *known*.

### Corroboration, not names (Task A29)

**The write inference has no name to write down; the atlas records its agreement instead.**
- Of **813** write-derived proposals: **508 have no name at all**; of the 305
  named, 117 are English phrases (**every one from the transcription**), 87 bare
  identifiers, **67 a save container's name**, 8 a shipped section's name.
- So the write inference **never produces an English phrase on its own**. Its 162
  `write only` names each name *the container the value was read from*:
  `UserInfo[0]` → "OptionsList" on a slot holding the username. Printing that
  inside a formula is decision 22's failure with a plausible answer in front of it.
- What was being thrown away is the **agreement**: of 143 transcribed slots,
  **106 are reached independently by a write**, 26 are never written, **11 share
  no word** with what the write says. Recomputed every run and recorded nowhere.
- Entries carry `corroborated_by`, `write_evidence`, `unmatched`. **`source` stays
  unblended** — it says where the *name* came from.

**The file's header no longer claims a proposal cannot reach the logic.** It said
so for a fortnight after Task A25 made it untrue.

### What a real save is worth (Task A35)

**A save value refutes on its own. It supports only beside something the code already said.**
- Measured: the saves refute **148** slots (138 called flags that hold something
  else, 10 called counters that hold text) and **name none**.
- Refutations print **first** — the half that cannot become a confident wrong name.

**A refutation is judged on the newest save alone.**
- The oldest save was served `GameVERSION` 111 against the newest's 136, so a
  slot may not be the same slot. **19 slots** differ between readings; the
  cautious one is taken and the older three cannot refute by themselves.

**The 493 constant-written flags get refutations and flips printed, zeros counted.**
- 138 refuted, 41 flipping 0↔1 as corroboration, 144 always 0 and 134 always 1
  counted without a row apiece, 36 unreachable.
- **A zero says nothing**: an account that never reached the content reads 0
  exactly as one that reached it and left it off.

**A length correlation prints only where the container's and section's names share a word.**
- **96** slots hold a list, **78** match some shipped section's size, **six**
  share a word. `reports/unknown-indexes.md` gains the column and it fills 3 of 46.
- Words under four letters dropped, plus `info`, `list`, `data`, `stuff`,
  `bonus` — without that, `BugInfo` matched `RefineryInfo` on being information.

**A report prints a number in full and a string only by its shape.**
- `save.OptionsListAccount[476]` holds a leaderboard record with five other
  players' account names. `text, 109 characters` costs nothing; a name cannot be
  read off a string value anyway.

**The saves and recorded answers are committed, in `outside_data/`.**
- The maintainer's call, given the consequence in full: git keeps the account's
  eleven character names, and other players' names, for good. The dispatch said
  not to and was overruled on the maintainer's own data.
- Buys a fixed path every tool and the suite reads with no argument.

**Nothing was promoted to `confirmed`.** That stays the maintainer's edit.

### The game's own code as oracle (Task A38)

**The live client is not the oracle. The game's own code, run offline, is.**
- The CDP route was built and deleted: it needs the account logged in, claims the
  player's idle time every run, cannot go in the suite, and two runs are not the
  same experiment. `websocket-client` came and went; the dependency set is four.

**`__idleon_cheats__` does not exist, and the brief rested on it.**
- Zero occurrences in the shipped bundle — it is injected by a cheat loader, so
  the brief assumed a modded game. Vanilla assigns to `window` 14 times, all
  `requestAnimationFrame` and audio.

**Exactly one line is added, and it is an accessor rather than a change.**
`function (n) { return eval(n) }`, spliced into module scope.

**Where it goes is found by the parser, and the rule is not "the nearest enclosing function".**
- From any `X._customBlock_Y = function`, it is the nearest enclosing function
  that *declares X*. Injecting into the outer one makes every lookup `undefined`,
  which reads as an empty game rather than a bad offset.

**A stub engine could manufacture agreement, so the harness is validated before use.**
- Against 431 recorded answers: **130 of 353 reproduce exactly.** The rest are
  classified, not hidden — 105 threw, 50 read a cache the game fills during load,
  26 needed a read nothing can supply, 42 differ.
- A difference here is never about one of our rules; it says the environment is
  not the one the client had.

**The caches are warmed by the game and never by us.**
- Populating `DNSM` ourselves would make the harness agree with whatever was put
  in. The batch runs twice and the first pass is discarded, so a memoising rule
  fills the cache from the save with its own code. Worth **+8 agreements, −9
  cold-cache answers**.
- `DNSM.CompanionBon` is written in a scene `init` handler needing the load
  sequence, so `Companions` answers 0 and bonuses multiplying by it come out
  three times small. Counted, not compared.

---

## Shipped names

**109. Internal ids resolve to display names the game already ships. A lookup, not a proposal.**
- Seven tables: `scripts.MonsterDefinitions.Name` (410) and
  `scripts.ItemDefinitions 2–6 .common.displayName` (2,460). **2,796 ids carry one.**
- **The firewall matters more than the join**: this half is provable and applied
  directly; the inference half only ever proposes.
- The first probe said 724 rows because it looked one level in and missed every
  nested `displayName` — **undercounting 3.9x**. Re-measure before building.

**117. The resolver is scoped to a namespace and never falls back.**
- **52 ids exist in both definition tables meaning different things** — `Copper`
  is a mining node *and* `Copper_Ore`; `Crystal1` is `Crystal_Crabal` *and*
  `Desert_Topaz`. All 52 are monster-vs-item; none item-vs-item.
- **Six are live in `CompanionRepo`**, so a flat items-first map names six
  companions after gemstones, confidently, on well-behaved data. A fallback is
  exactly how the wrong answer gets in — decision 24 in a new place.
- Reads `ItemDetailRepo`/`MonsterRepo`, not raw sections: costs two of 2,460
  names, buys the guarantee that a resolved name is one the data layer agrees
  exists.

**118. Fifteen repositories, not six** (maintainer's call, re-measured on 1.20a).
- `DetDrops` 780, `EnemyTable` 353, `EnemyNav` 146, `MapData` 115,
  `DungeonEnemy` 48, `FishingToolkit` 28, `KeychainBonus` 25, `BossDetail` 18,
  `RefineryCost` 9. **2,455 of 2,715 rows named.**
- `EnemyNav`'s docstring refuses the *model* reaching into a repository; the
  resolver sits at repository level, so the stage boundary holds.

**119. Names are stored spaced, in `display_name`.**
- Settled by precedent: `ItemDetail.display_name` and `Monster.name` already
  store `DisplayText`. A second convention makes the same name compare unequal.
- A row the game names nothing is `None`, never the id repeated back. 260 rows
  are `None` and `core/tools/reports/shipped_names.py` lists every one.

**120. `Companion.id` is an internal id, not display text.**
- Typed `DisplayText`, which despaces, so `fm_frog` was keyed as `fm frog` and
  joined nothing. Decision 109's "six companions with no shipped name" was
  **four**; two were lost to the type, not the game.
- Retyped to `str`; verified across 156 JSON exports that this and the new
  `displayName` field are the *only* differences.

**121. `slimeB`'s duplicate is reported, not fixed.**
- Both rows resolve to `Glunko_The_Massive`; row 96 is the game's own unreleased
  placeholder and `add()` keeps the first, so the export publishes the
  placeholder and drops Glunko. It is a placeholder-detection question, and
  folding it in would put an inferred judgement behind 109's firewall.

**129. A display name that is the id repeated back, or `DONTFILL`, is not a name.**
- Measured on 1.20a: **10** are the internal name spelled back, **278** are
  `DONTFILL`, the game's own marker for an unused slot.
- Rejecting them is what lets the family route reach the cards. `DONTFILL` could
  have been kept, but 278 pictures sharing one name is 278 disambiguating
  suffixes.

**132. A card's name comes from the namespace the game's own `Type` field names.**
- `MonsterDefinitions` gives every registration a `Type`: **`Ore` 23, `Tree` 19,
  `Fish` 19, `Bug` 15, `Monster` 334.** A card of the first four is named after
  what the node yields — the copper vein registers as a monster called `Copper`
  and its card is `Copper Ore`.
- Replaced "ask the item table first, then the monster table" — 117's forbidden
  fallback wearing a reason. **58 of 273 card subjects exist in both
  namespaces**; it got 52 right, six wrong, and a hand table of three crystal ids
  patched the difference **until the game added `Crystal4/5/6`**, published as
  `Magma Geode Card`, `Spirit Diamond Card`, `Gem to W7 Card`.
- Verified by re-deriving all 273 both ways: exactly **three** change.
- **The lesson:** a table of exceptions cannot cover a collision the game keeps
  adding to, and it fails silently. A field the game ships can.

**137. Every route that reads a name out of another table is guarded, not just the item route.**
- Phase 4 produced four sheets called `Error` and silently overwrote three:
  `MonsterRepo` calls seven registrations `Error`, `Filler` or
  `UNDER CONSTRUCTION`. Eight names left the catalogue.
- Two silent overwrites now raise: two sheets wanting one GIF filename, and the
  per-monster report dropping a monster's second sheet.

---

## Asset families and images

**74. The scene table is a fourth naming route for `AssetRepo`, and it beats the family route.**
- `scene-15` also splits into family `scene-` at index 15, and the game's own
  table must beat a hand-written binding. Binding `scene-` through
  `asset_families.toml` was rejected for inverting that evidence order.

**75. Twenty proposals per round, and only from real evidence.**
- A family enters a round only if the bundle **builds its filename by name**.
  Padding with size matches would fill it with decision 24's coincidences, so the
  tool prints fewer than twenty rather than reaching.

**122. A family every file of which another route already names is not proposed.**
- **Ten of one round's twenty slots** were families at 100% named, because the
  filename *is* an item's internal name. 72 of 353 gathered families are excluded
  this way, reported **apart from** the 23 confirmed by hand — the two are
  settled by different things.
- A partly-named family stays in: `StampB` at 57 of 58 still has a question.

**131. The `Cards*` families are 1x copies and are left out of the export.**
- Maintainer: *"only keep the 2Cards… just bad naming on the developer."*
  Nothing in either filename says so, so it is written down in
  `overrides/layout/scale_families.toml` — the one override file whose evidence is a
  person rather than the bundle.
- They stay in the **catalogue** and are named (same split as the 2,244 `_x1`
  files, decision 126): the asset diff reads the catalogue to say what a patch
  redrew. 15,196 → **14,914** exported.
- **Exact prefixes, no wildcards.** `Cards*` would take `CardsBorder` and
  `CardsBlank`, and pictures missing from an export look exactly like pictures
  the game does not ship.

**133. The sweep separates "nothing can name this" from "nobody has".**
- Five verdicts: `bound` 308, `keyed` 14, `resource` 238, `family` 6,964,
  `none` **3,409**. The ceiling is 3,409 — pictures with no family to count
  through at all.
- The first draft merged the last two and called it "the game ships no data about
  these", which was 10,373 and **overclaimed**: a family of 330 `FarmCrop`
  pictures is unnamed because its table is one of the 85 still to port.
- `WORTH_BINDING` is `core.tools.assets.asset_families.MIN_MEMBERS`, so this report cannot
  call a family bindable that the proposer never offers.

---

## Sprites

**134. Pillow, and only Pillow.** The project's first dependency taken by
decision rather than necessity.
- `IdleonSprite` uses Pillow, OpenCV and numpy. Measured before asking:
  `Image.getchannel("A").getbbox()` does everything the OpenCV contour pass did,
  so two of three were **shown** unnecessary. numpy was refused: a dependency for
  seconds.
- `save_transparent_gif` is **vendored**, ~150 lines, from Pillow#4644 — Pillow
  paints transparent pixels black saving animated GIFs (#4640). Only signatures
  were touched, so `mypy --strict` covers it.

**135. `resources.mbs` says which sheet is which monster — a sixth naming route.**
- Sprite 2's animation names are the monsters' own registration keys. That is the
  link `IdleonSprite` hardcoded 135 times by hand, and **all 135 come back out of
  the parse with no mismatches**.
- **The correspondence is ordinal, not positional.** 11 of 249 slots ship no
  picture and filenames close over the gaps, so the *k*th animation belongs to the
  *k*th sheet that **exists**. Worked out in `AssetRepo`, where the manifest is in
  hand.
- `Asset.frames` records the count — the field a patch moves when it redraws an
  animation with more frames.

**136. The frame grid is inferred, and one measurement both chooses and checks it.**
- The grid is the one thing about a sheet the game does not ship. Searched
  exhaustively against twenty known grids at every offset: **not in the record.**
- What works is the **frame count**, which the game does ship: the sheet divides
  evenly, the grid holds the frames with no empty trailing row, and **every cell
  after the last frame is transparent**. A grid one column out puts half a frame
  in the next cell, so its padding stops being empty and it is refused.
- Ties break on the envelope of the twenty known cuts: ≤0.24 non-bottom edge
  runs-off per frame, no empty frames, frame 0.83–1.75x as wide as tall, none
  >1.6x median. **20 of 20.**
- **Selecting and checking share one envelope, deliberately.** Two sets of
  thresholds drift, and the pair that disagreed would be the one nobody noticed.
- A verdict is not proof: all twenty samples are world-6 and rift monsters, so a
  long monster falls outside the shape band while cut perfectly — 25 of 97 flagged
  on shape alone. `overrides/sprites/sprite_grids.toml` always wins.
- **A suspect cut is not written.** A monster sliced down the middle is a
  plausible-looking file in place of a real one. `--include-suspect` writes them.
- **Tried and dropped, do not retry:** column-major frame order (explains 1 sheet
  of 231 against row-major's 20 of 20), connectedness (`rift1` is 0% single-blob
  and correct, so it is not a signal), `HeightOfMonster` as frame height (140 of
  223, fails quietly).

**138. Where a monster's sheet and its animations go is one rule in one place.**
- `sprites/grouping.py` answers for both exports; written twice they would drift.
- **A monster is usually several things at once** — 94 of 219 sheets are both a
  world monster and a companion. Each sheet is written **once**, in this order:

  | | Rule | on 1.20a |
  | --- | --- | ---: |
  | 1 | a group in `overrides/sprites/sprite_groups.toml` (`Rift`, `Miniboss`) | 9 |
  | 2 | the world `MapDataRepo` gives | 112 |
  | 3 | `Companion`, where `CompanionRepo` has the monster | 68 |
  | 4 | `_other` | 30 |

- World beats companion on the maintainer's call. The named groups beat both,
  because there the derived answer is true and unhelpful.
- **`CompanionRepo` is the roster.** Rejected first on the reasoning that it lists
  rift monsters; the wiki settles it — **all 65 companions it lists are in the
  table, none missing**. So the folder is derived, with no hand-written list to go
  stale.
- **Two labels were got wrong by guessing at game knowledge.** A `Miniboss` folder
  was built, withdrawn when told titans and minibosses differ, restored when the
  four were confirmed. **Ask first.**
- Measured while looking: **no titan and no world boss has a sprite sheet.**
  Neither folder would hold anything.

**139. A scan that names by position must stop where it loses count, not carry on.**
- `_animations()` skipped records it could not read and the docstring called the
  list "short rather than wrong". **A skipped record in the middle is not one name
  missing; it is every name after it moved along by one.**
- Some records carry two names in a row, so the scan walked past two and came out
  seven short. **58 of 219 named sheets carried another monster's name**, from
  `sprite-2-180` on, and their GIFs shipped in 4.6.0–4.6.2.
- **Nothing failed and no count could see it.** What saw it was the picture:
  declared frame count matched what is drawn **90 of 95** before sheet 180 and
  **11 of 31** after; all 21 sheets with no readable grid were index 183+.
- The scan now **stops at the first record whose shape it cannot hold**. Cost: 130
  of 663 animations. Every named sheet then admits a grid — unresolved 21 → 0.
- **Tried and dropped:** best-fit re-alignment against the pictures (scores 122 of
  133, but it is a *fit* — decision 22 with a plausible answer in front of it);
  refusing only sheets whose count admits no grid (catches 21 of 58, because a
  wrong count often still fits).

**140. The sheet a monster is drawn on can be written down, and an entry always wins.**
- `overrides/sprites/sprite_sheets.toml`: `monster` (registration key), `sheet` (stem),
  `note` (evidence). An entry always wins, because the bindings worth writing are
  the ones the derived answer gets wrong — a gap-fill-only file could never have
  corrected the 58.
- Refused at read time: two entries for one monster, two monsters claiming one
  sheet. The second is the shape of the bug itself.
- **The frame count is looked up by name, not by position.** What the scan lost
  was which file an entry belongs to, not what the entry says.
- **How the 60 were worked out:** animations and files both run one way, so it is
  a monotone alignment scored by evidence. 35 the picture confirms outright; the
  other 25 sit between confirmed neighbours with nowhere else to go. **None is
  contradicted by its picture**, and moving any one costs ≥4 points.
- **All 238 of sprite 2's files accounted for**: 233 animation names, 5 copies
  (found by thumbnail difference, all under 1%). Copies stay unnamed, as 131 did.
- **What pins it:** `tests/test_monster_sheets.py` holds 135 of 135 hand-worked
  pairings — but its highest sheet is `sprite-2-172` and the slide began at 180,
  so **it would not have caught 139**. The check that did is arithmetic: every
  named sheet's frame count must divide its own picture into a grid. 219 sheets in
  half a second, 21 failures the day the names were wrong.

**141. A written-down grid is a vouching, and the way to write it is to look and type.**
- **An override did not release the GIFs**: the audit re-judged the written grid
  against the envelope and withheld it anyway, so the file could not rescue the
  cuts it exists for. An `overridden` grid is no longer re-judged — still audited
  and listed, so a stale entry is visible.
- **Entries are keyed `(monster, sheet)`** — `ghost` ships two sheets, and keying
  on the monster made the second read as a duplicate.
- **`0 x 0` means nobody has looked yet.** Stubs are skipped on read, so the file
  loads exactly as if absent, and an empty file becomes a worklist with a count.
- `core/tools/assets/grid_check.py` draws the grid over the sheet, shows the cells past the
  last frame in a second colour, refuses a grid that cannot hold the frames, and
  writes the entry. The file is edited **as text** so the detector's comments
  survive.
- Of 76 cuts outside the envelope, **44 have only one grid that divides the sheet
  at all**, and **32 are flagged on frame shape alone** — the weakest signal.

### The frame boundaries, which moved three times

**Read the whole chain before touching these. Two counts agreeing is not proof; the bundle is.**

**142 → 161 → Task A26.** Final position, sourced in `ActorEvents_1`:

```
walking: getCurrentFrame() < _MovingFrame || getCurrentFrame() > _DeathFrame - 2
             -> setCurrentFrame(_MovingFrame)
dying:   setCurrentFrame(0 | this._DeathFrame)
```

- **`MovingFrame` is a count of idle frames, the same kind of number as
  `DeathFrame`.** Idle is `frames[:movingFrame]`; the walk starts *at* it.
  (161 reversed 142's "last frame of the idle" reading.)
- **Frame `DeathFrame - 1` belongs to nothing.** A walking monster shows
  `MovingFrame .. DeathFrame - 2`; a dying one starts **at** `DeathFrame`.
  (Task A26; 161 had not read the `- 2` in the clause beside it.)
- It is not a frame lost: **on 170 of 219 sheets it is pixel-identical to frame
  `MovingFrame`** — the strip closing its loop. Including it played the same pose
  twice at the seam, which is the stutter the maintainer saw.
- Corroborated independently: over the corpus a duration run starts at
  `movingFrame` **6 times and at `movingFrame + 1` never**.
- **What the reference tool gets right and wrong:** `IdleonSprite` slices
  `[:movingFrame]` and `[movingFrame + 1:deathFrame]`, so the frame at
  `movingFrame` goes nowhere. Its idle is right and its walk one short — it
  cannot be both, which is why matching its counts would install the next
  off-by-one. After the fix the idle agrees **109 of 109**.
- **Two comparisons do not resolve and should not:** `Bunny` (two monster rows,
  one sheet) and `Cool Bird` (identical markers, the reference splits against its
  own rule).

**162. A monster that never stands still gets no `Idle` file.**
- 43 of 219 sheets have `movingFrame == 0`. The reference writes their walk out as
  `Idle.gif`; **a file under a name that is not what it holds is worse than a file
  that is not there.**
- Cost stated: 40 `Idle` files stop, 33 `Walking` appear, 617 → **610**.

**A GIF has one bit of transparency, so a fade must take pixels away.**
- `_fade` ramped alpha linearly; `save_transparent_gif` keeps a pixel unless alpha
  is exactly zero, so five of six frames were pixel-identical and the sixth a hard
  cut. **693 opaque pixels in every frame of the "fade".**
- Dissolves now by **ordered dither** — a threshold repeating every four pixels,
  spread evenly, identical every run. Rat's death: 693, 564, 470, 349, 218, 125, 0.
- **Neither mistake could be seen in a count.** The export reported six fade
  frames and wrote six; they just all looked the same. Only somebody who knew what
  the animation should look like could tell.

---

## The developer question list

**143. Unnamed columns are asked per column of a section, not per field of ours.**
- A field name is this project's word and `check_vocabulary` refuses it (67); a
  section name and column number are the game's own, so the question needs no
  translation: *"in `CardStuff`, what are columns 2 and 4?"*
- Stops the same question being asked three times: **80 placeholder fields across
  23 repositories, on 74 distinct columns of 21 sections.**

**144. A placeholder field must declare which column it reads; the sweep raises rather than skipping.**
- Eight of the 80 were built by keyword, so the position lived in the repository,
  not the model. Skipping them is a question the developer never gets asked with
  nothing to say it went missing.
- **`Repository.row_path` exists for `BigFishBonusRepo`**: its rows are the
  comma-separated pieces of `Spelunky[18]`, so *"`Spelunky` column 2"* names a
  column that section has not got. **A plausible-looking wrong address is worse
  than an admitted one.**
- Six placeholders sit on models no repository owns; counted in the internal notes
  rather than given an invented address.

**Task A15's rules that outlived the build:**
- Generates the save-slot and ragged-index sections only.
- Verdicts persist in `overrides/names/save_containers.toml` and
  `overrides/names/section_indexes/`, read live rather than trusting a report.
- **A shared section name never silently resolves a save container** (76) — it is
  reported as a caveat, never used to drop a question.
- `reports/questions-internal.md` shares the same pass, so the two cannot drift.
- The public document is checked for this project's vocabulary **at generation,
  and the check is a test.**

**Task A25: a proposed save-slot name is opt-in, per-index, and marked in the rendering.**
- `save.OptionsListAccount[71 ?Dungeon XP]` against confirmed `[71 = Dungeon XP]`.
  The `?` is plain text so it survives a copy-paste; colour alone would not.
- Off by default — verified byte-identical over 60 pages plus `_rules.json` and
  `_residue.json`.
- **The flag may be combined with `--markdown`, on the maintainer's word**, having
  been shown the risk: `_rules.json` is what `archive capture` reads verbatim into
  a capture that can never be regenerated. `_write_markdown` prints a loud
  `WARNING` naming the destination. The pipeline never passes the flag.
- A run with the flag reports **both counts** — confirmed and proposed — so a
  reader can calibrate.

---

## Two traps in the archive's identity, recorded here because they produced wrong names

**An `app.asar` handed over as the bundle is opened, not hashed.**
- `extract <path>/app.asar` is the natural thing to type for a depot download, and
  `load_bundle` hashed the container. The `sha256` is the archive's identity (27),
  so that files a real build under a name nothing else will agree with.
- It did: two builds recovered 2026-08-28 were reported as unrecorded; one hashes
  to `25daf0ee63c5`, which is `1.20` and was in the table all along. Both hashes
  are 64 hex characters — the only tell was `source`, reading `app.asar` where a
  correct extraction reads `app.asar!/distBuild/static/game/N.js`.
- Recognised by **header shape, not suffix**, so a renamed bundle still reads.

**`false` in the version table reads back as nothing, not as `"False"`.**
- `str(False)` is a five-character truthy string that reads as a real build id
  right up to the moment something uses it. Both optional fields go through one
  reader now.

---

## The size test, and the sweep that finished

**196. A family with more files than its table is a question, not an answer.**
- `_covers` admits a family up to `max(4, rows // 10)` files past its table, and
  the report then called any survivor *"the game's own answer and wants only a
  sanity check"*. On a six-row table that floor admits ten files.
- Measured on 1.20c: `ChestB` is 10 files for `ColosseumRepo`'s **6** rows,
  offered in the same words as `Sushi`'s 63 for 63.
- **The threshold is not moved.** It also decides which repositories are listed
  as candidates at all, so changing it changes 269 families' evidence at once.
  What changed is that both counts are printed, and the settled wording, the
  pasteable entry and the ready-to-confirm list are reserved for one file per
  row. A surplus keeps its `?`, which is the marker for a field nothing proved.
- Four stand as answered outright on 1.20c: `Sushi` 63/63, `SushiUpg` 45/45,
  `RGres` 80/80, `HoleUIbuildUpg` 107/107.

**197. The reference is swept per key, and a slot is named at the depth it is read.**
- Measured on 1.20c: **23** of `idleon-efficiency`'s raw save keys carry a
  literal-index read, and **all 23 map one-to-one onto an engine attribute** in
  `_savekeys.json`. Five had been transcribed and `Spelunk` was 3 sites of 17.
  The atlas goes **143 entries across 5 containers to 227 across 22**.
- **Reading rather than parsing caught the correction.** `Spelunk[13]` was
  recorded as *"Epilogue unlocks"* from `spelunk[13][2]` in `tome.tsx:279` — one
  cell of a row, named over the whole row. `coralReef.tsx:67` reads `Spelunk[13]`
  as the Coral Reef upgrade levels. Both are kept, at the depths they are true
  of. This is `Holes[11]` a second time and the same rule catches it.
- **A container read only through a variable index cannot be written down.**
  `Territory` is read as `territory[0]` and `[1]` inside a `forEach` over its
  rows, so the slots are a column of *every* row and a literal path cannot say
  that. It is the twenty-third key, and it is recorded in the override file
  rather than left as a gap nobody would notice.
- Agreement with the write inference: **144 of 227 reached independently, 83
  never written at all, 13 disagreeing** — 63% against the first sweep's 82%,
  because the new containers are read far more than they are written. Three of
  the 13 are a slot the game stores as letters against a write from
  `Number2Letter`, which agrees in substance and fails only the word test.
- **A slot read two ways in one file is still left out.** `Dream[2]` is
  `numberOfActiveChallenges` at `equinox.tsx:269` and upgrade 0's level at
  `:260`; the two agree in substance -- that upgrade's own text says its level is
  the cloud count -- and it is still not proposed, because the rule that catches
  `OptLacc[230]` has to hold where the reading looks harmless. `Dream[0]` is
  proposed; the conflict is reported, not resolved.

**198. A row key that is also a picture's filename is the strongest family evidence there is, and `AssetRepo` has no route for it.**
- Measured: **all 87 keys of `NjEQ` are asset filename stems** — `NjItem0` beside
  `NjItem0.png`. Five open families (`NjItem` 15, `NjTr` 25, `NjTrP` 23, `NjWep`
  9, `NjGem` 8) are exactly its key-prefix groups.
- A family binding cannot use it: a binding maps `family + index` to a row **by
  position**, and one repository holds all 87 rows, so only the first prefix
  would line up. The routes `AssetRepo` has are the item table, the monster
  table, `resources.mbs`, the sprite sheet, the scene table and a confirmed
  family binding. **None of them is "a repository whose key is this stem".**
- Recorded rather than built: a seventh naming route is a decision, and the four
  earlier ones each carry a rule about which beats which.

---

## Everything carries a verdict (Task A50)

**These are unnumbered on purpose: a second worktree was open while they were
written, so the architect assigns the numbers at merge.**

### What moved, and what did not

**The default is inverted and decision 22 is untouched.** Until now nothing was
named unless the evidence proved it; from here **every row carries a verdict and
the evidence is what you sort by**. What decision 22 governs is what *binds* --
what reaches the export, the pages and the wiki -- and that has not moved a
line: only `confirmed` binds, confirming is still the maintainer's act, and
`logic --markdown` without `--with-proposals` writes the same 57 pages and the
same `_rules.json` byte for byte.

**Nothing was promoted.** 176 rows are confirmed across the whole project and
every one of them was confirmed before this task ran.

### One schema, seven subjects, and the numbers on 1.20c

| Subject | Rows | Confirmed | Proposed | Rejected | Nothing reaches |
| --- | ---: | ---: | ---: | ---: | ---: |
| save slot | 2,270 | 0 | 1,191 | 0 | 1,079 |
| section index | 500 | 84 | 347 | 0 | 69 |
| slot span | 7 | 0 | 0 | 0 | 7 |
| rule input | 592 | 0 | 426 | 0 | 166 |
| asset family | 354 | 36 | 28 | 0 | 290 |
| dispatch function | 236 | 56 | 0 | 0 | 180 |
| unread table | 136 | 0 | 4 | 0 | 132 |
| **all** | **4,095** | **176** | **1,996** | **0** | **1,923** |

**Coverage is measured over rows with a verdict, not rows with a name.** 47% of
this game's unnamed things are reached by nothing at all, and that is the
deliverable as much as the 1,996 are.

**84 of the 153 stored section-index names bind; the other 69 do not**, because
their label claims more than one entry of its section. A name that names five
rows names none of them, so those are `unreachable` with `shared-label`
recorded rather than counted as coverage.

### Confidence is derived, and the function is written down

Four bands and a floor. Every one has a worked example in `reports/naming.md`;
the rule lives in `core/naming/verdicts.py` and nowhere else.

| | | 1.20c |
| ---: | --- | ---: |
| **0.9** | two independent routes agree, sharing a word of four letters | 132 |
| **0.7** | one strong route, nothing against it | 175 |
| **0.4** | two routes reach it and read it differently | 14 |
| **0.2** | one weak route -- it names the system, so the row carries **no name** | 1,675 |
| -- | no route at all: `unreachable`, with the routes tried recorded | 1,923 |

- **Pairs are formed on *reaching* the row, not on naming it.** The game
  stepping a counter up from its own contents reaches a slot another way and
  contradicts nothing, so it corroborates. This is the rule `save_slots.py`
  already used, kept in one place rather than two.
- **Agreement counts only between routes declared independent**, and the
  declaration is a list of pairs in the module. A new route corroborates nothing
  by arriving; somebody checks it first, the way `idleon-efficiency` was checked.
- **The write inference reaches slots and never names one.** What it names is
  the container the value came out of -- `save.UserInfo[0]` out of
  `OptionsList`, on a slot holding the username. It carries a name for the word
  test and can never propose one.
- **The word test splits camel case**, the same way the save-slot report does.
  Without that `Dungeon XP` and `DungeonXP` are two different answers and the
  pair is reported as contradicting itself.
- **A size or shape match is not a route at all** and scores nothing.

### `unreachable` is the answer where no route reaches, and it is recorded

Every one carries its `tried` list, so the next round does not run the same
routes again. `save.TowerInfo[9..17]` is the worked example the maintainer gave
and the tool produces it: **nine slots, none of them named, and no route.**

**The dispatch-function shortfall is two different things and only one is a
gap.** Of 236 `_customBlock_` functions, 56 dispatch on a string key and are the
corpus; **149 take their arguments straight**, so the compiler left no key and
the body is one anonymous rule; and **32 take no arguments at all and every one
is a data function** -- they ship tables the extractor already reads as
sections. So "179 of 236 uncovered" is true and misleading: a third of it is not
logic, and modelling it as a naming gap puts 32 tables in a queue with nothing
to ask about them.

### The review queue is ordered, and what it orders by

**(corpus reads + 1) x (1 - confidence)**, and the plus one is load-bearing.
Measured: **no save slot is read by forty rules** -- `save.UserInfo[0]` at 30 is
the most, 14 slots reach ten, and 383 of 596 are read exactly once. Multiplying
by the bare count sends a third of the queue to score nought, where the ordering
says nothing at all.

**Corpus reads and not bundle reads.** The bundle's most-read slots are
`PlayerMoveMaps[0]` at 1,989 and `PixelHelperActor[0]` at 1,484 -- engine
plumbing, drawn on screen and never printed on a page. What a name changes is
what the pages say.

**Impact is "how many things this name would name"**, in each subject's own
unit: rules for a slot, an index or an input; pictures for an asset family;
branches for a dispatch function. The units differ because the artefacts do and
the question does not.

### Confirming stays a person's act, one row at a time

- **There is no bulk path and there is no shape of request that could carry
  one.** `/review/decide` takes one key; `store.decide` takes one key; sending
  two `key` values decides the first and leaves the second alone. The rule is an
  absent code path rather than a remembered check.
- **An edit from the app writes the file a person would have edited**, as text,
  so comments between entries survive and the two routes cannot disagree about
  the result.
- **Rejecting is the same shape of request as accepting.** A rejection keeps the
  name that was turned down -- that is the whole reason the verdict exists --
  and it is carried through the atlas merge, so a regeneration cannot resurrect
  it. Verified: rejected, regenerated twice, still rejected, and it reaches no
  page even behind `--with-proposals`.
- **A row with evidence and no name offers nothing to accept**, and the view
  says so rather than showing a button that could only write a blank.
- **No typed confirmation, and decision 153's own reasoning is why.** Typing a
  label back is an act about *that capture*; this is already an act about one
  named thing with its evidence beside it, it writes one entry into a file that
  is in git, and nothing about it reaches `archive/`.

### The store is five folders, and two of them are folders of files

Which folder a file is in says what kind of claim it makes: `names/` needs
evidence, `layout/` cannot have any, `tables/` is data the game ships nothing
for, `sprites/` is which sheet is which monster, `archive/` is what a build is
called. **`port_map.toml` is in `names/`** -- a rename is an identification and
`port_coverage` raises without a section both repositories read; what it
identifies is one of our own classes rather than something in the game, so the
folder's line reads "this thing is identified as X" and not "this thing the game
ships".

**A file is addressed by its stem and never by its path.** One declared map in
`repos/overrides.py` says where each lives; a stem nobody declared is refused
rather than searched for in five places, because a file that could be in any of
them is a file nobody has decided about.

**`save_indexes` is 22 files and `section_indexes` is 28**, one per container or
section. They read back as one list. What the split buys is proved: a
regeneration touching `HolesInfo` rewrites `HolesInfo.toml` and leaves the other
27 files untouched, twice over, with a hand-worked entry surviving both.

**`unreachable` and machine-`proposed` rows are derived every run and never
written down.** The hand store holds what a person wrote and nothing else, so
**21 of the 22 save-index files are written by no code path at all** -- a
stronger guarantee than a careful merge. Writing 2,079 unreachable rows into
files a person is invited to edit would have put a machine's output where a
person's belongs.

**The folder counts the brief carried are TOML key lines, not entries.** The 30
files hold **1,339 entries** -- names 480, tables 624, sprites 138, layout 44,
archive 53 -- against the brief's 5,946, which is what you get counting
`name = "..."` lines.

**`overrides/archive/` is a name to reconsider**, and the cleanup task has it:
`archive/` at the repository root is 2.9 GB and the one directory with no second
copy, so `overrides/archive/` reads as part of it and is not. `builds/` or
`idleon_builds/` were the suggestions; the maintainer's call is that the rename
belongs with the other one, not here.

### What a header must say, and the one that lied

**Every override file's header states whether code writes it and what a
regeneration does to a hand edit.** `versions.toml` claimed to be the only
written file under `overrides/`; **there are three** -- itself,
`names/section_indexes/`, and `sprites/sprite_grids.toml` -- and a worker who
believed it would have regenerated the second wholesale, which is the incident
that already happened.

Three smaller things found while looking:

- **`section_indexes.toml`'s header carried a dead command path** since decision
  102's move, and a regeneration silently corrected it. Nothing tests a
  document, and nobody had regenerated it.
- **`reason` against `note` in `port_map.toml`: `reason` stays.** A drop's
  justification names the decision that drops it and is not a note about a name;
  the field is doing different work from the 201 uses of `note` elsewhere, and
  unifying them on sight would lose that.
- **Ten files hold under twenty entries. Considered, and left.** Decision 73: a
  thing filed by convenience is a thing nobody finds.

### The rule browser's dropdown

**The unit is the logic function, not the rule.** 57 against 1,069, median 11
rules apiece, `Holes` at 102, 11 functions with exactly one. A flat dropdown of
1,069 rules would be the search box with extra steps.

**It composes with the search rather than replacing it**, because the two answer
different questions -- "I know where I am going" and "I do not". Verified:
`Holes` gives 102 of 1,069, then `well` inside it gives 2, first
`Holes.CanWeAfford_Well`. `residue only` narrows either: `Holes` and residue
gives 12, all functions and residue gives 168, which is the count
`logic --markdown` prints.

**"All functions" is today's behaviour and stays reachable**: searching the
whole corpus is how a reader finds a rule when they do not know which function
holds it.

### Found while measuring, and not fixed here

- **`idleonwikibot/core/harness/runner.js` was never committed.** A blanket
  `*.js` written for the game bundles swallowed the harness's own source, so
  `test_harness.py` failed in every fresh checkout with `MODULE_NOT_FOUND`. The
  ignore now carries an exception by exact path and the file is in git. Fixed,
  because a red suite cannot verify anything else.
- **`reports/logic-inputs.md` and `reports/still-to-port.md` are measured
  against 1.20a and 1.19**, not 1.20c. Regenerating either moves counters that
  belong to another subject's round, so both were left and are recorded here
  instead.
- **36 of the 227 transcribed save slots name a slot neither a read nor a write
  in the bundle reaches.** Our own analysis has never seen them, so they carry a
  verdict from one route and can never gain a second.

---

## Every proposal is written down (Task A55)

**224. A proposal that carries a name is written into the file that can print it; one that carries no name is not.**
- The complaint was that `--with-proposals` had almost nothing to show. Measured
  on 1.20d: `naming` reports **1,191 save-slot proposals and 191 of them carry a
  name — and every one of those 191 is already in a file.** The 1,000-strong
  remainder is `name = None` at confidence 0.2: a weak route naming the *system*
  a slot belongs to, which `verdicts` already describes as "somewhere to start".
  So the brief's 963-proposal gap is not names going unrecorded. It is a queue.
- The cause is structural and is why nothing was missing. **The only save-slot
  route that may name on its own is the transcription, and the transcription is
  read out of the files** — `write` carries `names_alone = False`, `function`
  carries no name at all. A named save-slot proposal outside a file could not
  exist.
- The gap is real in the two subjects nobody had looked at: **106 rule inputs and
  4 asset families carry a name and had nowhere to live.** Those are written, and
  `logic --with-proposals` now prints them.
- Writing 1,000 nameless entries would have made "every proposal is recorded"
  literally true of the TOML and buried the 227 entries that say something in a
  file a person is invited to edit by hand. `collect`'s own reasoning about the
  2,079 `unreachable` rows applies unchanged: deriving a queue is a stronger
  guarantee than merging around a machine's output.

**225. `naming --write-proposals` appends and never edits, and never decides.**
- Every entry is written `verdict = "proposed"`. **An entry already in the file is
  left exactly as it is** — name, verdict and evidence — so what a person typed
  beats what a route worked out, and the evidence line, which is the part that
  cannot be recomputed, is never overwritten.
- Measured: writing the 110 entries left every subject's verdict split **byte for
  byte identical**, which is the invariant. Recording what a route concluded must
  not change what the routes conclude.
- **Decision 22 is untouched.** This is supply, not binding: `proposed` binds
  nothing, `logic` prints it only behind `--with-proposals` and only marked `?`,
  and no flag here promotes anything. The tempting wrong answer is now in reach
  for the first time — every high-confidence name is in one list and an "accept
  above 0.8" is one line — and it is refused for the reason `store` already gives.
- Off by default, and a second run writes nothing.

**226. A written proposal keeps the score the route derived, so writing it down cannot demote it.**
- `SaveIndex`, `LogicInput` and `FamilyBinding` gained `confidence`. Without it an
  asset-family proposal came back at 0.0 the moment it was recorded, and the
  review queue orders by `(impact + 1) x (1 - confidence)` — so writing a
  proposal down would have sent it to the bottom of the queue for being written
  down.
- `source` already **is** the route, and is documented as such. A separate
  `route` field would have been a second name for one thing, and two fields that
  must agree eventually disagree.
- A field is written only where that entry's loader reads it back. An asset
  family has no `source`, so it is not given one: a line nothing will ever read
  again looks recorded and is decoration.

**Three headers said nothing in this project wrote these files. That is now false and they say so.**
- All 23 `save_indexes/*.toml`, `logic_inputs.toml`, `asset_families.toml` and the
  `save_indexes/README.md`. This is the third time a header in `overrides/` has
  outlived its claim, and the correction says what a person needs before typing:
  code appends, code never edits, what you wrote stands.

## Every way the game reaches a slot (Task A55)

**227. A slot number a loop fixes is arithmetic, and it is followed; anything else is declined with its reason and its count.**
- Measured on 1.20d: **38,961 of 49,536 subscripts on a save container are a
  literal (78.7%)**, which was the whole of what `extract.writes` reached.
  Following loops and locals takes it to **40,100 -- 81.0%**.
- The rule: an enclosing `for` whose start and bound are both literals, an index
  every bracket of which folds to a whole number for every value the loop takes,
  and `evaluate` returning `None` the moment it meets anything else. **Refusing
  is the common case** -- 4,934 computed subscripts sit inside a loop and 584
  resolve -- and the refusals are counted by reason, because a slot number a
  pass guessed is indistinguishable in the atlas from one it worked out.
- The declines, with numbers: 8,998 not inside a loop that fixes anything, 1,943
  where the index names nothing the loop fixes, 1,090 grid walks, 828 where the
  index reads something no loop fixes.
- **Haxe's `| 0` comes off first.** The compiler writes `9 + t | 0` almost
  everywhere; left on, every one of these loops is declined for arithmetic it
  does not do.

**228. Two brackets moving at once is a grid, and a grid has no slots.**
- `save.Research[i][j]` inside nested loops resolves to **880 cells**, and no
  cell of a grid is a subject: what has a meaning is the row or the column, and
  the pass cannot tell which. Recording all 880 would bury the 227 slots the
  atlas can name. One bracket moving over a literal row -- `Holes[11][36 + s]` --
  is a slot and is kept.

**229. A run of slots a loop walks is a span, and the universe of *slots* does not grow.**
- The universe is the slots a reader **meets**. A reader meets `save.TowerInfo[9
  + t]` under a header saying it walks `[9..17]`; the rendered rule never says
  `save.TowerInfo[13]`. So loop resolution adds **204 runs to the `slot span`
  subject (7 before)** and not one row to the save-slot subject, where it would
  have added 1,683.
- This closes the blind spot `subjects/spans` names in its own docstring: every
  other route keys on a slot being read individually, and a span is by definition
  read only in bulk. The bundle's loops are the one place a range is stated
  without a person stating it.
- A derived run carries **no name**. It says which slots move together and not
  what they are, which is the write inference's shape exactly.
- Independent corroboration, and it was not looked for: the loops partition
  `save.TowerInfo` into **[0..26], [27..53], [54..61], [62..65], [66..92]**, and
  `CustomLists.TowerInfo` ships **27** rows. Three blocks of 27 in a container
  the real saves hold 93 slots of.

**230. "Read and never written" was three answers under one number, and only one of them was a ceiling.**
- 849 on 1.20d. **119 are written after all** -- inside a loop or through a local
  -- **539 are in a container the game writes at some other index**, and **191
  are in a container the bundle never writes at any index at all.**
- Only the 191 are what four real saves exist for. The docstrings in
  `core/save/`, which called all 848 "the ceiling no code moves", now say so.

**231. `engine.gameAttributes.h.X` reaches no slot, and that is a measurement rather than an omission.**
- **All 14,206 sites on 1.20d assign the whole container** -- it is
  `setGameAttribute` with the call inlined -- and not one is subscripted. The
  brief expected 240 containers of slot accesses down this path; there are none.
  Recorded because it is the path the next reader will think of.
- The aliased path is real and small: **9,268 bindings, 196 subscripted uses that
  resolve.** The size of the binding count says nothing about the size of the
  prize, and the two were being read as one number.

**232. A local is followed to its nearest preceding binding, and never across a rebinding.**
- The minifier reuses one temporary for several containers inside one function --
  **622 of 2,555 (scope, name) pairs on 1.20d**. Taking any binding of the name
  would put a write on whichever container was bound first, which is a wrong
  container on a real slot number. A use *before* every binding is attributed to
  nothing.

## The paired index (Task A55)

**233. A save slot the game reads beside a shipped row, at the same index in one expression, is indexed by that table's rows.** *New evidence class.*
- **What it claims:** the container is indexed by that table's rows -- not that
  the slot holds anything in particular. The *name* is a second step: where the
  table's first column identifies its rows, slot n takes the name of row n.
- **What it rests on:** `save.TowerInfo[9 + t]` read beside
  `CustomLists.TowerInfo[9 + t][2]` **90 times on 1.20d**, and 28 alignments over
  390 sites in all. The maintainer found it; the tooling had never looked.
- **What would refute one:** a real save shorter than the table (which refutes
  the tail, and does: Territory holds 26 against 29 rows); or one container
  aligned to two tables whose rows disagree. Both are reported, never resolved.
- It owes Idleon Efficiency nothing. The rule that a `*Repo.ts` is never evidence
  is untouched and unrelated: this is the bundle reading itself.

**234. The pairing needs a non-literal index and one shared expression, and those two tests are the whole of what keeps decision 76 out.**
- Loosened to "nearby, any index" the route reaches **51 pairings**, and among
  them `save.Research[1]` against `Research[1]` -- 76's own failure, arriving by
  a route that does not look like guessing. Also `Breeding` against
  `PetStats[1]` and `GemItemsPurchased` against `NinjaInfo[10]`.
- Tightened: **28 alignments, 390 sites, and every false positive a reader can
  name is gone.** Two arrays read at `[0]` near each other are near each other,
  which is the size coincidence in another costume.
- **The container must be one the serialiser saves.** Without that the route
  pairs engine scratch with whatever is drawn beside it: `Number2Letter` is a
  lookup from 0 to "a" and comes out aligned to four unrelated tables at once.

**235. Decision 76 is narrowed by being restated, not overruled.**
- 76 refuses a name **taken because the names match**. It still does, and nothing
  in this route reads a name to find a pairing: `save.AnvilPA` lines up with
  `AnvilProductionInfo` and `save.MapBon` with `MapAFKtarget`, sharing no word.
  Where the two names do agree -- `save.TowerInfo` with `TowerInfo` -- that is a
  coincidence of the developer's naming and no part of the evidence.
- A pairing found by name alone, with no shared index expression, is not found by
  this route at all.

**236. A shipped table names its rows only where the column is a column of names.**
- **The rows must be lists.** `MapAFKtarget` is 327 single strings; the value is
  the row's contents, not its name, and naming `save.MapBon[n]` from it would
  have called slot after slot "Nothing".
- **Column 0, where it does not repeat.** `MapDispName` repeats 161 of 327, so a
  name from it would be right about which map half the time. This is decided per
  slot: `PrayerInfo` names 20 of its 25 rows and refuses the five that share a
  word.
- Result: **653 slots named across 14 containers**, from 28 alignments.

**237. `paired index` corroborates with a real save's length, and with nothing else.**
- Declared independent of `saves` and **deliberately not** of `write`. Both read
  the same bundle, and the claims are different: a write reaching a slot says
  something goes in it and nothing about which table indexes the container.
  Pairing them would lift most aligned slots to 0.9 on evidence that does not
  bear on the question. A save was written by the server, and its length either
  fits the table or refutes it.
- Measured over the 28: **26 consistent, 13 of them exact** -- AchieveReg 420 of
  420, MapBon 327 of 327, StatueLevels 32 of 32 -- 3 refuted at the tail, 2 in a
  container no save reaches. The exact matches are the strongest corroboration
  this atlas has ever had, from a source the bundle did not produce.
- Scores: **630 slots at 0.9, 23 at 0.7.** `NOT_INDEPENDENT` is written down
  beside `INDEPENDENT_PAIRS`, so the next reader does not have to work out
  whether the omission was an oversight.

**`save.TowerInfo[9..17]` is named and has left the developer question list.**
- Pulse Mage, Fireball Lobber, Boulder Roller, Frozone Malone, Stormcaller, Party
  Starter, Kraken Cosplayer, Poisonic Elder, Voidinator -- all `proposed`, all
  0.9, all sourced from the bundle. Question 6 went from 3 runs to 2 and nothing
  else in that report moved.
- **Question 1 still lists `TowerInfo` slots 2, 6 and 62**, and should: a
  proposal is not an answer, and the question list is where what cannot be
  settled is asked. Decision 22 is why that is right rather than an oversight.

## What a run of slots is for (Task A56)

**238. A save slot the game measures against a block it named, at the same index in one expression, is measured against that quantity.** *New evidence class.*
- **What it claims:** the slot at `offset + i` is on the same scale as
  `F(key, i)` -- `save.TowerInfo[66 + i]` against
  `_customBlock_WorkbenchStuff("TowerBuildReq", i, 0)`. It claims nothing about
  what the slot *is*: progress towards a requirement and the requirement itself
  are both measured against `TowerBuildReq`. `names_alone = False`, the write
  inference's shape exactly.
- **What it rests on:** **117 comparisons over 739 sites across 35 containers**
  on 1.20d. `save.FarmPlot` against `FarmingStuffs("GrowthReq")` 101 times,
  `save.Ninja` against `Ninja("KOtime")` 19, `save.Boats` against
  `Sailing("BoatSpeed")` 8.
- **What would refute one:** the index and the call's argument turning out to be
  indexed by different things. That is exactly the route's own test, so a
  refuted one never arrives -- see 239 for what it costs to leave the test out.
- Declared **not** independent of `paired index`, `walked` or `block`. A run is
  walked by the loop whose body holds the comparison, and the shipped table a
  container is aligned to is usually the one the block indexes; three routes
  agreeing there is one fact counted three times.

**239. The index has to be the call's own argument plus or minus a whole number, and that test is measured rather than asserted.**
- Loose and tight, on 1.20d. Every site where a save read and a call share a
  sub-expression within 300 bytes: **35,843 sites, 2,667 route pairs, 148
  containers.** The ladder down: a container the serialiser saves
  (17,413 / 1,689), a shared side that is not a literal (11,309 / 596), both
  reads in one expression (9,918 / 535), a call the game's author named
  (866 / 139), the index being the argument plus or minus a whole number
  (751 / 120).
- **The last rung is the false-positive test and it is worth 13.0%.** 869 sites
  reach it; it keeps 739 over 114 route pairs, sets 17 aside as strides, and
  rejects **113 sites across 20 route pairs, 19 of which it rejects everywhere**.
  A form of the route without it would report 133 pairs of which 19 are wrong --
  14.3% of the pairs, 13.0% of the sites -- and all nineteen were read: every one
  is indexed by something else. `save.StampLevel[e / 1000]` beside
  `StampDetails(e)`; `save.PetsStored[GenINFO[22][s]]` beside
  `PetStuff("TotalDMG", s)`; `save.OptionsListAccount[388 + ArcaneUpg[row][3]]`
  beside `ArcaneType("ArcaneUpgCost", row)`. In each the call is indexed by the
  shared name and the slot is indexed by what was done to it afterwards.
- The rate is **counted on every run** rather than recorded here and trusted:
  `Comparisons.false_positive_rate`, printed in `reports/save-spans.md`. A reach
  printed without its refusals is a number nobody can weigh.
- **`Math.round` comes off both sides**, for the reason decision 227 gives about
  `| 0`. Left on, 146 of the 163 index expressions that look unrelated to the
  call beside them stay unrelated, and all 146 are pairings worth keeping.
- **A stride is a different claim and is counted apart.**
  `save.ForgeItemOrder[3 * t]` against `ForgeInterval(t)` is true and describes
  every third slot rather than a block: 6 route pairs over 17 sites, all of them
  the forge, reported and never folded in.

**240. A block is a stretch of slots the same runs walk, and a gap is a result with a reason beside it.**
- The boundaries are the run edges. A container whose runs are disjoint has its
  runs as its blocks -- `TowerInfo`'s five -- and one whose runs nest has as many
  blocks as there are distinct ends: `MonsterAlive` is walked from slot 1 to each
  of 31 stopping points, which is one region read to varying depths and not 31
  features.
- Measured on 1.20d over the **53** containers with runs: **38 tile** from slot 0
  with no hole, and **14 of those end exactly where the newest real save's list
  ends** -- AchieveReg 420, PrayersUnlocked 25, TowerInfo 93, ForgeItemOrder and
  ForgeItemQuantity 48, Lv0 25, Ribbon 102, ItemQuantity and InventoryOrder 112.
  That is corroboration from outside the bundle and the only kind here that is.
  Of the other 24 that tile, 9 have a save longer than the runs reach, 1 shorter,
  and 14 are containers no save reaches at all.
- **A gap carries how many of its slots the bundle names at a literal index.**
  The 15 containers with a gap have 28 holes between them and they are two
  different things: `Divinity[0..11]` has all twelve spelled elsewhere, so
  nothing is missing and the loops simply do not walk it, and
  `OptionsListAccount`'s opening hole has 132 of 140; `CogOrder[109..227]`,
  `Printer[0..4]`, `MonsterAlive[0]` and `Number2Letter[25]` are reached by
  nothing at all. The gap carries the count rather than a judgement.
- **The gap is counted from slot 0, never from the first run.** `FarmUpg` walks
  20..79 of a hundred, and calling that "no gap" because the runs are contiguous
  among themselves reports a container as tiled when four fifths of it is walked.

**241. The stripe is real and it is a population of one, and that is the finding.**
- A block **exactly as wide as a table the container is read beside, where at
  least one other block of the container is too**, is that table's rows held a
  second time: slot `start + i` belongs to row `i`. One block of the table's
  width is a size coincidence -- 127 asset families matched a row count exactly
  and nearly all of it meant nothing -- and two is the container holding those
  rows twice.
- **Measured on 1.20d it fires for `TowerInfo` and nothing else.** Of the 25
  aligned containers only 7 have runs at all, and of those `AchieveReg` (420 of
  420) and `PrayersUnlocked` (25 of 25) are 1:1 rather than striped. The test is
  written to generalise; the measurement is that it does not, and the brief's
  "prove the block partition generalises past `TowerInfo`" is answered **no**.
- `save.TowerInfo`'s five blocks: `[0..26] [27..53] [54..61] [62..65] [66..92]`,
  three of them 27 wide against a 27-row table, 93 in total against a save
  holding 93.

**242. A striped block does not give its members the row's name, and the block's own role goes to the developer.**
- `save.TowerInfo[27]` is not "3D Printer". It is something *about* the 3D
  Printer, and which thing is the unknown. Naming it after the row is decision
  22's failure by the wrong-depth route, which this project has already made once
  with `Holes[11]`.
- So the block is asked about instead: **question 7 of the developer list** --
  "what does each of these stretches hold, one per row?" -- carrying the
  attribute, the slots, the table and its row count. Three entries on 1.20d, all
  `TowerInfo`. `[27..53]` is measured against `WorkbenchStuff("ExtraMaxLvAtom")`
  **once**, and one call is not enough to separate a remaining cost from a stage
  counter, so it is a question rather than a name.

**243. Nothing this task adds can name a run, and the ceiling is stated as two numbers rather than one.**
- All three routes that reach a run -- `walked`, `compared`, `block` -- carry
  `names_alone = False` and no name. A run reached by all three and written down
  by nobody is still `unreachable`, with three routes' evidence on the row. That
  is decision 22 holding rather than a shortfall.
- **Of the 204 runs on 1.20d: 3 carry a name and a person typed every one, 124
  have evidence and nothing to call it, and 77 have no evidence of any kind.**
  The comparison route moved the last number by one, from 78. Splitting the
  ceiling in two is decision 230's own move applied to spans: "nothing reaches
  this" and "three routes reach this and none can name it" were one number and
  are not one answer.
- **The save-slot ceiling did not move at all: 910 of 2,862 rows before and 910
  after.** The comparison route reaches no individually spelled slot by
  construction -- where the index is a literal the shared side is a literal too,
  and a literal shared side is refused. What it reaches is runs.

**244. A slot span is storable and no code writes one.**
- `naming --write-proposals` appends only proposals that carry a name, and no
  span proposal does. Adding `slot span` to `STORABLE` gives a person the accept
  button in the review view and the key `span = [66, 92]` to write it under; it
  adds no route and writes nothing. Opening a channel and driving nothing down it
  is the shape decision 22 asks for here.

---

## What the `.mbs` files hold (Task A60)

**These six are unnumbered on purpose.** Task A57 was running alongside and both
branches append here; the numbers are the architect's to assign at merge.

**The format describes itself, and the description is read rather than written down.**
- Stencyl's `.mbs` container is not a private format. The engine that reads it is
  compiled into the bundle beside the files and declares every type it can read,
  field by field, in one `initializeType` function per type. A field's address is
  the running total of the sizes before it and an inheriting type starts at its
  parent's size, which is the whole layout rule.
- So `extract/mbs_types.py` reads the declarations with tree-sitter and computes
  the addresses the way the engine computes them. **Nothing in the reader is an
  offset anybody measured.** A hand-copied table would be right until the game
  adds a field, and then wrong in the quietest way there is: every field after
  the new one reads its neighbour's bytes and a scene still decodes into
  plausible numbers.
- **Two hand-found constants are now derived, and both agree.** The declared
  `MbsActorInstance` is 49 bytes -- the stride the scoping pass found by scanning
  for `0x3F800000` -- and `MbsActorType.sprite` is declared at address 61, which
  is `resources.py`'s `SPRITE_ID_AT`, found by hand and checked against every
  actor. The unaccounted byte of the 49 is `customized`, a one-byte boolean.
- The `0xAF9290C0` that `scenes.py` calls a magic number is the hash of the type
  set, and the bundle states it: `Typedefs.getHash` returns `-1349349184`. A file
  whose header disagrees is refused rather than read at this build's addresses.
- **165 of 165 packed `.mbs` files decode** on 1.20d, across five kinds --
  `resources`, `scenes`, `game`, `behaviors` and 161 `scene-<id>`.

**A map states where an actor stands and never which picture it shows.**
- An actor instance carries a position, a scale, an angle, a layer and an order
  within it. It carries no animation, and **688 of 688 instances across all 161
  maps carry no per-instance settings and none is marked customised**, so there
  is nothing else in the file to look in. The actor type names one sprite; the
  sprite names up to 121 animations; the choice between them is made by code at
  run time.
- What would refute it: an actor instance whose `snippets` list is not empty, or
  a scene behaviour whose values differ per map. Neither exists on 1.20d -- the
  only behaviour any map attaches is `EveryScene`, and every value on it is the
  default.
- **So a rendered map is a layout, not a picture of the map.** `reports/maps.md`
  draws each actor as its sprite's declared default animation, labels every one
  with its own name, and carries a line of text burned into the image saying so.
  Seven `NPCs` on `GrasslandaTown` are seven copies of `TP_Pete`, and the page
  prints that count rather than letting the picture imply otherwise.

**The number in a sheet's filename is the animation's id, not its position.**
- `sprite-84-37.png` is animation 37. On 1.20d the declared animation ids are
  **exactly the shipped file numbers for 61 of 63 sprites**; the two that differ
  ship *more* files than they have animations -- sprite 2 has 238 files to 233
  animations, sprite 673 has 57 to 56 -- which is spare art, not a mismatch.
- The NPC sheet makes the difference visible: **seven ids are absent (14, 24, 31,
  37, 38, 72, 125) and the shipped files skip exactly the same seven**, because
  an animation deleted in the editor leaves its id out of use while the files
  keep theirs. Numbering by position puts every NPC after the first gap on the
  picture of the one before it.
- `AssetRepo._sheet_animations` numbers by ordinal position among the files that
  exist, and stops where the older parse loses count. That is a workaround for a
  reader that cannot see the ids, and it agrees with the id everywhere the two
  can both be computed. **Not changed here** -- see the reader decision below.

**The NPC claim is the resource table's own word, and the count is not part of it.**
- The table calls actor type 83 `NPCs`, that type's sprite `NPCs`, and each of
  that sprite's animations by the NPC it draws. **120 of the 121 names are
  exactly an `NpcRepo` internal name**; the one that is not, `questDisp`, is not
  an NPC, and the two rows with no picture, `Fillerz` and `Game_Message`, are not
  either.
- 121 pictures against 122 rows is corroboration and is deliberately not the
  claim. Decision 24 refuses a size match, and this needs nothing from it: the
  export looks the actor type up **by name**, so a build that renames it stops
  rather than exporting whatever sprite 84 has become.

**A behaviour's setting name is not a name for a save slot.**
- `behaviors.mbs` is the behaviour catalogue: **248 scripts, 5,029 settings, 766
  distinct setting names, 2,740 events, 268 blocks**. Its attribute ids are per
  script and start again at 1 for the next one.
- **Of those 766 names, 20 are game attributes and 6 are containers the bundle
  indexes** -- `Divinity`, `DummyList`, `DummyList2`, `DummyList3`,
  `MonsterAlive`, `SkillLevelsMAX`. Each is a setting *inside* the script beside
  it. The file states which behaviour has a setting of that name and never which
  slot of the container anything is, so **nothing from it enters the naming
  pipeline**, not even as a proposal.
- The brief's "45 of the 250 save containers are also named in it" is not
  reproduced. That figure counts the word appearing in the file's strings, which
  is the thing the dispatch itself ruled out as evidence.
- What would refute it: an attribute definition carrying an index, or a scene's
  configured value that is a slot number against a container name. Neither shape
  exists in the file.
- What it *is* good for: a map lists the values its behaviours' settings were
  given, keyed by those per-script ids, so the catalogue is the only thing that
  can name them. `reports/behaviours.md` writes the whole of this up.

**`game.mbs` corroborates the container universe and its lengths are starting values.**
- The game's own attribute list declares 254 attributes, and **all 122 of the 122
  containers the bundle indexes are among them**. That is the universe confirmed
  from outside the JavaScript, independent of every route Tasks A50, A55 and A56
  built -- and it names nothing inside any container.
- **A declared length is not an extent.** `MonsterRespawnTime` is declared 12 long
  and the bundle indexes slot 468 of it; `NodeLength` is declared 31 and reaches
  113. Only 18 of the 192 declared lists have any contents at all. Anything
  reading one as a container's size would cut 456 slots off `MonsterRespawnTime`,
  which is why this is written down rather than left to be rediscovered.

**Which picture a thing on a map shows is in the game's code, not in the map file.**
- The two halves of this were reported apart and the second was nearly missed.
  A map file states no picture per instance -- 688 of 688 carry no per-instance
  setting -- and **the map's own compiled behaviour states it by instance**:
  ``c.getActor(7).setAnimation("Furnace")``. ``getActor(7)`` is the ``aid`` the
  map file gives that instance and the number in its name, so the two join on a
  number both sides state and nothing is inferred from order or position.
- **This is a second source and is kept visibly apart from the first.** It
  arrives on ``_maps.json`` under ``animationFromCode``, named for where it came
  from, because every other field on that row is what the map file states and a
  key called ``animation`` would read as the file having said so.
- **330 of 688 instances are named**, 15 of them twice because the call is
  conditional and both candidates are kept -- choosing one would be making a
  choice the game makes while it runs. A further **310 are ``StaticBG`` and
  ``Backgrounds``, whose sprites have one animation each**, so there is nothing
  to choose. That leaves **48 ``Scenery`` instances with nothing**.
- **Attribution is by containment, not by proximity.** A call belongs to the
  scene whose ``prototype`` assignment it sits inside. ``scripts.ActorEvents_*``
  calls ``getActor`` too and its call is about whichever map is loaded, so
  attributing to the nearest scene -- which is how this was first measured --
  puts one map's furniture on another's.
- **Seven of the 337 names do not fit the actor they arrive on**, and both
  shapes are understood: a scene can call ``getActor(n)`` on an actor it makes
  while it runs rather than one the file placed (five ``Backgrounds 1`` named
  ``"7"``, which is an animation of ``Bullet`` and ``Player``), and one call
  names ``DesFurn``, which no sprite in the game has. None is drawn. The test
  pins the *size* of that rather than demanding zero, because a join that drifts
  puts a real name on the wrong picture and the size is what shows it.
- What would refute the route: an instance whose ``snippets`` list is not empty,
  or a map whose behaviour values differ from another's. Neither exists on 1.20d.

**A map can be drawn, and what is not drawn is counted.**
- ``reports/maps.md`` renders the seven towns, one per world. Positions, scales,
  angles, layers and regions are the map file's; the picture is the code's. Each
  section counts the three ways a picture is decided -- named outright, named
  twice, or nothing names one and the sprite's default is drawn instead -- and
  every actor is labelled with its own name.
- **The picture carries its own caption, burned in.** An image gets separated
  from the page beside it, and this one reads as a screenshot of the game if
  nothing on it says otherwise.
- **An actor's stated position is its origin, not its corner.** Each animation
  declares an ``originX``/``originY`` -- half the width and the full height for
  most things that stand on the ground, the centre for most things that do not --
  and the engine sets the actor's physics body origin to the negative of it, so
  the graphic's corner is at ``position - origin``. Drawing the corner at the
  position instead puts every actor up and to the left of where it belongs **by a
  different amount per sprite**, so nothing looks uniformly wrong and the map
  reads as a rendering fault rather than a placement one. It was one, and it was
  ours.
**The ground is named by the same code, by number.**
- A map is one painted image -- the earth, the platforms, the trees -- and
  **nothing in the map file mentions it**. The scene states it as a number and
  the ``Backgrounds`` actor turns that into a filename::

      a.engine.getGameAttribute("Platforms")[1] = 13   ->   Plat13.png

  The game ships **217** of those pictures, and **156 of the 161 maps name
  exactly one**. The five that do not -- ``PlayerSwap``, ``TutorialD``,
  ``GemShop``, ``Dungeon2``, ``zFishingD`` -- are drawn without one rather than
  with a guessed one.
- **A scene that names two is treated as naming none.** The second write is a map
  that changes its own ground while it runs, and choosing either would be this
  deciding which.
- **Slot 1, not slot 0.** Every scene sets ``Platforms[0]`` beside it and that is
  not what names a picture; reading the wrong one gives a small number that is
  still a real filename. The comparison ``13 == Platforms[1]``, which is how the
  drawing code asks which map it is on, sits in the same statements and is not an
  assignment.
- **It is drawn where the ``Backgrounds`` actor stands, in that actor's place in
  the draw order**, which is what puts it in front of the parallax sky and behind
  everything else. Every map places one, and until this it was the one actor that
  came out blank.
- **A drawn map is the map as it loads, and not as a given player sees it.** The
  terrain art carries each exit's level requirement painted into it, and the
  maintainer reports that a player past that level does not see the sign.
  Whatever hides one is **not** in the behaviour that draws the terrain -- that
  chooses between the plain and the event picture and then only tints it -- and
  it has not been found. Recorded rather than guessed at: a render that quietly
  removed them would be showing one account's view of the map and calling it the
  map.

**What a map's ``init`` says that is neither a position nor a size.**
Re-measured on 1.21: **1,496 calls on a literal ``getActor(n)`` across 161 map
behaviours**, spread over **25 different calls** rather than the ten a scoping
pass reported. Twelve are read. The other thirteen say nothing a still picture
can show -- ``fadeTo`` and ``set_alpha`` are a change over time,
``makeAlwaysSimulate`` is about what the engine keeps running, and ``getZIndex``,
``getY`` and the rest ask rather than tell.
- **A tint is applied, not just recorded.** All 10 filters an ``init`` applies
  are ``setFilter([createHueFilter(<degrees>)])`` on one actor of their scene --
  200, 120, 30, 168, 300, 232, 340, 165, 230, 170 -- so it is a hue rotation and
  the arithmetic is exact. An actor a map recolours, drawn in its sprite's own
  colour, is wrong the same way one drawn at half size is. A filter of any other
  kind is refused rather than recorded as a rotation of nothing: the three
  ``createBrightnessFilter`` calls are all outside ``init``.
- **``setZIndex`` is a place in the order, never a number.** **All 13 calls take
  a computed value**, which is why a reader requiring a number found none of them
  and the field was set on nothing at all. Nine are
  ``<some actor>.getZIndex() + 1``. **Three name an actor of the same map by its
  own number** and are honoured as *draw me immediately in front of that one*;
  **five name ``OriginPixelActor[0]``, which is the player**, and a map picture
  has no player to measure from, so those are named on the page and not obeyed.
  An actor whose neighbour is on another layer is also left alone: a layer is
  drawn whole, so moving one actor between two would put it in front of or
  behind everything on both, which is a bigger claim than the call makes.
- **A hiding can be taken back, and one map takes one back.** ``init`` calls
  ``enableActorDrawing`` 4 times on an actor it also hides. Three are the two
  arms of one question -- ``0 == …`` hides and ``1 == …`` shows -- where the
  hiding was already kept as a candidate rather than applied, so there is
  nothing to take back. **One is unconditional both ways**, and until this was
  read that actor was missing from its map. The calls are applied in the order
  the handler makes them, so the later one wins exactly as it would when the
  handler runs. That moves the actors a map takes out from 55 to **54**, of
  which 51 are conditional and 3 outright.
- **`moveToLayer` is read by nothing and is one actor.** The only two calls are
  on one instance, and both hand it another actor's layer worked out as the game
  runs. That actor is also the one whose depth is measured from its neighbour, so
  honouring the ``setZIndex`` puts it where the ``moveToLayer`` was going to.

**Where an actor stands, held against seven towns.**
The rule is ``x + <centre of the sprite's default frame> - <the shown
animation's origin> - (grow - 1) * <the shown frame's size> / 2``, and this is
what re-measuring it against four towns it had never seen says.
- **The camera is measured from the painted ground and nothing else is fitted.**
  Two independent methods agree on all six cameras the first could find, and the
  second finds the seventh: a grid of 324 patches of the screenshot searched in
  the terrain picture, and the whole visible map area searched as one template.
  **The mask has to travel with the terrain rather than with the patch** -- the
  ground is transparent wherever the parallax sky shows through, and comparing
  against a flattened terrain makes every patch that catches sky disagree, which
  on `uAquaaTown`, whose ground is one strip across a tall map, is every patch
  there is.
- **31 of the 34 actors a template search found land within 2 pixels, 24 within
  1**, with no per-shot constant removed at all: mean 1.0 in x and 0.5 in y once
  the three below are set aside. Scored the way the earlier round scored -- one
  constant per shot removed -- the rule is at **2.4 px mean** against 7.3 for the
  next candidate, 11.9 for *origin, grown about the centre*, and 27.5 for the
  bare corner.
- **The three that miss are the two things a map picture must not follow.**
  `GrasslandaTown`'s `Scenery 3` is out by 12.5 in x, and its ``init`` names two
  animations for it -- ``AnvilG`` and ``Anvil`` -- so the screenshot shows the
  other one and the gap is the difference between their origins.
  `wLavaaTown`'s three `Scenery2` volcanoes are out by exactly 25 in y and match
  at a score of 0.0, which is pixel-identical: ``_customEvent_Volcanos`` stops
  each on a frame outside ``init``, and the plume in that frame is the same shape
  25 pixels higher. **A picture drawn from ``init`` shows the map and a
  screenshot shows a moment**; where those differ, the difference is the answer.
- **A template search always returns its best offset, however bad**, and a town
  repeats its scenery: ten copies of one tile on `xSpaceaaTown` all match the
  same copy when the whole shot is searched, and seven `Scenery2` on `wLavaaTown`
  match one at a score of 0.0. So each candidate rule is searched within a window
  of where *that* rule puts the actor, and a rule is scored on the matches it
  finds as well as on their spread.

**The sky is a parallax layer, it never repeats, and a still picture of a whole
map has to say which camera it is.**
`StaticBG`'s own handler, read from the bundle::

    970 < getSceneWidth()  && setX(round(screenX - screenX/(sceneWidth-960)*240))
    550 < getSceneHeight() && setY(round(screenY + _YinitialBG
                                         - screenY/(sceneHeight-540)*135))

- **Both constants are the picture's own slack.** Every sky the game ships is
  1200 by 675 against a 960 by 540 view, and 1200 - 960 is 240 while 675 - 540
  is 135. So the picture covers the view at **every** camera position and never
  repeats and never runs out. Repeating one to fill a wide map draws seams the
  game has not got: at map x 1200 on `uAquaaTown` a repeat puts the picture's
  first column where the game puts its **147th**.
- **Measured.** Searching each screenshot's top band inside its own `bg.png`,
  three towns whose search fits give the horizontal term to a tenth of a pixel
  -- `zDesertaTown` 45 against 44.6, `wLavaaTown` 111 against 111.1,
  `uAquaaTown` 104 against 103.9 -- and every one is stable across five band
  heights. The other four do not fit at all (41 to 89) and their answers move
  with the band, which is a search returning its best offset however bad rather
  than a measurement.
- **"What is behind each place" has no answer**, which is why the earlier
  reasoning for repeating cannot be repaired. A map column is in view from any
  camera in a 960-wide range, and the sky column behind it moves 842 pixels
  across that range on the widest map. So a still picture chooses a camera and
  says which: the middle one, the view a player standing in the middle has, and
  the rest of the width is the map's own backdrop colour rather than a repeat.
- **The vertical half is confirmed too, and the nine pixels were the window's
  title bar.** Re-measured on 2026-09-08 across all seven towns, with the
  camera taken from the drawn part of the map and the sky searched only where
  the map draws nothing: **four towns fit and all four are 0 pixels out** --
  `zDesertaTown` -240 against -240, `wLavaaTown` -114 against -114,
  `vSpiritaTown` -88 against -88, `uAquaaTown` -150 against -150. They span
  three `_YinitialBG` values and three cameras, so the term is pinned rather
  than fitted. `GrasslandaTown` and `ySnowaTown` cover their sky with an
  image-background layer and have none of it in view; `xSpaceaaTown`'s search
  does not settle: every one of the 60 `bg.png` files the game ships was tried
  against it, and the best any of them scores at the row the handler puts one is
  0.48 while several score around 0.5 at rows no camera could produce, which is
  a search returning its best offset however bad rather than a measurement.
- **The nine was in the check, not in the game.** Every screenshot carries a
  32-pixel title bar, so the scene row at image row 0 is 32 above the engine's
  `getScreenY()`. **That difference cancels everywhere except inside this
  handler**: an actor is drawn at `y - camera` and a camera measured off the
  same image carries the 32 in both terms, but here the camera is an argument
  to a formula, and `32 * 135 / (height - 540)` survives it -- **8.9 pixels on a
  map 1024 tall**, which is why it read as an additive constant at two cameras
  on two maps of the same height. The cameras this round measures are exactly
  the earlier ones plus 32 -- `wLavaaTown` 408 against 376, `uAquaaTown` 484
  against 452 -- and 484 is `1024 - 540`, the clamp the engine holds the camera
  to, which 452 is not. **Nothing was added to the arithmetic**; the handler's
  own formula was right as shipped.
- **Only `StaticBG` parallaxes.** Every one of the 530 layers across all 161
  maps carries ``scrollFactorX`` and ``scrollFactorY`` of 1.0 and
  ``customScroll`` false, so an image-background layer moves with the world and
  tiling it across a map it is smaller than is the only reading available.

**There is no per-layer offset, and the residual that suggested one was not
between layers.** The earlier round reported ``(19, -19)`` against
``(29.5, 29.5)`` between "the `Scenery` and `Scenery2` layers of one shot".
- **`Scenery`, `Scenery2` and `Scenery3` are actor types, not layers.** Across
  the seven towns, **122 of the 125 actors are on layer 4** and the other 3 are
  NPCs on layer 5; all three Scenery types share layer 4 everywhere. So that
  residual was between two types on one layer and could never have been a
  per-layer offset.
- **Nothing is left for one to explain.** Under the rule above the absolute
  residual is a pixel, before any constant is removed, so there is no room for a
  19-to-29 pixel per-layer term. The earlier number was the corner rule's error
  plus a terrain fit the same round called its least trustworthy.
- The measurement does **not** span layers -- every one of the 34 matched actors
  is on layer 4 -- so this says a per-layer offset of that size does not exist,
  not that layers have been compared. Written down rather than fudged.

**Every animation the game puts on an actor is named by a literal.**
- All **352** ``getActor(...).setAnimation`` calls in the bundle take a string
  literal; none is handed a variable. So the route reaches every call of that
  shape, and an instance it leaves with nothing has nothing to find rather than
  something this cannot read. That is what makes the 48 unreached ``Scenery``
  instances a question for the developer rather than a gap in the reader.

---

## An NPC knows where it stands

**The declared `location` is the wiki's word, not the game's, and nothing writes to it.**
- Both the brief and the dispatch called it the game's declaration. It is not.
  It lives on `NpcHead`, out of `overrides/tables/npc_heads.toml`, whose own
  header opens *"What the wiki knows about an NPC that the game does not say"*.
- That makes it *more* untouchable rather than less: it is the only surviving
  record of a scrape decision 3 dropped the repository for, and nothing in this
  project can regenerate it. **All 121 rows are byte-identical after the join.**
- 91 of the 121 carry one. The other 30 are not a gap to fill.

**The derived answer is a list, because the data is.**
- 8 NPCs stand in more than one map by the map files alone -- `Clown` in three --
  and `Obol Altar` is the declared field failing in the open: two locations
  comma-joined into one string because the shape cannot hold what is true.
- A field that silently picks one is worse than one that admits all three, and
  it fails invisibly.

**The field is `Npc.derived_maps`, not `NpcHead.derived_maps`.**
- Settled by measurement, not taste: **21 NPCs have no `head` at all**, and three
  of them -- `Bort`, `Coralcave Prince`, `Humble Hugh` -- are placed. Beside
  `location` those three placements would be dropped with nothing said.

**Two sources place an NPC, and they are unioned but never blended.**
- **The map files**: an NPC actor stands on a map, and the map's own compiled
  behaviour names which NPC it is. 95 NPCs, 102 actor instances, **no orphans in
  either direction** -- every name is an `NpcRepo` internal name and every placed
  NPC has a row.
- **`MapMainNPC`**: a shipped table naming each map's headline NPC, joined by
  position. **It is not a census of NPCs.** 270 rows carry a value; 159 of those
  are the game's own padding `Z` at a padded map slot, and of the 99 distinct
  values **20 are monster ids or `Nothing`**.
- The maintainer's call is one field carrying both. Decision 76c's rule then
  binds: provenance is per value and never blended, so **every placement records
  which source vouches for it** -- `actor`, `main`, or `both`. Presenting a
  decompiled `setAnimation` call and a positional table lookup under one word
  would make the weaker claim read as the stronger.
- Measured on 1.20d: **64 placements both, 40 an actor only, 19 the table only**.

**Folding the table in moves the unplaced count from 26 to 9, and the two contradictions are carried.**
- 17 NPCs the map files place nowhere are named as some map's main NPC -- every
  Soul, and the World 7 aQua NPCs.
- `Tiki Chief` and `Toadstall` are named by the table for a map they do not stand
  in. **Both maps are listed.** Nothing here knows which the game meant.
- The 9 left are **6 typed `Event`** -- seasonal, and all six declare
  `Blunder Hills` while appearing in no map -- and `Game Message`, `Luckulyte`,
  `Unmade Character`, which nothing anywhere describes. An empty list is the
  answer; a nearest guess is the failure.

**A map with no display name keeps its placement, and the name stays empty.**
- Four map files ship with no row in `MapNameRepo`: `GemShop`, `Junglej`,
  `PlayerSwap`, `xSpaceE1`. `Capital P` stands in `xSpaceE1`.
- So the entry carries **both** names. Display-only renders that placement as an
  empty string and loses it; internal-only makes every row a lookup. Filling the
  display name in from the internal one would publish `xSpaceE1` as a place.

**`NpcRepo` reads `_maps` itself rather than depending on `MapLayoutRepo`.**
- The loader builds dependencies eagerly, and `_maps` exists for **1 of the 51
  captures**. A dependency would make an NPC's dialogue stop arriving for the
  other 50 because a section a later patch added is missing.
- The guard is `AssetRepo`'s: `has_section` first, and the absence costs the
  actor half of the answer and reports nothing. `MapNameRepo` and `MapSceneRepo`
  *are* declared dependencies -- their sections are in all 51.

**The disagreements are recorded and never resolved.**
- 80 of the 85 placed-and-declaring NPCs agree with a map they stand in; **5 do
  not**, and all five are the developer's own inconsistency. `Trappers Folly`
  against `Trappers Folley` and `Where The Branches End` against
  `Where the Branches End` are spelling and case; `Secret` names a kind of place;
  `Tutorial` names a map the game has not given a display name either.
- `reports/npc-placement.md` prints both sides of every one. **A page that
  printed only the map's name would resolve the disagreement by omission**, which
  is the same wrong answer as correcting the field.

---

## What `RANDOlist` holds, and which store says so

Unnumbered deliberately: another worker's tree was present and un-swept when
these were written, so the numbers are the architect's to assign on merge.

**`RANDOlist` row identities live in `overrides/tables/randolist.toml`, and the
section-index files say only what reads a row.** *The rule for both stores.*
- The two answer different questions and both are worth having. `tables/` says
  what an entry **is**, keyed by index and carrying a `sample` of the contents
  the name was assigned to, verified on every load. `names/section_indexes/`
  says what **reads** it, and a reader's name is not a row's name.
- **Measured 2026-09-01 on 1.20d: `tables/randolist.toml` already names 91 of
  the 115 rows.** All 91 still verify -- 90 by sample overlap, 1 marked volatile,
  0 failing. The genuine gap is **24 rows**, every one of them at index 81 or
  later.
- Anything deciding whether a ragged entry is nameless must read **both**. A
  finder reading only the section-index files calls 31 already-answered
  `RANDOlist` entries nameless.

**A row that names itself still does not name its purpose, and the purpose is
the name.** *The trap this cost a naming pass to find.*
- Rows 68-72 are 15, 11, 13, 13 and 13 map ids, each 100% of one world and
  contradicted by nothing. "The World 1 map list" is the obvious reading and it
  is wrong: they are `killroy_rooms_w1..w5`, a **subset** -- 15 of Blunder Hills'
  23 maps, 11 of Yum-Yum Desert's 14. The world agreement is real and does not
  reach the purpose.
- The same trap on row 66: 12 class names, `FILLER`, then 18 skill names. The
  game ships **29** classes, so a name saying classes fails on the count; the
  hand-worked name is `class_not_out`, classes not yet released, which no amount
  of reading the contents produces.
- **Corroborating a name against another table checks the membership, not the
  claim.** Both wrong names above would have passed a world check and a count
  check.

**A name is not a licence to index by position.** *Still binds, now enforced.*
- The release banner sits at row 61 of 115 and moves whenever a row is added
  above it. `core/store/stated_version.py` and `repos/misc/rando_list_repo.py`
  are the two modules that hold the whole section and choose from it, and
  neither subscripts a row by a literal number. Pinned on the syntax tree, so a
  number cannot arrive unnoticed.
- A repository reading fixed **columns** of a row it was handed is a different
  thing and is not covered: `EquipmentSetRepo`'s `meta[0]` is a column.

**The developer is asked only about what no route could reach.**
- Three routes name a ragged entry: a rule, a function, and the contents. An
  entry nothing reads, nothing names, and that holds only numbers has none of
  them. **68 across 8 ragged sections on 1.20d**, of which `RANDOlist`
  contributes 6.
- The bound is what makes it askable. Unread and unnamed ragged entries number
  **1,482**; the ones that also cannot name themselves number 68. The difference
  is entries full of words -- **an unnamed self-describing entry is unfinished
  work here, not a question for the person who wrote the game.**
- These are the one question that prints its entries' values. Question 2 prints
  an address and a width on purpose, because the game reads those entries and
  the person being asked wrote the table. Nothing reads these, so the numbers
  are the whole question.

**The game ships two of these sections and both are named the same way.**
- `RANDOlist` (115 rows) and `RandoListo2` (15) are the same problem twice. One
  override file per section under `overrides/tables/`, one repository each --
  `RandoListo2Repo` is `RandoListRepo` with a different section and a different
  file -- so the sample verification that catches a moved row protects both.
- **One file per section, not one file for both.** Each indexes from 0 and
  neither index means anything to the other; a shared file would put
  `RANDOlist[1]`'s name, `monsters_in_desert`, on a list of garden imports.
- Only **one** `RandoListo2` entry is read by a named rule (row 8, by
  `BonusAmountcook`). The other fourteen have no reader, so their contents are
  the only evidence there is.

**A section's naming can be a front-to-back sweep that stopped, and the shape is
worth measuring before calling the remainder hard.**
- Measured on `RANDOlist`: rows 0-80 were named **81 of 81**; rows 81-114 were
  named **10 of 34**, and every one of those ten is read by name from a
  repository. Nothing else in the tail had been attempted.
- The tail is not new. All of its unnamed rows are **byte-identical between 1.19
  and 1.20d**, and only 2 rows of the 115 changed at all between those builds,
  so "the developer appended rows nobody revisited" is refuted rather than
  assumed.
- What this predicts, and it held: re-deriving names in the swept region
  reproduces what is already there (**26 of 28 attempts duplicated an existing
  name**) and finds nothing, while the unswept region yields.

**An item's display name is corroboration that a monster list cannot give.**
- `RANDOlist[81]` is five bosses and `[82..86]` are five item lists. The
  alignment is confirmed by the game's own display names at every position:
  Meteor to **Meteorhead** and **Meteorite Ring**, rocky to **Grumbie** the
  Hatchet Hammer, iceknight to **Ice Guard Helmet**, frogGR to the Grumpy Obol
  of the **Grandfrogger**.
- This is the evidence a membership check cannot supply. Five of five names
  match, and a wrong alignment would have to be wrong the same way five times.
- The same route refused rows 104 and 112: every value is a monster in a shipped
  table, but 104 is **78 of the death note's 99** and 112 **132 of the enemy
  table's 409**, so membership says only which universe they are drawn from.
  Both stay unnamed.

---

## Where an item comes from

**Unnumbered on purpose. Task A70 is in flight and may be taking numbers in this
directory; the architect assigns these on merge.** Nothing below depends on a
number, and each is written to stand where it is put.

**A reference to an item is not a source of it, and which is which is written
down rather than inferred.** *Binds.*
- Fifty repositories name an item id. Twenty-five are saying something else
  entirely: `AssetRepo`'s 2,415 have a picture, `SlabItemSortRepo`'s 1,927 have a
  slab position, `ItemSetRepo`'s 420 belong to a set, `CardDropChanceRepo`'s 228
  have a drop rate. **A sweep that counts those produces a table that looks
  comprehensive and says a card drops from its own artwork.**
- `overrides/names/item_routes.toml` carries a verdict, the field the id sits in,
  and one line of reason for each. `SourceRepo` may only take a route from a
  repository whose verdict sources; a test reads the routes out of the syntax
  tree and refuses one whose origin is a mention.
- A repository that names an item and has no verdict makes the report exit
  non-zero. **An absent verdict is not "not a source"** -- it is a repository
  nobody has looked at, and treating it as harmless is how a real route goes
  quiet.
- **Four of the mentions are one word colliding with an item id**:
  `GuildIconRepo.colour` = `Gold`, `MealRepo.bonusKey` = `Cash`,
  `DungeonPassiveRepo.levelUpText` = `EXP`, and `ObolRarityRepo`'s two keys
  `Gold` and `Void`. A larger family of the same thing is the resource nodes --
  `Copper`, `OakTree`, `Fish1` and `Bug1` are monster ids in `MonsterRepo` and
  `CardRepo` *and* item ids, and they are different things.
- **Every source names the repository it came out of.** A wrong source is then
  traced to its route rather than argued about, and a route that starts producing
  nonsense is found by the rows it wrote.

**A registration is not a grant.** *Binds.*
- `addNewItem` looks like the third giving call and is not. Its 36 calls sit in
  `scripts.ItemDefinitions.make` beside `addNewEquip` (1,190) and
  `addNewConsumable` (222) -- 1,448 registrations that declare which items exist.
- Reading it as a grant sources an item from its own definition, which is the
  artwork mistake wearing a call name. It would have added **11** invented
  sources.

**A computed argument names no item. A family with a literal head is the one
exception, and only where the item list makes the family whole.** *Binds.*
- 101 of 328 `DropSomething` and 24 of 195 `GiveItem` first arguments are
  computed. **No literal argument is a prefix**: all nine prefix families appear
  as concatenations (`"Bone" + <tier>`), so the prefix problem is a subset of the
  computed-argument problem and not a second one beside it.
- Where the expression states its own bounds, its word beats the item list's:
  `Math.min(4, ...)` after `"TalentPoint"` means four of the six that exist, and
  `"EquipmentNametag" + Math.round(22 + x)` starts at 22 rather than 1.
- **A family whose numbering has a hole is refused whole.** `EquipmentNametag`
  skips 6, 38, 39 and 40, and the sixth exists only as `EquipmentNametag6b`, so
  the numbered items are not the index the code is counting through.
- An expanded member carries `runtime`, because the route is certain and the
  member is not. **173 entries** are marked so.

**A search is reported by what it did not find as much as by what it did.**
*Binds.*
- The three calls a brief names are not the shape. Sweeping every call name in
  the bundle -- 3,592 distinct over 403,347 calls -- and shortlisting on giving,
  dropping, rewarding, granting or unlocking found `_customBlock_GiveItem`, which
  no brief had: **195 calls, 87 items, 45 of them new**, and it is where the
  purchasable bundles live.
- Ten calls were looked at and give nothing. They are kept in `grants.SEARCHED`
  with the reason, because a route that pays nothing is a route nobody need try
  again.

**`SourceRepo`'s `Drop` route was reading half the drops.** *Fixed.*
- It read a monster's own list and never the shared tables, which reached
  `DetDropsRepo` alone. **98 items the project already knew a monster drops
  carried no `Drop` source**, and that difference is the whole of the
  828-versus-732 gap between the two ways of counting an item as sourced.

**A dependency nothing reads is a route that has gone quiet.** *Binds.*
- `SourceRepo` declared `KeychainBonusRepo` and never read it, and `SourceKind`
  declared `Refinery`, `TaskUnlock` and `Keychain` and emitted none of the three.
  The first two now have routes; the third still has none, and
  `KeychainBonusRepo` is a mention -- it holds a keychain's bonuses and says
  nothing about where a keychain comes from.

**`UseKind` is not `SourceKind` read backwards.** *Binds.*
- `Recipe` as a source is what the anvil makes and as a use is what the anvil
  eats. One word for both would make those the same claim. Several members have
  no counterpart in either direction: nothing is sourced from a salt lick and
  nothing is spent on a drop.

**`RandoListRepo` contributes no sources, by the rule and not by assertion.**
*Binds until a build changes it.*
- The rule chosen was "only rows the code draws from". Applied to 1.20d,
  **exactly one** granting call in the bundle reads a rando list, and it picks its
  row at run time: `DropSomething(RANDOlist[Math.round(82 + <boss>)][l])`.
- 268 items are named across its rows and none is sourced from them. Recorded so
  the next reader does not re-run the search: the rule was applied and the answer
  was nothing.

---

## What improves a stat

**Unnumbered on purpose: another worktree was open while these were written, so
the architect assigns the numbers at merge.**

**A bonus is a player's grouping, and it is written by hand.** *Binds.*
- The game groups nothing. It writes `+{% Mob Fighting Damage` on a meal, keys
  that meal `PetDmg`, and writes `+30% Mob DMG` on a star sign; nothing in the
  data says those are one bonus. `overrides/names/bonus_topics.toml` is where
  somebody says so, with the keys and phrases that evidence it.
- Chosen over one bonus per `bonusKey`. 214 of the 260 keys are bubbles' and no
  other repository shares them, so a page per key is mostly a page with one row
  on it -- and it would still not answer *what improves pet damage*, because the
  star sign carries no key at all.

**Which field of a repository states an effect is read by a person and written
down, and an unclassified field is refused.** *Binds.*
- `overrides/names/bonus_fields.toml`, 155 (repository, field) pairs. A sweep
  that read every `description` in the export would publish "Do I smell
  gratitude?" as a damage upgrade and look thorough doing it; 52 repositories
  have a description and no bonus field beside it, and only reading them says
  which kind each is.
- **The unit is the pair, never the repository.** `SpecificItemRepo` writes
  `effect` at four paths and it means three different things across them.
- The guard paid for itself on its first run: **16 fields nobody had classified**,
  including `StarSignRepo.bonuses[]`, which is where the wiki's own *Pet Damage*
  star sign lives.

**A `Mixed` field is read and what it yields is weak.** *Binds.*
- A mixed field states an effect on some rows or in half of each string -- the
  lamp writes its wishes after a paragraph of the genie declining them. Refusing
  it outright loses real bonuses; reading it as certain claims the phrase was in
  the half that grants something. It is read, and the pairing scores `WEAK`.

**What binds is the confidence, not the route.** *Binds.*
- One rule about one number rather than two rules about two things. A word match
  and a phrase inside a mixed field are equally unevidenced, and both stay out of
  the export while being printed in `reports/bonuses.md`. Decision 22 unchanged:
  the export is a binding.

**`bonus key` and `topic phrase` are declared *not* independent.** *Binds.*
- The phrases were written by somebody reading the rows the keys already
  reached, so a row found by both is one fact counted twice. Recorded in
  `core/naming/verdicts.py`'s `NOT_INDEPENDENT` beside the other refusals, which
  means **nothing in this subject reaches the 0.9 band** -- and that is the
  honest answer rather than a missing route.

**The confidence bands are `core/naming/verdicts.py`'s and no second scorer was
written.** *Binds.*
- The subject is **not** wired into `core/naming/collect.py`, and that is
  deliberate. Every subject there is measured on the bundle and takes its bytes;
  this one is measured on the built repositories, and adding it would make
  `naming` build 177 repositories to print one more table. What is reused is the
  vocabulary that matters -- `Route`, `Strength`, `judge`, the bands -- rather
  than the command.

**A phrase is written narrowly, and `shiny` is the reason the rule exists.**
*Binds.*
- Trapping has **Shiny Critters** and Breeding has **Shiny Mobs**. The bare word
  puts twenty-odd Trapping rows on the Breeding page, and the page reads as more
  complete for it. The phrases are `shiny mob`, `shiny pet`, `shiny breed`, and
  Shiny Critter Chance is a bonus of its own directly beside it.

**The record keeps the game's wording; the topic is a layer over it.** *Binds.*
- Every grant carries the row's text verbatim, markers included. A reader
  checking `+{% Mob Fighting Damage` against `MealINFO` has to find the string
  the game holds, and a tidied one is not that string. **No marker is ever filled
  in**: the number depends on the row's columns and the player's level, and a
  substituted one would be a plausible value in place of a real one.
- The one place prose is preferred over the game's own words is which of a row's
  *own* statements to print: a vial found by `bonusKey = PetDmg` shows its
  description, because printing `PetDmg` at a reader tells them nothing.

**`BonusRepo` declares no dependencies and sweeps the loader.** *Binds, and it
is the only repository that does.*
- 103 repositories state an effect and an old capture has no section for half of
  them. A declared dependency is built unconditionally and would raise on the
  first archive capture; the sweep asks `sections_present` and skips, which is
  what every whole-export reader in this project already does.
- It is skipped by name in `core/bonuses/statements.py`'s `DERIVED`, because it
  is built out of the sweep: reaching it is a dependency cycle on one hand, and
  the index reporting itself as unclassified text on the other.

**Found while measuring, and not fixed here.**
- **`bonusKey` is on three repositories, not two.** `PostOfficeUpgradesRepo`
  carries 72 more, nested under `bonuses[]`, and **60 of them are slot ids**
  (`12a`, `13b`) rather than names of effects.
- **Two more key vocabularies exist under other names**:
  `StampBonusIndexRepo.bonus` (105) and `DungeonItemRepo.bonus` (45). Of 472
  distinct keys across all five fields, **11 appear in more than one**.
- **232 rows land on a bonus twice** because the export publishes them twice --
  `CardRepo` against `SpecificItemRepo.cardData` (122), `TalentRepo` against
  `TalentDetailRepo` (109), `FeatherRepo` against `PoppyUpgradeRepo` (1).
  Counted in the report; picking a winner is `repo_overlap`'s question.
- **The wiki lists a bonus the export does not have.** Its *Shiny Chance/Speed*
  tab has a Summoning row saying `x Shiny EXP`, and no exported repository holds
  those words in any field.
