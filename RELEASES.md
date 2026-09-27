# Releases

This project's own version history. **Not the game's** — game patches are in
`generated/exported/<version>/changelog.md`, one page per captured build, and the
two must not be confused. This file says what *we* changed; that directory says
what *the game's developer* changed.

## How a version is assigned

A worker never picks a number. It writes a fragment to `.claude/changes/`
declaring a
**level**, and the number is assigned when its branch merges into `main`.

That is collision-proof by construction rather than by locking: work happens in
parallel, but merging into `main` is a queue of one. Decision 95 has the
reasoning, and the incident behind it — two concurrent workers once both claimed
decision 46.

| | Meaning |
| --- | --- |
| **minor** — `4.N.0` | a new capability: a repository ported, a command added, a diff that did not exist |
| **patch** — `4.x.N` | a fix or a refactor; the exported output is byte-identical |

Major stays at **4**. It is the rewrite generation, not a semver slot.

**`format`** is a separate flag and a separate counter. Set it when the *shape*
of the exported data changes — a field added to a model, a repository's keys
altered. It is stamped into each capture's `index.json` entry, and two captures
with different format versions cannot be honestly compared until the older one is
re-derived. Decision 96.

Do not judge that flag; measure it. Export the same capture with the old code and
the new, and compare the keys.

## A note on the command name

Older entries say `python -m cli`. The whole codebase moved into one package
(decision 102) and the command became `python -m idleonwikibot`; nothing after it
changed. Those entries are left as they were written, because a release note
records what was true on the day rather than being a document kept current. The
release that made the move says so in its own entry.

---

## 4.70.0 — 2026-09-08

- A logic function that dispatches on no key is now one rule, named after
  itself: **1,578 rules across 87 functions becomes 1,678 across 187**, with
  every one of the 1,578 byte-identical. **49 of the 100 new rules are called by
  an already-rendered rule, from 908 call sites, and 356 of the 1,578 -- 23% of
  the corpus -- reach at least one**, so that many formulas stop leading to a
  name with no page behind it.
- The locator can see a function the bundle writes as an object property, which
  is how all **1,391 event definitions** are written and why none of them was
  visible to anything. They are walked for a chain like every other logic
  function.
- `CritChance`, `PlayerHPmax`, `PlayerMPmax`, `PlayerSpeed`, `Dungon` and eleven
  more take no arguments and were being skipped as data sections before anything
  looked at them. A function the game marks `_customBlock_` is a rule whether or
  not it takes any.
**49 of the 100, from 908 call sites, reaching 356 of the 1,578 rendered
rules.** Counted the way 112 counted its 60 -- distinct callees per rule -- and
that method reproduces 112's figure exactly (60 functions, 936 sites) when the
side-effect-only ones are put back in. Each entry is `sites/rules`:
**170 is not sensitive to how it is counted.** Own-level returns, returns at any
depth, and the word `return` appearing anywhere in the body all give 170 for
`_customBlock_`, so 148 is not any of the three.
**The 46 value-returning events are 0.** 55 event definitions have a
value-returning `return` somewhere in them and **every one of those is inside a
`c.runLater(..., function () { return ... })` callback** -- the callback's value,
not the handler's. That is 112's own warning about counting text, on a second
subject: a `return` in the body is not a value the function gives back.
**Zero of the 1,391 event definitions yields anything to the dispatch walk** --
0 branches taken, 0 refused. Their parameter is an event code compared
numerically, `5 == e` for a click, and never a string, so there is no chain in
one to find. Together with the 0 that return a value, **making the locator see
events adds no rules at all.**
**Only the handlers, of the 7,663 functions the bundle writes as properties.**
The rest are the engine's own and four of them really do dispatch on strings --
`handleTouch`, `addEventListener`, `assemble`, `__onKey`, on touch phases and
device events -- which would have arrived as four rules of the runtime's.
**And the two walks stay separate.** A data section is recognised by taking no
arguments; 334 of the event definitions take none, so one combined inventory
would hand section extraction thousands of candidates that hold no data.
**`renderer: true`.** The same bundle deciphered either side of this branch:
**100 rules added, 0 removed, and 0 of the 1,578 existing records different** --
formula, calls, state and inputs alike, compared as saved JSON. Every existing
page is byte-identical; `README.md`, `_rules.json` and `_residue.json` are the
three files that move.
**`format: false`, and measured rather than judged.** The same capture exported
either side gives **610,695 keys against 610,695, nothing added and nothing
removed, and every file in `repo/` byte-identical**. `_rules.json` gains entries
and no key: a whole-function rule is told apart by its key alone, since **no
branch key in the corpus is its own function's name** -- 0 of 1,578 -- so
`getLOG.getLOG` says what it is without a field to say it.
**Engine residue 270 rules to 297.** All 27 are new rules -- no existing rule
gained any -- and 27 of 100 is a lower rate than the corpus's own 270 of 1,578.
**Tests 3,408 to 3,429**, measured by stashing, and none removed. The full suite
is 3,347 passed and 82 skipped in 4 minutes 37; `ruff` and `mypy --strict` clean
over 848 files.
**No size cap.** `TalentCalc` is 58,368 source characters against the previous
largest rule at 17,788, and the 100 together are 322,848 against the corpus's
975,524 -- a third more source for 6% more rules. A dropped rule is invisible to
the next reader; a long one is on the page.
**The page name comes from `RENAME` for a whole function and not for a branch.**
Four of that map's five entries now name a page, because that is how the rules
citing them spell them: `Talent` and not `GetTalentNumber` (100 rules say
`Talent`), `StampBonus`, `CardBonus`, `EtcBonus`. A page under the long name
would move the dead link rather than close it.
**A page with one rule on it says "1 rule".** It said "1 rules" on 13 pages
before and would now say it on 113.
**`.claude/MASTER_STATE.md` is untouched here, deliberately.** Row 115 does not
exist on `main`: it arrives with `ad07f48`, which is on task A114's branch and
unmerged, and that commit also carries 114's `overrides/tables` to
`overrides/wiki` move -- so basing this work on it would have pulled another
task's file moves into this branch. Writing the row from `main` instead would
have had two branches adding a line for 115 to the same table, which is the
merge conflict `.claude/changes/` exists to prevent.

## 4.69.0 — 2026-09-07

**Format version 19 → 20.** The shape of the exported data changed, so a comparison spanning this release reports our own models as the game's until the older capture is re-derived.

**Nothing was excluded, and there is no list.** `dispatch_by_function` walks all
2,754 definitions the locator finds and keeps whatever `scan` finds branches in;
73 `_customBlock_` functions yield some. The other 163 were never reached, and
measured on 1.21 they split into five reasons that account for every one:
**The brief's "27 dispatch-shaped functions" does not survive measurement.** That
count came from string comparisons in the text, which is not the same as
dispatch keys. `_customBlock_5sec` takes no arguments at all and its 44 "keys"
are chest names compared against `getGameAttribute("ChestOrder")[i]` inside a
loop; `MonsterKill`, `dungeonKill`, `CastAttack2` and `CreateMonster` test no
string against any parameter -- they are straight-line runs of side effects.
**The dispatch key is the parameter the branches test.** `NotateNumber(number,
"Whole")` keys on its second argument and `GrowImgInstREAL` on its fifth, and
`scan` read the first and found nothing. Which one it is, is settled by trying
each and keeping the one that explains the most branches -- measured against the
walk itself, not by counting string tests. Counting moves `PetStuff`, which
dispatches on `e` for 29 keys and has more `"..." == t` tests inside those
branches' bodies, and loses all 29.
**A statement the minifier folded into a guard is kept, not refused.** The comma
operator turns `DummyList2 = i; if ("NPCshop" == e)` into `if ((DummyList2 = i,
"NPCshop" == e))`. A sequence's value is its last element, so the branch is
taken and the earlier elements ride down to it as a prelude and are rendered as
the statements they were written as. Refusing them cost 33 branches in seven
functions that then rendered nothing at all.
**1,499 rules -> 1,578, and 78 refusals -> 52.** Nothing was lost: the same
bundle deciphered either side gives **all 1,499 existing rules byte-identical**,
formula, calls, state and inputs alike, and 79 new ones.
**Rendered and marked, not filtered.** 41 rules across five functions now carry
what they draw, from `overrides/names/logic_kinds.toml` with the evidence
beside each: `GrowImgInstREAL` (24 easing curves), `fontorealz` (11),
`NotateNumber` (4), `FontyType`, `AdjustImgInst`. Thirteen of those were
already in the corpus and unmarked.
**Three engine rules stay, by decision.** `Oi.create("contrast")` is an image
colour matrix, `ne.createPolygon("MbsWireframe")` is Box2D geometry, and
`mapToList(map, "keys")` is a Haxe helper. They reach the corpus because it is
defined by shape rather than by the author's `_customBlock_` marker, and
`extract/locate.py` argues at length for a complete inventory over a list
someone has to remember to keep. Three of 1,578, recorded in `logic_kinds.toml`
as what they are.
**60 functions the game's own code calls from 936 sites in the rendered corpus
have no page.** They are the most-cited names in it:
**`manifest.json` no longer records where the file was.** `ExtractionReport.source`
held the absolute path of the bundle, which made it the one artefact that is not
a function of its inputs -- the same bundle derived in two checkouts gave two
manifests. It is removed rather than replaced: the archive is content-addressed
and `sha256` is already there, and any provenance at all would differ between a
live capture and a re-derivation of the same build.
**99's standing test could not have caught this and now does not have to.** Both
its processes run from one `REPO_ROOT`, so a field holding a path agrees between
them; the docstring's "one thing derivation is not pure in, and it is on
purpose" is gone, and a direct assertion that a manifest holds no path from the
machine that wrote it is in its place.
**One capture's work is done once.** A run that finds a build of the same
capture already in flight watches it instead of starting its own 145 seconds,
and reports the other run's own step so the app shows progress rather than a
spinner. `core/store/rederived_follow.py`.
**Both of its numbers were wrong first, and running it is what said so.** The
first pair measured had the follower announce that it was waiting and then give
up 11.8 s later -- *"the other run stopped without finishing"* -- with the
leader alive beside it. Two causes, both found by measurement rather than
reasoning:
* **A five-second window is shorter than the work it watches.**
  `tree_sitter.Parser.parse` over the 25 MB bundle is one C call that holds the
  GIL for **6.5 s and lets the beat thread tick once**, and the pipeline parses
  twice. `STALE_AFTER` is 30 s, which is that measurement with room, not a
  guess.
* **One failed read is not an answer.** The next pair gave up at **1.3 s** with
  a 30 s window: a beat being rewritten can come back unreadable, and the entry
  check sampled once. The write is now atomic -- written aside and renamed over
  -- and a follower needs `GONE_AFTER` (2 s) of *consecutive* silence before it
  concludes anything. Looking again costs a quarter of a second; being wrong
  costs 145.
**198 + 32 = 230 s** against the **253 s** two runs take side by side today.
Following is faster than duplicating even in the case it gets wrong.
**The root comes from the writer.** `_wiki_pages` computes it with `folder_of(...,
Tree.CHANGES)` and now returns it; `UpdateResult.wiki_root` carries it. The
reporter took the first page's parent, which is that page's *category* -- a
changelog page is filed `<Category>/<Repo>.txt` -- so page one gave
`changes/Arcade` and the first page in any other category raised. 1.21 spanned
eight categories and 24 pages, every one of them written correctly first.
**On the exit code, the brief's claim did not reproduce.** Measured: an
unhandled failure in the reporter leaves `python -m idleonwikibot` with **exit
1**, not 0 -- `main()` never returns, so `SystemExit(main())` never runs. It is
1 rather than 0 through this entry point whatever the fault. What is added is
deliberate rather than incidental: the reporting section is caught and returns
**3**, with the reason, because the capture is not what failed. A person reading
0 goes away happy and a person reading 2 goes looking for a capture that is
fine; both send them somewhere wrong about a run whose work is on disk.
**A half-extracted build skips and says what was missing.** `_manifest.json` is
written by `extract` *after every pass*, so a directory holding one has been
through the whole pipeline -- that is the marker, and it already existed. The
fixture now looks for it instead of calling `is_dir()`, then checks the sections
the manifest recorded as `extracted` against the files on disk and names the
first three that are absent. Sections recorded `empty` or `failed` have no file
by design and are not looked for.
**`format: true`.** `_rules.json` gains a `draws` key on the 41 presentation
rules -- absent rather than empty on the other 1,537, so an archived capture
does not read as wholly changed -- and gains 79 rules. `RuleRecord.from_json`
reads a record without the field, and a rule saved as bare text, exactly as
before.
**`renderer: true`, and it is the corpus rather than the rendering.** Every one
of the 1,499 existing rules is byte-identical: the same capture deciphered on
`main` and here differs in 79 added rules and in 13 already-rendered rules
gaining their presentation mark, and in nothing else. The counter still has to
move, because a capture stored at 1,499 rules compared against one at 1,578
reports 79 rules as the game's work.
**Timings, alone and beside**, on 1.20d, re-derived from the archived bundle:
**Tests 3,308 -> 3,360** in this worktree, measured by stashing, and no test
was removed. Six existing ones were updated by this task, each because this task
changed what they were about:
* `test_a_guard_that_assigns_before_it_tests_refuses_the_branch` stated the rule
  that is now reversed. It states the new one, under a new name, keeping the
  worry it was written for -- the assignment must not be lost -- and asserting
  that it is carried instead of that the branch is refused.
* Three stand-ins for `_wiki_pages` return its root as well as its pages.
* The test that read `update.run` for the page listing reads `update.report`,
  with a second beside it for where the root comes from.
* `test_two_builds_of_one_capture_leave_one_builds_work` passes `rebuild=True`,
  so neither run follows the other. Without it, following makes the test pass by
  never having two builders at all -- and the swap is what it is there for. Its
  reader thread also caught the entry being renamed mid-read and raised in a
  thread; that race is its own and predates this, but this task's timing is what
  surfaced it, so it is fixed here.
- A number on a wiki changelog page goes through the wiki's own template for
  the field it belongs to. A monster's health writes `2 E33 => 3 E35` with the
  exact figure a hover away where it wrote `2x10^33 => 3x10^35`; a drop chance
  writes `1 in 10 M => 1 in 500 M` where it wrote `1x10^-7 => 2x10^-9`. Which
  template a field takes is written down per field and per page in
  `overrides/wiki/number_templates.toml`, with what the field holds and the
  range it takes as the evidence.
- **A price and a level are written out and not abbreviated.** The template
  keeps three significant figures and rounds up, so 261,725 and 261,410 both
  read `262 K` -- a field that changed, published as a line saying it did not.
  Fifty changed lines across every pair of captures do that, and every one is a
  sell price or a level cap.
- Four sections are stored the other way up -- a list of purposes, each purpose
  a whole table of sentences -- and their 151 marks are now read. A section
  says `transposed = true` and a reading covers a purpose where an upright one
  covers a column, counted and refused the same way. **No mark in one of these
  can be said from its own row**, because the row is the sentence, so all 151
  are settled `unsayable` with the reason per purpose.
- The developer question list has a place for a question nobody can derive, and
  a regeneration keeps it. Five are in it, four of which were sitting in task
  briefs: what `Qindicator6.png` means, which `PetStats` column `RANDOlist` 55
  fills, and the two columns a sentence needs and nothing names. **The report
  could not be regenerated at all**: a row path with no delimiter split on an
  empty string and raised, so the document had been stuck on 1.20d. It reads
  the newest build on disk now rather than a version number typed once.
- `SlabOrder`, `DetailedRecipes`, `VendorItems`, `PORewards`, `AreaData`,
  `DefenseList` and `Achievements` each have a written proposal with the
  measurement behind it, in `.claude/notes/the-one-page-cargo-tables.md`.
  Nothing was uploaded and no generator was written.
**The trap task A107 was written to avoid is gone**: `{{Numdisplay}}` renders
`0.001` as `0.001` and `0.000000002` as `2 E-9`, where it used to render both
as `0`. What replaced it is that a negative exponent gives `<BAD NUMBER>` and
files the page under two maintenance categories with no message shown, so every
value is handed over written out in full whatever its magnitude.
- The engine-namespace residue bound is 22 rather than 6, and every one of the
  22 rules is accounted for. The whole increase is two functions that had no
  rules at all until the dispatch key became the parameter the branches test:
  `GrowImgInstREAL` went 0 to 24 and `mapToList` 0 to 1. The receiver is the
  function's own parameter in 20 of them, a variable the rule assigns in one,
  and the array `mapToList` declares above the branch in the last -- none is a
  receiver bound to nothing, which is what the category was made for. A second
  check names the seven functions, so a receiver in a function nobody has read
  fails even when the count does not.
- A wrapped rule line keeps its indent. `logic --function X --key Y` folded a
  long line and put the first piece back at column zero with the continuations
  indented, so a statement inside a loop read as one that had left it. Console
  view only -- the stored formula and the markdown pages fold elsewhere and are
  unchanged.
- The developer question list is three modules instead of one file of 1,643
  lines: the ten sweeps, the sections that put each finding into the game
  author's own words, and the document itself. `check_vocabulary` -- the one
  rule that refuses the whole document -- now sits at the top of the sections
  rather than 1,400 lines from most of what it guards. **Both generated
  documents are byte-identical across the split.**
- The four override files that are about the wiki rather than about the game
  are in one folder. `wiki_pages.toml`, `wiki_prose.toml` and
  `wiki_bonus_tabs.toml` join `number_templates.toml` in `overrides/wiki/`, and
  `tables/` is again only what its line claims. Which of the two a file goes in
  is settled by what could contradict it: the bundle can contradict a table of
  cauldron bonuses and has no opinion about what the wiki's own pages say.
**false**: the deciphered corpus is 1,578 rules and 736,173 characters either
side, identical -- `_wrap` is called only from `Deciphered.render()`, and
`_rules.json` holds the unwrapped formula.

## 4.68.0 — 2026-09-07

**Format version 18 → 19.** The shape of the exported data changed, so a comparison spanning this release reports our own models as the game's until the older capture is re-derived.

- `readouts.toml` gained a reading that covers a whole column, checked against every row it claims, beside the per-row readings it already had. That is the shape the game's own code has, and it is what lets one sentence say what `SummonUPG` does instead of twenty-six copies of it.
- **39 sections read, 86 readings, 681 marks settled.** Six say their arithmetic, four are the page's to write, three are not marks at all, and 73 are recorded as unsayable with the reason. Every `covers` count is counted by the repository, and all 39 sections build clean on 1.21 **and on 1.20d**.
- A reading now carries one of four verdicts. `presentation` and `not_a_mark` are new and both had to exist: without them a talent's second table and `DungeonTraitRepo`'s ``~`` meaning *and* would have printed `?`, which is a wrong answer that looks like a careful one.
- `core/bonuses/text.py` no longer keeps its own list of marks; `MARKERS` is derived from `marks.VOCABULARY`. It had fallen one character out of step -- ``#``, which the game writes 52 times in the fields that state an effect.
- `_says` splits a third shape: a clause whose only marks are ones no page can ever carry. Five spelunking descriptions stop carrying a readout of the reader's own save, and a description that is nothing else is still kept whole.
- The spelunking chapter table publishes its curve, so `Module:Spelunking` can write the marks instead of deleting them. The cell read *"x Total Spelunking POW"* -- a finished sentence with its number missing.
**Upgrade 22 is answered, and it is not a hole in the export.** Nine shop upgrades are read by no rule, not one: 22, 34, 36, 37, 39, 40, 48, 58 and 62. They share a shape -- every one fires at a moment in play (taking the rope exit, defeating the lore boss, a *2x Statue Drop* occurring) rather than standing as a bonus something computes. All 59 standing bonuses are read. `ShopUpgBonus` appears in no extracted section and only in the 1,499 deciphered rules, so event code is simply outside what the decipherer covers. Nothing to fix, and no task to raise.
**How `format` was measured.** The same capture exported either side. Of 802 files, **796 are byte-identical**; the six that move are `ReadoutRepo`'s own JSON and TypeScript, which changed shape, plus a new `markVerdictEnum.ts`. Separately, all nine wiki data pages either side: **eight are byte-identical** and `Spelunking-data.json` moves exactly as intended -- five upgrade rows whose readout clause went to `totalBonus`, and twenty chapter rows that gained `form`, `x1` and `x2`.
**How `renderer` was measured.** Nothing under `core/logic/`, `core/extract/` or the deciphering path is touched, and the export diff above is confined to one repository.
**What is not covered, and why.** Four sections are stored the other way up -- the section is a list of purposes and each purpose is a whole table, so `NinjaInfo[38]` is a table of sentences and there is no column to address. `overrides/names/section_indexes/` is where a purpose gets a name and it is half written: 17 of `NinjaInfo`'s 42 and 20 of `Research`'s 44, and **not one of the indices holding these marks is among them**. `NinjaInfo` (43 marks), `Research` (55), `Spelunky` and `EmperorBon` are named in the override file as blocked on that, with their indices listed.
**Two marks are recorded as unsayable because nothing says which column they are**, which is the honest verdict and not a gap in the reading: `GuildBonuses`'s ``]`` -- the guild size a bonus stops at, where the row holds both 200 and 50 and either reads as a guild -- and `CoralReef`'s ``}``, a second value on a row of ten unnamed numbers.
- Re-deriving one bundle twice gives the same four artefacts, and the suite says
  so rather than a person having checked once: two derivations of one archived
  build, in two processes at two hash seeds, byte-compared.
- One rule of 1,497 came out two ways from one bundle.
  `DungAction.SwitchActivated` names two equally worthwhile values, and which of
  them took `_value` rather than `_value2` followed the order a set of strings
  happened to yield -- which Python reseeds in every process. The pick is now
  the rule's own text, so it is the same in every run.
- Two runs can no longer build one cache entry into one directory. A run builds
  beside the entry and takes its name by rename once it is whole, so what a
  reader is served is one run's work or the other's and never two files of each.
- `archive rederived` lists what a run that died left behind, which is not an
  entry and is served to nobody.

## 4.67.0 — 2026-09-07

- **An amber icon is held to a height, not a width.** The files are uploaded at
  twice the game's size, so an icon left to itself drew 60 pixels wide and
  towered over the sentence it sat in. The five tiers are 27 pixels tall and
  between 27 and 30 wide, so height is the dimension that makes them agree.
- **Both figures in the Cost column say what they are.** They are the price with
  nobody behind them, so they read `Base unlock` and `Base level 1`, and the
  column says what a real player's discounts do to them.
- **`p.store` never passed `filled`.** Task A104 publishes it, the store template
  declares and stores it, and `p.shop` reads it — but nothing carried it between
  the data page and the template, so **every mark on the page was still the
  placeholder**. 104's work was reaching the wiki and stopping one hop short.
- **The gold ball shop is a Cargo table**, and the Arcade article's list reads
  from it. The hand-written table had drifted three ways: it listed **67 of the
  game's 72** and missed `% Refinery Speed` outright, it marked **eight of a
  rotation's nine**, and its *"more expensive"* note sat on the six bonuses
  costing 139,478 and on **none of the five costing 216,306**, which are the
  dearest in the shop. The note is replaced by the figure.
- **`Module:NumberFormater`, taken from the game's own display code**, so a
  number on the wiki is abbreviated the way the game abbreviates it rather than
  by a rule somebody invented. `Chancedisplay` now borrows it: a denominator is
  a count of attempts, so it reads `1 in 66.7 B` rather than
  `1 in 66,700,000,000`, and a millionth is `1 E-4%` rather than a row of zeros.
  What stays in `Chancedisplay` is what makes a chance a chance — the inversion,
  the rare marker, the sort value, the text-only span.
- **Three faults the render found and the code did not.** `tostring` writes a
  small float as `2e-06`, whose digits read as `206`, so **a millionth displayed
  as two hundred and six**.
- **A price is not abbreviated.** Costs are written with separators rather than
  through `{{Numdisplay}}`, which turns 284,977 into `285 K` — right for a bonus
  you read past, wrong for a price you save up for.
- **A card does not repeat the level cap.** Every bonus in the shop stops at
  100, so a rotation saying it nine times says nothing nine times; `MaxLevel`
  stays in the Cargo table for a page that wants to state it once.
- A row with no `Ordering` is skipped: saving the module leaves one empty row
  until the next recreate, and drawing it would put a blank line and a red
  picture link in the middle of the shop.
- **The `/sandbox` copies are gone from the folder.** They carried the
  comparison that found the three formatter faults; both modules are published
  and verified now. **The Title Case guard was right to refuse them** rather
  than being widened to let them through. They remain on the wiki — deleting a
  page is not something this bot does.

## 4.66.0 — 2026-09-07

**Format version 17 → 18.** The shape of the exported data changed, so a comparison spanning this release reports our own models as the game's until the older capture is re-derived.

- Every animation is now written at **two pixels to one**, nearest-neighbour,
  which is the scale the wiki has held them at since 2024 and the bot has never
  written. 718 GIFs on 1.21, 7,845 frames, **every 2x2 block one solid colour**
  and every animation exactly twice its previous size on both axes.
- The NPC animations are written at the same scale as the monsters. They are cut
  by their own code and would otherwise have been the one folder in `images/`
  still at one.
- Frame counts, durations and byte-reproducibility are unmoved: 718 of 718
  identical across two runs, and no animation gained or lost a frame.
**The 2x was never a resize, which is why no script had one.** Measured over the
2024 files on the wiki: every `Idle` and `Walking` frame is solid in 2x2 blocks
and **every `Death` frame is not** -- their fade dissolves a single pixel at a
time, which happens only where the art was already at two when the fade was
composited over it. Nothing shipping can be read at that scale (0 of 18,454
assets on 1.21, and 0 on each of the other 51 builds held), so nearest-neighbour
doubling is the only route and that fade cannot be reproduced. Ours dissolves in
blocks, and `animate.upscaled` says so.
**The sizes do not match those files and are not meant to.** The 2024 script took
one bounding box over a whole sheet and cropped width only per animation; ours
crops both axes per animation and pads by a pixel. Twice our Candalight idle is
88x96 against the wiki's 84x108. "Exactly twice what the bot wrote yesterday" is
the check that can hold.
- The game's substitution marks have a vocabulary in one module, `core/bonuses/marks.py`: eight of them, what each stands for, and which can never be a page value. `{` and `@` stay for the presentation layer.
- `overrides/tables/readouts.toml` says what a mark on a particular row is worth, with the bundle expression quoted beside each entry. `ReadoutRepo` refuses one whose row has been renamed or whose sentence no longer has that mark, so a renumbered shop is caught rather than published against the wrong upgrade.
- The spelunking shop's Cargo table gains `Filled`: the game's sentence with the numbers a page can carry put in, **beside** the raw `Description` and not instead of it. Six shop rows the wiki drew as `xx more amber` and `xx more resources` are gone; six rows now say their arithmetic, and nine readouts are recorded as unsayable with the reason.
- A mark with no entry prints `?` rather than `x`. The game writes `x` after a multiplier itself, which is what produced the doubled letter.
**The placeholder, and why `?`.** Measured on 1.21: six shop rows rendered a doubled `x` -- 18, 21, 22, 40, 49 and 65. `x` beside the game's own `x` cannot be told from it. The maintainer chose one placeholder for every mark and every section over dropping the clause, which on rows 40 and 43 would have left no sentence.
**How `format` was measured.** The same capture exported with the old code and the new, into a scratch tree either side. Every one of the 797 existing files is byte-identical; five are added -- `list/Misc/ReadoutRepo.json`, `repo/Misc/ReadoutRepo.json`, `ts/data/ReadoutRepo.ts` and two model files. That is the whole of the change to the export: a new repository, and no field of an existing one moved. `Filled` is a wiki data page and not part of the export.
**How `renderer` was measured.** Nothing under `core/logic/`, `core/extract/` or the deciphering path is touched, and the export diff above is additive only. `generated/exported/*/logic/` is written by the `logic` command, which reads none of the modules this branch changes.
**Two rows where the survey note was wrong, and the maintainer ruled on both.**
`Deep Pockets` (21) is not `1 + 7 x {%`: the bundle reads
`1 + ShopUpgBonus(21, 0) * (GenINFO[70] + 1) / 150`, an unnamed live depth, so the
sentence's own *"on Depth 7"* example cannot be reproduced from it.
`Rope Subsidy` (22) has **no rule anywhere in the extracted logic** -- the only
basis for filling it was that two other `}` rows in the same section are
`1 + b/100`, and a section convention is not evidence for a row. Both are
recorded as unsayable.
**Three things the note's survey did not have.** There are **eight** marks, not six: `]` is real in `Owlz` (*"]x Faster"*) and `GuildBonuses` (*"] members or less"*), and `[` in `DungPlatforms`. `}` has **six** readings across 52 sections, not five -- the sixth is that in `TaskShopDesc` and `TaskDescriptions` it is **a name and not a number**, *"Unlocks recipe to craft Amarok }"*, which is what a generalised arithmetic rule would have written over. And the counts, re-taken over the sections the game ships in English: `{` 4,393, `}` 794, `$` 215, `#` 44, `^` 30, `~` 26.

## 4.65.0 — 2026-09-06

- **A rock is one thing and a tunnel is another**, so each fills its own Cargo
  table and every field belongs to exactly one of them. `SpelunkingRocks` holds
  the 115 rocks with their tunnel's *number*; `SpelunkingTunnels` holds the ten
  the game has named, with the boss depth and what finishing one unlocks. A page
  wanting both joins on `Tunnel = Position` rather than reading a copied field.
- **Five tunnels are not published.** The game's list holds fifteen and has named
  ten; the rest are `Name11` to `Name15`, a position with nothing in it, and a
  placeholder on a page reads as a place. The ten that remain are exactly the ten
  that have rocks.
- Two subjects the bot did not model are modelled now. **`ElixirRepo`** reads
  `Spelunky` at 16 and 17 -- the twelve sentences and the twelve numbers that
  fill their `{` in -- and **`HaulRepo`** reads 3, 4 and 5, the twelve things an
  object can drop with the colour the game draws each in. Neither is named by
  the game: the elixirs are twelve copies of `Name0` and a drop is a slot
  number, so both are keyed by position.
- A repository can now say a placeholder field comes from **a plain list rather
  than a row**. `HaulRepo` reads three entries side by side, so no entry holds a
  row, and `Spelunky[3] column 0` would name a column that section has not got.
  The address stops at the entry instead.
- Spelunking's rocks are published to the wiki. `Module:Spelunking/data.json`
  carries all **115**, with the tunnel each belongs to, its POW requirement,
  health, amber multiplier and minimum depth -- and a flag saying which of them
  is a lore boss.
- **A lore boss is a rock.** The game keeps the ten of them in `SpelunkRocks`
  beside the pebbles, in the same eight columns; what marks one is that its
  minimum depth is its tunnel's boss depth, which picks out exactly one rock in
  each tunnel. The bot works that out so a page can draw the bosses without
  knowing the rule.
- `PowRequirement` is the game's own arithmetic, read out of the bundle rather
  than off the wiki: `100 x the tunnel's factor x the rock's base`, and where
  `InfinitePowScaling` is 1 the game raises `PowMulti` to the depth past the
  rock's first. That last part is not published as a number because it is not a
  fact about the rock -- it depends on how deep the player is.
- New wiki pages are named in Title Case, and a check now says so rather than
  leaving it to whoever remembers. The fourteen that predate that decision are
  named in the test as the debt they are, so a fifteenth cannot be added
  quietly -- `Data:Spelunking Notes` was `notes` until it was caught by eye,
  copied from `Data:Tome notes` without noticing that one is the debt rather
  than the pattern.

## 4.64.0 — 2026-09-06

**Format version 16 → 17.** The shape of the exported data changed, so a comparison spanning this release reports our own models as the game's until the older capture is re-derived.

- **The game's author's own notes are transcribed onto the models, and question 3
  falls from 171 columns across 47 tables to 103 across 33.** Sixty-eight
  columns answered: 66 from the document and 2 from what task A98 had already
  read but never named.
- **Question 10 falls from 68 rows to 11.** The author writes out `exponent`,
  `linear` and `step` as formulas, so `models/formula.py` knows them and
  `ButtonTasks` carries a `Scaling` like every other curve in the game. Two of
  the three turn out to be curves it already had: `linear` is `bigBase` and
  `step` is `intervalAdd`.
- **`TieredUpgrade` is one model over four tables and the author answers them
  differently**, so the three columns they disagree on move to a subclass per
  table -- `Cost TYPE` in `ArcaneUpg` and `ArmoryUpg`, `Filler` in
  `UpgradeVault`, and `GrimoireUpg` keeps positions because the document does
  not cover it.
- **Two names were the rule that reads them rather than what the row is.**
  `Research[32]` was `UpgCost` and is the order the sushi upgrades are listed
  in; `Research[43]` was `ArmoryUpgCost` and is the Royal Armory's. Both are
  corroborated by being permutations against tables of exactly the right size.
  `Spelunky[26]` is newly named, and `evidence = "developer"` is a fourth kind
  -- the only one that may correct a `rule`.
- **`Titans` columns 5 to 8 are unchanged and the reason is on the model.** The
  author says they were meant for elemental resistance and then that they do not
  remember, which is not an answer; all four are `1` on all 35 rows.
- **`named-columns.md` now counts the author's words apart from ours**: 543
  names on positional columns, 135 with evidence, 68 of them authored.

## 4.63.0 — 2026-09-06

**Format version 15 → 16.** The shape of the exported data changed, so a comparison spanning this release reports our own models as the game's until the older capture is re-derived.

- **618 names confirmed against 196, and the queue's first 3 rejections.** 383
  save slots where the game reads the container and a shipped table at one index
  and a real save is *exactly* as long as that table, and 39 more where the
  game's own name for the function or rule a slot lives in shares a word with a
  name transcribed from a cloud save.
- **The 0.9 band no longer claims two names agreed.** It is documented as "two
  independent routes agree" and 762 of its 763 rows had exactly one route that
  produced a name; the corroborating route reached the row and said nothing. The
  band now says what happened, and a save's length says "exactly as long as the
  table" or "long enough, with 66 spare, and worth nothing beyond that".
- **Three names at 0.9 were wrong, and a reader could not have told.**
  `save.StampLevelMAX[0]` was proposed as "+{ Base Damage" -- a real string from
  the right table at the right index, on a slot holding a whole stamp book. A
  table whose rows differ in width is a table of groups and has no name column,
  and is refused as a source of names.
- **`Meta.leaf` removed** -- the key, `Model.is_leaf()`, and all 27 declarations
  across 26 models. 15 of the 27 have a `render()` that drops at least one field,
  so it could never have been wired up as declared, and `SAID` already does the
  half that works. Declaring it now raises.
- **Every one of a stamp's thirteen values is named from the game's own cost
  function.** `material_cost_exponent` and `coin_cost_exponent` were the *base*
  of a power rather than its exponent; `start_value` is the material cost's
  multiplicand; `i10` indexes `save.Lv0` and governs over-levelling; `i12` is a
  pixel offset on one drawn line.
- **New report `named-columns.md`**: 458 names this project gave to positions in
  the game's data, and how many say what they rest on. 64 today.
- **Question 3 re-measured at 175 columns across 47 tables**, and 33 of them hold
  the same value in every row -- said beside the position, because "reserved" or
  "left over" is a one-word answer and "what does it hold" is not.
- A command that needs a re-derived comparison now does the re-derivation,
  says so, and carries on. `changelog`, `update` and the app join
  `wiki-changes`; 1.21's changelog previously named its own defect, printed the
  command that fixes it, and published the distorted numbers underneath.
- `changelog --rederive` inverts to `changelog --at-the-time`, the name
  `wiki-changes` already uses, and `--rebuild` comes across with it. `update`
  takes `--at-the-time` too. Both modes are still reachable and every run says
  which of the two it answered.
- Whether a capture is behind is now one rule, `store.rederive.behind`, asked of
  what this code writes and on **both** counters. The three surfaces disagreed:
  `wiki-changes` asked the format against the current one, `changelog` compared
  the two captures' renderers to each other, and `update` and the app asked
  nothing.
- The app builds the comparison you opened, showing the reason and a live
  progress bar, and every later view of that pair is immediate. It runs the real
  `changelog` command through the app's own runner rather than the pipeline, so
  it holds the one-run-at-a-time lock and is recorded in the run log. Both the
  index and each repository page now say which of the two questions their
  numbers answer.
- A cache entry no run can serve is removed by the rule that identified it,
  **file by file and never a directory whole**, and the run says what it removed
  -- two measured rebuilds each reported `removed 1,186 files, 126.7 MB`. A link
  anywhere under an entry stops the removal rather than being followed.
- New `archive rederived`, which lists the re-derivation cache with the counters
  that made each entry, and `--prune`, which removes every superseded one
  without re-deriving anything. On 2026-09-06 the cache held **9 entries at
  1,008.8 MB, 7 of them (755.1 MB) unservable** -- at formats 6, 12 and 13
  against a current 15.
- `store/rederive.py` grew from 337 lines to 565 and holds two subjects, so the
  second one is now `store/rederived_cache.py`: what a previous re-derivation
  left on disk and whether this code can use it. **333 and 272 lines**, both
  under the cap. The new module never starts a pipeline, which is what makes it
  safe to ask from a web request.
- **Measured 2026-09-06.** One re-derivation is **144.2 s** (extracting 108.1,
  exporting 11.9, deciphering 24.1) and 124 MB; a pair is ~288 s. The same pair
  from the cache is **0.003 s**, against the 2.2-3.6 s `build_changelog` already
  spends. A second consecutive `changelog 1.20d 1.21` took **4.0 s** and both
  sides said they read the cache.
- The bot can now set a subject's presentation pages up itself. `wiki-pages`
  creates the modules and templates in `wiki/` that make the wiki read a
  subject's Cargo data, so the once-per-subject paste is a command rather than
  fifty-five files by hand. **Created, never edited**: a page already on the
  wiki is reported and left alone, because after the first write it belongs to
  whoever maintains it. `--overwrite` rewrites one anyway, for a template still
  being designed, and prints the diff of what it would replace first.
- `wiki-edit-once` edits **one article, once**, to swap a hand-written table for
  a call to the generated one. It writes no marker and records no ownership, so
  the article stays its editors'; it takes one page and one file and there is no
  way to give it a list. It refuses a page the bot already owns, a page that is
  not there, and a file that would blank one.
- How much of a page the project claims is now one thing rather than two.
  `Ownership` names the three that are real -- **owned** (marked, rewritten every
  run), **created** (marked, written once) and **handed over** (unmarked, written
  once, then somebody's) -- and the marker follows from it. The fourth
  combination, unmarked and rewritten, is a page claimed without saying so and no
  caller can ask for it.
- A handed-over page carries no marker, so the marker guard cannot be what stops
  an article being rewritten from `wiki/`. The bound is the namespace: nothing
  outside `Template:`, `Module:` and `Data:` may be named there, checked against
  the real folder rather than a fixture.
- `wiki/_pages.json` names each file's page, because a filename cannot be turned
  back into a title -- `_` stands for a colon, a slash or a space depending on
  where it falls. A test holds the manifest and the folder in step both ways.
- `credentials_home()` says it returns a file rather than the directory holding
  one. Read as a folder it produces `credentials.toml\credentials.toml`.
- `tests/test_npcs.py` read two builds at once: the NPC sprite sheet came from
  "the newest capture that still has its pak" and the dialogue rows were pinned
  to `1.20d`. Capturing 1.21 turned `main` red on `Wavey_Wayne`, 1.21's new NPC,
  who has a sprite and a dialogue row and was extracted correctly on both sides.
  Both halves now name one build, in one module-level constant.
- The assertion is untouched. `questDisp` is still the one animation allowed to
  match no row, and the test still goes red on a sheet carrying a name no
  dialogue table has -- shown by giving it an invented `Nobody_Home`.
- **The sweep, which is the deliverable.** Of **37 tests whose colour depends on
  this checkout's own data**, **35 name a build and do not follow the archive**,
  **1** parametrises over every archived capture and names each in its own test
  id (`test_export.py`'s registry check, deliberate and marked `archive`), and
  **1** did both -- this one. **There is no second instance.** Task A77 swept 170
  tests that named *no* build; a test naming one in half of itself is the shape
  that sweep could not see.
- **Measured 2026-09-06**, all four pairings of the two builds. 1.21's sheet has
  **122** animations and 1.20d's **121**; 1.21's dialogue tables have **123**
  rows and 1.20d's **122**. Sheet and rows from the same build pass either way
  round -- which is what says the fix is *the halves agree* rather than *1.21
  specifically*. The mixed pairing the code produced fails; **the other mixed
  pairing passes and should not**, so an NPC the game had dropped would have
  gone unreported. Only one of the two ways to disagree was ever loud.
- **A comparison empties its output directory before it writes.** The changes
  tree is named for the newer build alone, so every comparison ending at 1.21
  writes into `1.21/wikitext/changes` whatever it compared or how — and
  `run_wiki_changes` only ever wrote. A page the previous run produced and this
  one does not survived indefinitely.
- **Eleven stale pages were one command from being published as 1.21's news.**
  An at-the-time run of 1.20d → 1.21 left 24 pages; the re-derived run of the
  same pair produced 13 and overwrote those, leaving 11. They were `Bubble` (all
  232 rows), `Card` (all 273), `Item` (400), `Talent Tree`, `Arcade Bonus`,
  `Guild Bonus`, `Post Office Upgrades`, `Chapter`, `Bonus`, `Gem Shop` and
  `Dungeon Passive` — **precisely the repositories tasks A79 and A83 converted.**
  This project's own model work, wearing the game's clothes.
- `changes.empty(root)` takes every page and the directories they sat in before
  the run writes, and **returns what it took so the run says so**. `_pair.json`
  the caller rewrites immediately; `_uploaded.json` is what was last published
  and nothing regenerates it, so both are kept.
- **An at-the-time tree is refused at upload**, from the mode `_pair.json`
  already records. Refused rather than warned: the mode is knowable here and
  invisible to a reader of the published page. **A tree recording no mode is
  still published**, because not knowing is not the same as knowing it is wrong.
- Five of the eight columns on a spelunking rock have names now, taken from the
  headings the wiki's own `Spelunking` tables print and checked against every
  rock both sides carry: `x1` is **Health** (89/89), `x4` is **Minimum Depth To
  Spawn** (89/89), `value` is **Amber Amount Multiplier** (88/89), `x3` is **POW
  Requirement Multi** (8/8 -- the page prints an em dash on the other 107), and
  `x5` is **the tunnel's POW factor**, one per tunnel. `chance` becomes
  `pow_base`: it is not the POW requirement on its own, but `pow_base x 100 x
  the tunnel's factor` reproduces the wiki's figure on all 89.
- `x2` keeps its neutral name. It is 0 on 104 rocks and 1 on 11, and nothing
  says what it selects.
- **A tunnel's boss depth is the depth the game tells a player**, which is one
  more than the column holds. The game does the adding itself --
  `"Lore_Boss_found_at_Depth_" + Math.round(Spelunky[7][tunnel] + 1)` -- and
  compares the raw value against its own depth counter, so the stored number is
  an index and publishing it under a heading reading *Depth* was off by one
  everywhere. All nine depths the wiki publishes now agree exactly.

## 4.62.0 — 2026-09-06

**Format version 14 → 15.** The shape of the exported data changed, so a comparison spanning this release reports our own models as the game's until the older capture is re-derived.

- `release` hands its commit message to git on stdin instead of putting it on the
  command line. Windows refuses to start a process whose command line runs past
  32,767 characters -- measured at 32,743 for a single `-m` argument -- and a
  release entry passes that on its own: 4.61.0's is 42,774 characters, and 83,468
  bytes as a commit message. A release that long wrote all three of its files and
  then failed to record any of them.
- A release that cannot commit now leaves nothing applied. Every file it touches
  is read before the first one is written, and any failure between there and the
  commit puts all three back byte for byte, clears the index, and says so -- so
  the same command can simply be run again. Before, it left the version bumped,
  `RELEASES.md` rewritten and the fragments deleted, all staged and uncommitted,
  and said none of it.
- The rollback stops at a commit that has already been made: HEAD is compared
  against what it was, and a release that got as far as recording itself is
  reported rather than undone.
- **A curve and its two arguments are one field, in the six repositories that
  had them apart.** `SpecificItemRepo` 128 rows, `ArcadeBonusRepo` 72,
  `PostOfficeUpgradesRepo` 72, `ChapterRepo` 20, `GuildBonusRepo` 18,
  `DungeonPassiveRepo` 16 -- **326 rows**, every one a function
  `formula.is_known` reads, and every count identical before and after.
  `BubbleRepo`'s 232 were task A79's.
- **`held()` gathers several columns into one nested field.** `column(n)` binds
  one field to one position; `held(x1=1, x2=2, func=3)` binds a held model to
  the positions its own fields come from, `from_row` assembles it, and
  `expected_width` counts those columns as required like any other. The
  positions need not be adjacent or in the held model's order -- `GuildBonus`
  writes its function at 6 and its arguments at 4 and 5. The alternative was the
  same edit written by hand in six repositories.
- **`formula.Bonus` is gone and `Scaling` has its four methods.** `Bonus`'s own
  docstring claimed it *"attaches to any model carrying func/x1/x2"*, which is
  what `Scaling` is -- except that only a `Model` can be a field, be diffed, be
  presented and be exported. **Nothing but its own tests ever imported it.**
  `at`, `description` and `sample` moved across unchanged; the effect
  substitution arrived as `filled`, because `render` already means *this model,
  said in one line*. Its four tests moved with it and gained a fifth, for the
  empty curve every one of these fields can hold.
- **`Meta.leaf` is not declared on `Scaling`, and the reason is measured.** A
  changed curve already prints as one line -- `approaches 60, half of it at
  level 100 (decay)` -- and that comes from `SAID`, not from this key. The
  rendered line is **byte-identical** with `leaf = True` and without it, because
  `Model.is_leaf()` is called by nothing but its own two tests. Declaring it
  would have recorded an intent that reads as a mechanism.
- **The growth functions nothing can evaluate are now a question, swept rather
  than listed.** `ButtonTasks` column 2 says `exponent` on 34 rows, `linear` on
  17 and `step` on 6, and no row of it names one of the thirteen branches;
  `ClassFamilyBonuses` column 3 says `txt` on 11 against 31 that do. Both reach
  `reports/questions-for-the-developer.md` as question 10.
  **Derived from the models, never written out here.** Each model already
  declares which column its function comes from and each repository the tables
  it reads, so a vocabulary a later build introduces is asked about the first
  time it is exported. A first attempt listed the pairs by hand and asked about
  column 3 of `ButtonTasks`, which holds a rate. **And a number is not a
  function name**: `CardSets` has a column this project called `scaling` holding
  2, 5, 6 and 10, and asking about it would be asking the game's developer to
  explain a word this project chose.
**`format: true`, measured rather than assumed.** 1.20d exported either side
into separate trees and compared file by file: **170 of 177 byte-identical**,
and the seven that differ are the six converted repositories and `ItemRepo`,
which carries `specific.stampData`. Nothing else in the export moved.
**Group C is untouched, and that restraint is half the task.** 3,196 rows across
52 repositories carry `x1`, `x2` and upward -- up to `x12` on `Colosseum` and
`Titan` -- with nothing naming a function. They look exactly like the six and
are not: calling one a curve is the invented meaning this task exists to
prevent. The file-by-file comparison above is the check that none was touched.
**Two residues, unnumbered, in `.claude/tasks/`.** `Meta.leaf` is declared 27
times across 26 models and read by nothing. And six `StampData` fields carry
names this project gave rather than the game or the wiki -- the wiki writes them
as `i4`, `i6`-`i9` and `i11` -- in a file whose own comment says nobody has
worked out what four of them mean.

## 4.61.0 — 2026-09-06

**Format version 13 → 14.** The shape of the exported data changed, so a comparison spanning this release reports our own models as the game's until the older capture is re-derived.

- A changelog page stops printing fields written for us. `Meta.hide` was
  declared, wired into all four renderers and empty; `Source` and `Asset` now
  declare theirs, each entry with its reason. On 1.19b -> 1.20 a patch's field
  lines fall from **9,268 to 3,777** and its pages from 10,932 lines to 4,927.
- **A row that arrived or vanished whole no longer repeats its own headings.**
  Three fields name a row rather than describe it and each is written above it:
  the one it is titled by, the one it is keyed by, and the one it is grouped by
  -- `Fudd Hat`, `EquipmentHats141`, and the `Premium Helmet` its table is
  headed with. All three are *shown* rather than hidden, so none is owed a
  count.
- **A new row's empty side is blank, not struck through.** The wiki's template
  crosses out whatever second parameter it is given, so `--` came out as `==` on
  every line of every new row. Given nothing to strike, it writes nothing.
- **A monster's sprite geometry and an enemy's navigation are hidden.** Which
  face the sheet uses, how far it is nudged, how tall it is, which frame it
  walks and dies on -- a patch note saying a rat's death frame moved from 21 to
  22 is this project reading an animation table out loud. `navigation` is a
  property of the page order rather than of the monster, and moves whenever
  anything is inserted near it.
- **A drop renders without an exponent.** `Drop.render` used `:g`, which prints
  `3e-07` for a card that falls once in three million.
- **`typeGen` is hidden.** `aHelmetMTX` is the token that picks which of the
  twenty item models gets built -- written for us, and it says nothing to a
  reader that `Type` has not said in their own words.
- **Nothing is capped any more.** A list wrote four elements and a sentence
  counting the rest; `ELEMENT_LIMIT` is gone and every element is written. It
  was not even buying a shorter page in the common case -- a remainder of one
  costs the line it saves -- and the element it withheld was the *last*, which
  on a companion's five-tier `chances` is the five-star number. Eleven of the
  twelve notes on 1.19 -> 1.20 were exactly that. **A field a changelog leaves
  out is declared on the model, with its reason beside it and its count on the
  page; a blanket cap is neither.**
- **A whole list of scalars is one numbered value.** `Chances` took six table
  rows labelled `[0]` to `[4]`; it takes one, reading
  `1) 0.28 · 2) 0.35 · 3) 0.45 · 4) 0.57 · 5) 0.85`. The position is kept
  because it is often what an element *means* -- those are a companion's five
  star tiers -- and numbered from one, because `[0]` is an array index and a
  reader counting a list starts at the first. A list that **changed** still
  goes an index at a time, since there the index is the news, and a list of
  **objects** still opens into an entry per element with its fields beneath.
- **A field nothing declares is still given its words.** `levelReqToCraft`
  reads `Level req to craft`. Two things put an undeclared key on a page and
  neither is a reason to show a reader camelCase: an archived export holding a
  field the model has dropped, and a repository whose rows are **several
  models** -- `SpecificItemRepo` builds one of twenty by `typeGen`, and its
  style comes from the base, which declares five fields of the eighteen a
  helmet has. `x1` and `i2` still stand exactly as they are: they admit that
  nobody knows what the column holds, and "X 1" would make the admission look
  like a name.
- **Every page swept, not just the ones complained about.** All 42 pages of a
  patch, censused field by field with a sample of what each says: **4,826 field
  lines over 290 (page, field) pairs**. Three kinds are now left off a page,
  each entry with its reason -- what the *engine* needs, what *we* wrote, and
  where a thing sits in a menu.
  **The unnamed columns stay.** `x1`-`x5`, `D`, `K`, `S` are 760 lines and the
  single biggest group, and hiding them would bury real game data nobody has
  named yet. They keep their raw names for the same reason they are in
  `reports/questions-for-the-developer.md`.
- **A container that opens into nothing is dropped, not dumped.** Hiding every
  field inside one left the line falling back to its own value, which for a
  container is a line of JSON -- putting back the thing the opening exists to
  remove. Found by re-rendering after the sweep rather than reasoned about.
- **A changed row with nothing left to show is not listed.** Hiding a field left
  fourteen rows headed and empty -- a heading saying something happened and
  refusing to say what, which is the fault `_new_fields` exists to end arriving
  from the other side. Eleven were tome lines whose interface position moved,
  one an enemy's navigation, two a portal's scene id from either side. A row
  that **arrived** keeps its heading whatever else it has: that it exists is the
  news.
- **A card is a card everywhere, not only in a drop.** `Source.item_name`
  refuses a placeholder and asks the card's own row, so this reaches the pages
  that were already publishing `DONTFILL` -- the NPC quest rewards among them.
  `card_name` hands the id back for anything that is not a card, so it costs
  nothing to ask.
- **Odds that say nothing are not written.** A coin's chance is `0` because
  coins are not rolled at all, and `(0)` beside them reads as *never drops* --
  the opposite of true. A `1` is the other end: a drop already listed is assumed
  to fall, and the number only adds a decimal point. `{{Coindisplay|69}}` and
  `{{ItemDisplay|Rats Tail}}` where `69x Coins (0)` and `Rats Tail (1)` stood.
- **A card is named by the card.** All 278 of them are `DONTFILL` in the item
  table -- the developer's placeholder -- and `{{ItemDisplay|DONTFILL}}` was
  reaching pages. The name is on the card's own row, keyed by the id with
  `Cards` taken off: `CardsZ27` is `Z27` is `Verminous Card`. 271 of the 273
  have a wiki page and 252 an image, so they draw.
- **A placeholder is not a name, in a heading either.** `RowStyle.name_of`
  already refused a name that was the key spelled back; it now refuses the
  project's own `placeholder_names()` for the same reason. Four rows were headed
  `DONTFILL`, which identifies 278 things while looking like a name -- worse
  than the id, which identifies one.
- **Money is drawn as money.** `{{Coindisplay|69}} (0)` where `69x Coins (0)`
  stood -- the wiki's own coin template, which the quest pages have always used
  for a coin reward. `{{DropTable/coin}}` is not it: that expands to a whole
  drop-table row and cannot sit inside a `{{patchnote}}` cell.
- **An internal name is never written.** It is an address rather than a fact:
  where it is the row's key the heading carries it, and where it is nested the
  same object carries the name a reader knows. `GrasslandaTown` under a heading
  that says Blunder Hills tells them nothing they can act on.
- **Nothing repeats the heading, at any depth.** A monster's `Details` carried
  its own `Name` under a heading that was already that name. Dropped by *value*
  rather than by field, because at that depth nothing declares which field the
  heading came from -- and a value equal to the heading says what the reader
  has just read whatever it is called.
- **`Meta.first_only`, and a monster's `damages` declares it.** The game writes
  the attack as a list of two: all 409 monsters have exactly two and the second
  is `1` on 398 of them. The wiki's own enemy infobox has always read the first
  as the attack and ignored the rest, so `Damages | 1) 2 · 2) 1` becomes
  `Damages | 2`. Cut in the presentation, never in the export.
- **`Meta.hide` is declared by the model that owns the field, and reaches
  wherever that model is held.** `Source` says which of its fields a changelog
  leaves out, and that answer binds on `SourceRepo`'s own rows and on the
  `sources` of an item alike -- `ItemSources` does not and must not restate it.
  `RowStyle` carries the style of whatever each field holds, built from the
  model's annotations.
- **A field left off a page is still counted -- for the readers the count was
  written for.** The terminal, the markdown and the app all print it, and the
  app says outright that the model left it out; the guarantee that a field
  cannot be left out *silently* holds there, and now covers a field hidden
  three levels inside a row rather than only a top-level one. **The wiki page
  does not print it**: a reader of a published patch note told "3 more
  field(s)" learns that three things exist which they are not being shown, and
  can do nothing with it.
- **No page carries JSON at any depth.** The fields of a row that arrived whole
  were opened once and no further, so a container inside one of them was written
  as `{"id": 0, "name": "Drawing", "order": 2, ...}` -- 33 lines across three
  pages, and where the last unformatted `1e-07` was hiding. A container is
  opened wherever it is found now.
- **Every number is written positionally.** `1e-07` is the drop chance of a
  thing that falls once in ten million, and a reader shown that is being shown
  the notation Python happened to print. `core.wiki.values.number` already
  existed for the wiki's own drop tables and gives the changelog's reason as its
  second: a reader comparing a page against the last should see a number that
  changed rather than a notation that did. Reused rather than written twice.
- **`AssetRepo` gets no wiki page.** A catalogue of the engine's packed files --
  paths, byte lengths, a preload flag -- is a true record of something a wiki
  reader did not come for, and what a patch does to the *art* is already
  reported by the assets comparison, matched on content rather than on length.
  3,014 of that patch's 9,268 field lines. It is exported as before and keeps
  its page in the app.
- **A row is drawn as the thing it names.** `{{ItemDisplay|Lucky Candle}}` and
  `{{MonsterDisplay|Ancientfish}}` on the heading, chosen by the namespace the
  repository declares its keys are in. Nothing is guessed -- 52 ids are in both
  of the game's namespaces and mean different things in each.
  **`Template:MonsterDisplay` has to exist on the wiki for the second of those
  to render**, and it did not when this was written; the maintainer is adding
  it. Measured first: of the 384 monsters the game defines, 185 have an
  `Idle.gif`, 123 a `Walking.gif` and 275 a page of their own -- so no image
  convention reaches half, and a raw `[[File:...]]` written from here would
  red-link two rows in three while inventing a presentation the wiki does not
  own.
- **Nothing the game left at nothing takes a line on a row that arrived or
  vanished whole.** Such a row has no comparison to make, so it says what it
  *is*: a null, an empty string, an empty container, a false flag and a **zero**
  all report the absence of a property rather than a fact about one. A new
  nametag was eight lines of `strength: 0`, `agility: 0`, `wisdom: 0` before its
  two real bonuses. A field that really moved to zero is a comparison -- `50 ->
  0` is the whole news of a nerf -- and goes down another path untouched.
- **The three item repositories that resolve their own names now draw their
  items too.** `names_from` answers two questions at once and overwrites
  `display_name` from the shipped table, which is wrong for `SpecificItemRepo`
  -- it is the answer to take where it and `ItemDetailRepo` disagree, on 280
  rows. So the fact a renderer wants is declared on its own as `keys_are`, and
  `Repository.key_namespace()` is what the style asks. `SpecificItemRepo`,
  `ItemDetailRepo` and `ItemSetRepo` say it; nothing they export moves.
- **The changelog can be uploaded, which it could not be.** `wiki-upload`
  walked `Tree.REPO` and nothing else, so a page `wiki-changes` wrote had no way
  to reach the wiki at all. `--tree changes` sends them, and `--only` now
  answers to any of the three names a page has -- the category it is filed under
  (`Item`), the file it is written as (`SpecificItemRepo`) and the page the wiki
  shows (`Items`) -- because refusing a name on the strength of our own filing
  convention is a refusal about nothing.
- **The hub page is written, once.** `Changelog/<version>` was generated by
  nobody, which `foundations.md` recorded as an open question. The live
  `Changelog/1.19` answers it: the whole page is `{{Patchnote/display|1.19}}`,
  and the template asks `Special:PrefixIndex` for the version's subpages itself.
  So it is one template call, written first so a `--limit` run still creates the
  index its pages hang under, and **created and never edited** -- its text does
  not depend on the build, so an edit could only undo somebody's improvement.
- **An upload asks twice, and the second time it knows the count.** `--upload`
  said the run was not a dry run; nothing then asked whether that was still true
  once the plan was on the screen. It now says what it is about to publish --
  *"This will upload the changes between 1.19 and 1.20a as 40 page(s) under
  Changelog/1.20a"* -- and waits. The pair is in the sentence because a
  changelog page is titled with the newer build alone and nothing in the tree
  could say what it was compared against; `wiki-changes` and `update` now record
  it beside the pages they write. A run with nothing attached to its input
  cannot answer, and an unanswered question about a public edit is a no.
- **A page this project did not write is still refused, unless a run says
  `--adopt`.** All six of `Changelog/1.19`'s pages predate the marker, so
  adopting them is a real thing somebody has to do once; the plan prints which
  pages it took over and the confirmation counts them separately, because taking
  over somebody's page is not the same act as editing our own.
- **A credential can live in a file, and the file is checked before it is
  opened.** TOML holding `username` and `password`, under the user's own config
  directory, found through `$IDLEON_WIKI_CREDENTIALS` or named with
  `--credentials`. The environment still wins per field, so nothing on a machine
  that has it set behaves differently. It is refused outright if it sits
  **inside a git working tree** -- `.gitignore` is the rule a person keeps, not
  the rule the next `git add -A` follows -- and, where the platform has mode
  bits, if it is readable by more than its owner. No message quotes a value,
  including a parse failure: an error naming the line it choked on would put a
  password in a traceback. There is still no argument that carries one.
- **`--api` is not typed at every invocation.** There is one wiki, all three
  commands that talk to one talk to it, and repeating the URL by hand is a
  chance to mistype it into a request that goes somewhere else. It is named once
  in `core/wiki/client.py`, beside the user agent that already says who we are;
  `$IDLEON_WIKI_API` and `--api` are how a run says otherwise. Deliberately
  **not** in the credentials file: which wiki a run talks to is worth printing,
  and that file is refused outright when it is kept somewhere unsafe -- which is
  no way to answer a question a read-only command has to ask.
- **The item page is the item page.** `ItemRepo` was excluded as an aggregator
  with no content of its own, which left `SourceRepo` as the only published copy
  of where an item comes from -- the carrier unpublished and the carried the
  page. `ItemRepo.sources` reaches all 1,971 of them, so it publishes and six
  stop: `SourceRepo`; `CardRepo` (`Items.cardData`, all 273 measured on the
  built rows, not the 273-of-312 the ordered view suggests); `CardDropChanceRepo`
  (`Items.dropChance`, all 228, and its own `displayName` is `DONTFILL` on every
  row); `EnemyTableRepo` (`EnemyRepo.drops`, 353 of 365, the twelve missing all
  having no display name -- seven `frogFiller` variants, two birch trees, a
  giant, and `GrasslandsBoss` and `Boss6` with 9 and 10 drops); `SlabItemSortRepo`;
  and `UsesRepo`, whose 1,810 entries are rows of ten repositories nine of which
  publish. The named tables a drop points at were never `EnemyTableRepo`'s: all
  37 of `DropTable1` .. `DropTable39` are `DropTableRepo`'s, which publishes.
- **`Item.slabOrder` is hidden**, on the third allowed reason. Inserting one item
  renumbers every item after it -- 1,514 of a patch's changed rows -- and without
  this the renumbering would move off the page that no longer exists onto the one
  every reader opens.
- **Two facts moved onto the item and two were measured not to be facts.**
  `kind` (Equip 1,188, Quest 1,015, Consumable 222, Item 36) and `craftCategory`
  (82 rows, ten labels) are true of an item and were published nowhere, so
  `BaseItem` carries them and `ItemDetailRepo` stops. The other two stay off:
  `ID` was already declared hidden -- how a row is addressed, not what an item is
  -- and `levelReqToCraft` is an overloaded column that is a craft level only on
  equipment, where `Items` already carries all 967. Elsewhere it is a constant
  per family: **2 on all 280 cards, 3 on all 54 stones, 5 on all 32 statues, 1
  on all 102 carry bags**, and the models that read it publish what it actually
  means -- a chest's slots, a skull's charge, a bag's level.
- **A talent tab carries its talents.** It carried their ids, so its page read
  `1) 0 · 2) 1 · 3) 8`. A tab is also the only place a talent is reachable
  from: the 33 tabs lay out 428 of `TalentRepo`'s 680, and of the 252 they leave
  out **221 have no name at all**; the 21 named ones are unplaced duplicates --
  `Spare Change` and `Beginners Luck` at three ids each, `Kapow!` at four -- whose
  names the placed ids carry. So `TalentRepo` stops publishing. The cost is the
  one the model's own docstring recorded when it held ids: 33 tabs lay out 495
  slots over 428 talents, so **67 slots repeat**, and a change to a talent on two
  tabs is now reported on both. The three text fields the tab newly exposes are
  classified in `bonus_fields.toml` rather than left for the sweep to refuse.
- **A list element is named by what it is, not by where it sits.** `Talents [0]`
  said nothing and buried `Castle Convene` at the bottom of its own entry; the
  element now takes its name from the held model's `Meta.title`, so it reads
  `Castle Convene → Detail → Bonus`. An element nothing names keeps its index,
  which is then the only handle it has. **The name is a heading**, so the field
  that supplied it is not written again underneath -- unless something was there
  before, because a value moving from one name to another is a rename and the
  heading carries only its second half.
- **Three fields the game says twice are hidden**, on a fourth reason: a fact
  the row already carries one level up. `TalentDetail.id` and `.name` are the
  talent's own -- `Detail → Name | Castle Convene` under a heading reading
  `Castle Convene` -- and an attack move's `name` is its talent's name shouted:
  measured on 1.20d, **all 92 differ only in the game's capitals**.
- **`ActiveTalentRepo` stops publishing**, carried by `Talent.active` and so by
  the tab. 92 of its 93; the 93rd is a move no talent has.
- **A wrapper holding one thing is written as the thing.** `Enemy.drops` holds
  a whole drop table whose own field is also `drops`, so a page said `Drops`,
  and then `Drops` again underneath with nothing in between. 3.0 unwrapped that
  case by hand -- `# Remove the Drop: Drop: [] iteration`, on a model with a
  single field holding a list. Stated here over the **lines** rather than the
  models, because by then the wrapper's other fields may have gone for reasons
  the model cannot see: `EnemyTable` has three and two of them name the row it
  is already filed under. The labels are joined, and one that repeats its
  parent is written once.
- **`Meta.lift`: a block that *is* the row is written on the row.** A monster's
  `details` and a talent's `detail` are those rows' own columns, carried in from
  the repository that holds them, and `Details` was a word this project put
  between the reader and every field under it. Declared per model rather than
  applied to every wrapper, because a wrapper's name is sometimes the news --
  `Grants` says which of an item's sources these are.
- **Seven more stop publishing, each measured.** `ItemSetRepo` (carried by
  `ItemRepo.itemSet`, all 420 -- it is keyed by the item, so every row of it is
  one item's set); `DetDropsRepo` (`ItemRepo.sources` has a Drop source for 773
  of its 826, and the monster's page carries the table it came from, so
  `Coins <- fm_rat 69` was on three pages); `CodeGrantRepo` (`ItemRepo.sources`
  carries 257 of 294 **and names the handler** -- `Killing a monster` against
  this page's every line reading `Quantity: 1`, its reference and call being
  hidden); `GameAttributeRepo` (the engine's save variables, whose rows print
  nothing -- of 254, 18 have a starting length, 10 a starting number, 8 a text,
  6 entries, 5 values); `MapSceneRepo` (`MapRepo` carries every field under the
  map's *name*, which is the difference between `43` and `The Royal Castle`, for
  165 of the 327 indices); `EtcBonusRepo` (a numbered lookup of bonus wordings
  other repositories point into); and `RandoListRepo`, whose changelog is
  dominated by `patch_notes` -- the developer's launcher announcement held as
  one underscore-joined string, so a diff of it is the whole announcement twice.
- **An item carries its set, not its set's name.** `Item.setName` was a string
  and lost the one thing a name does not say: how many items are in the set, and
  so whether a patch put another one there. It carries the `ItemSet` row and
  lifts it, so the item reads `Set name` and `Members` directly.
- **`ItemRepo` carries the specific item, so `SpecificItemRepo` stops
  publishing.** It was the second page about the same 2,461 items -- `Item` and
  `Items`, one letter apart in the wiki's index -- and what it held is on the
  item now: `Fudd Hat` reads its price, type, craft level, class, stats and
  upgrade slots *and* its sources, on one row, with the block lifted so no
  `Specific` heading stands in the way.
  **The annotation cannot name what the field holds, and that took three
  changes to say honestly.** It is one of twenty models chosen by `typeGen`, so
  the annotation can only be their root -- and pydantic then serialises by the
  declared type and drops every subclass field. Measured: a helmet embedded that
  way keeps seven keys of twenty-one. `SerializeAsAny` fixes the JSON, and the
  TypeScript then has to say the same thing or it ships a type narrower than the
  data:
  * an import can name a **symbol distinct from its file**, which is what
    `AnyBaseItemModel` out of `baseItemModel.ts` needs and what the machinery
    could not express -- it emitted `import { baseItemModel }`, the file's name
    as a symbol;
  * a `SerializeAsAny` field **declares** that union, so it exists wherever the
    field is written;
  * and the base's subclasses are collected for it, so `export --only ItemRepo`
    writes all twenty-two arms rather than referring to a type built by a
    repository that is not in the run.
- **A bonus grant is headed by what grants it.** `BonusGrant` is keyed by the
  row's key within its own repository, which is what makes a grant addressable
  and is not what a reader knows it by, so the page read `Grants [33]` and put
  `Chippy` underneath as a field. It declares `Meta.title = "name"` now and the
  element-naming rule reaches it: `Chippy -> Text | 2x Total Damage, and 2x
  Class EXP gain`, one line per grant.
- **A bonus is the section it heads.** The row was `total-damage` -- the stable
  id its page is addressed under, not what a player calls it -- and every bonus
  sat under one heading saying `Bonus`, which is a grouping of nothing.
  `Meta.title` names it `Total Damage` and `Meta.kind` makes it the section, so
  a patch note reads as fifteen headings a reader can scan. Grouping by `group`
  -- Combat, Alchemy -- was the other candidate and says less: a reader wants
  the bonus that moved, not the system it belongs to.
  **A row the section already names is not named twice.** Where a model's
  `Meta.kind` names the same field as its `Meta.title`, the heading has said it
  and the fields move up into the space the second copy was taking.
- **A grant says which `Green Mushroom` it is.** `+15% Accuracy` from
  `Green Mushroom` does not say whether that is the monster, the card, or a
  companion named after one, and the name alone is the same name in all three.
  `Meta.qualify` names the field that answers -- here the repository the row
  lives in -- and it is written beside the name rather than as a line of its
  own: `Chippy (Companion)`, `Fire Hardhat (Upgrade)`,
  `Anti-Rodent Power Move II (Armory Upgrade)`. The qualifier is a name, so it
  keeps its capitals and drops the `Repo` suffix that only our own class names
  carry, and it joins the heading, so neither half is written again underneath.
- **`column(late=True)`: a column a later build added is absent, not an error.**
  This is the one that mattered. `CompanionDB` is **eight columns in 1.19 and
  twelve in 1.20** -- the game added an upgraded copy, its cost and what it does
  -- and `Companion` declared `Meta.width = 12`. So 1.19 raised **170
  `RowWidthError`s, built nothing, and exported no file**, and the comparison
  read all 174 of 1.20's rows as arrivals: `173 added`, 1,916 lines, nearly half
  the patch, published as the game's news when it was this project's model
  failing to read the older build.
  *lost* a column is still the fault `RowWidthError` exists to catch. `late`
  also defaults the field, so "may be absent from the row" and "may be absent
  from the model" are said once. `Companion` declares no `width` at all now: a
  hard number has to be edited every time the game widens the row, and the last
  time it was widened it was edited to the wider row and stopped reading every
  older build.
  * `CompanionRepo` is **4 added and 169 changed**, not 173 added. Four
    companions arrived; the other 169 gained the upgrade tier, and King Doot's
    `x1` moved from -53 to -66.
  * its page falls from **1,916 lines to 913**;
  * `BonusRepo` falls from 15 changed to **6**, and its page from 129 lines to
    51 -- the phantom grants were downstream of the same bug. `Total Damage`
    gained three things, not seven: Chippy, Ancient Golem, Frog and Valenslime
    were all in 1.19;
  * the patch as a whole is **24 pages and 3,036 lines**, and its arrivals fall
    from 924 to **755**.
- **9999 is not a price, and a description repeated back is not a second
  bonus.** The game keeps `CompanionDB` a fixed width by writing an upgrade for
  every row whether or not it sells one: `upgradeCost` is `9999` on **87 of the
  169**, and every one of those 87 also carries its own description in the
  upgrade's description column -- **not one row has the sentinel and a
  description of its own**, which is what says the two are one sentinel rather
  than a coincidence. All four upgrade columns go together, because the other
  two are a tournament power and a bonus for a copy the game does not sell, and
  keeping them left 87 rows reported as changed for a `+` that does not exist.
  Read as `None`, so 82 companions changed rather than 169 and the page falls
  from 913 lines to **491**.
- **A companion is filed under the banner it is pulled from.** `CompanionPoolRepo`
  already names them from `overrides/names/companion_groups.toml` -- Legacy,
  Fallen Spirits, Shallow Waters, Exclusive Pets, Spectacular Pets, which is
  what `{{CompanionTable|group=...}}` on the wiki is already called by -- and
  the name was reachable only by joining to that repository, which
  `data_pages` did by hand. `Companion` carries `group` and declares
  `Meta.kind`, so the page sections by banner and the hand-join is gone.
- **A row the page reports by nothing is counted by nothing.** A page's
  `changed` was the differ's raw count, taken before any hiding, so `Item` said
  **1,520 changed over a page listing four** -- the other 1,516 being the slab
  position it hides, a number a reader cannot reconcile with what is in front of
  them. It counts a changed row where the page either lists it or has a collapse
  note standing in for it, which is what the note's own count was already for.
  `Item` reads **28**; the patch's changed total falls from 3,400 to **1,894**.
- **The game's own empty is not a value.** A text column the game has nothing
  to put in holds `_`, its space, and `Special type | _` was written on every
  enemy that has no special type. It counts as nothing on a one-sided row for
  the same reason a zero does.
- **A position is a number, not an index.** `Elements [40]` reads as code;
  `Elements 41` reads as a patch note. Counted from one, which is the rule the
  numbered scalar lists already go by -- `[0]` is an array index and a reader
  counting a list starts at the first.
- **A page does not comment on what it will not show.** A collapse note --
  `19 rows changed only in Members. It rose by 3.` -- stands in for rows the
  page does not list, so on a page it is a remark about something a reader
  cannot see. Same rule as `RowLine.hidden`, and like it the note still reaches
  the terminal, the markdown and the app, where those rows are shown.
- **A container is a heading, not a path.** A row that *arrived* wrote its
  nested fields under the field holding them and a row that *changed* wrote
  them as `Castle Convene -> Active -> Cooldown`, so the same data read two
  ways depending on which side of the patch it fell. The changed side takes
  the arrived side's shape: `Castle Convene`, then `Active`, then the stats.
  `_inside` and `_elements` build the children and the field that holds them
  becomes the line they sit under, which also gives the collapse and the lift
  one shape to work on instead of two.
- **A card is compared as a card, under the set it belongs to.**
  `CardItem.cardData` is hidden so the same row is not reported twice -- once
  under the card's own name and once under the item that is a card of it -- and
  `Card` declares `Meta.kind = "category"`, so the page reads `Bosses` rather
  than `Card`. **The game does not write the set on the card**: only the card's
  position in `CardStuff`'s outer array says which set it is in, and the
  thirteen names are a person's, already written in
  `overrides/tables/item_tables.toml`, where the category also feeds the
  card's own `category` field.
  **A repository's declared model is not always the model of its rows**:
  `SpecificItemRepo` says `Repository[BaseItem]` and builds one of twenty
  subclasses per row, so a style read off the root knew five fields of a
  helmet's eighteen -- and silently dropped whatever those twenty declared.
  `CardItem.Meta.hide` naming `card_data` would have done nothing at all,
  because the root has no such field for the name to match. A style is now
  built over the root **and everything that inherits it**, which is the same
  fault the TypeScript union had one layer down, and it gives a helmet's stats
  their labels as well.
- **Two faults the first real upload found**, both of which had to be fixed
  mid-run:
  * **A byte order mark is not part of the first key.** Every Windows editor
    writes one, and so does `Set-Content -Encoding utf8`; read as plain UTF-8 it
    survives as an invisible character glued to `username`, and a credentials
    file correct in every visible way is refused as unparseable. Read as
    `utf-8-sig`.
  * **A dropped connection is the wiki refusing.** The client raised `OSError`
    straight past the `except WikiError` that exists to keep a half-finished
    upload's record, so an edit that timed out left six pages on the wiki, no
    manifest, and nothing saying which six. A network failure is now a
    `WikiError`, and a **write gets 120 seconds against a read's 30** -- a read
    asks for one page and a write hands one over, and `Changelog/1.20/Companion`
    is 78,511 characters, which is exactly where it stopped.
- **`wiki-changes --rebuild`, and the reason it had to exist.** A re-derivation
  is cached against the format and renderer versions, and **both are assigned at
  merge** -- so every re-derivation taken on a branch that has changed a model
  is served from a cache built before that change, silently, with a line saying
  it read the cache. That is how 25 pages of `Changelog/1.20` went onto the wiki
  carrying the data this task had already fixed, the companion page among them
  reporting the 173 arrivals it had shown were 4. The flag ignores the cache on
  **both** sides, because one side rebuilt against one served is the
  unlike-for-unlike comparison re-derivation exists to end.
- **An empty side is a space, not nothing.** `{{patchnote|Bonus||+0.1 sec|3}}`
  runs two pipes together and reads as a *missing* parameter rather than an
  empty one. The absent side already wrote a space; a side the game itself left
  blank now does too, and no page has `||` on it.
- **A named element keeps its own line.** The collapse was folding `Detonation`
  into `Detonation -> Bonus`. A wrapper is in the reader's way and a name is
  what they navigate by -- and it is where a renderer that can draw the thing
  puts the picture -- so only a wrapper collapses.
- **An ingredient says itself, the way a drop does.** `Component` already
  rendered losslessly and was never asked, so a bubble's requirements came out
  as `Quantity 10000` and `Kind Item` with the item itself eaten as the row's
  key. It joins `SAID`: `10000x {{ItemDisplay|Bubble N Chains}}`, one line, with
  the item drawn. Only an item is drawn -- `Liquid 4` is an index into a table
  of its own and the wiki files no page under that number.
- **A bubble is filed under its cauldron and a card loses its monster.**
  `Bubble.Meta.kind = "cauldron"` sections the page by `Power Cauldron`, which
  also stops `Cauldron` being written on every row. `Card.monster` is hidden: a
  card's name **is** the monster's name with " Card" after it, so the heading
  has said it already, in a word a reader knows rather than `fm_rat`.
- **The item page no longer changelogs its sources.** Where an item comes from
  is a table about the *sources*: one item's line moves whenever any monster,
  shop or handler that gives it moves.
- **A card's two unnamed columns are named, by the wiki's own answer.** They
  were `x1` and `x2` because nothing in the bundle reads them by a name, and the
  model's docstring said so and invited a rename. `Template:InfoCard` takes
  exactly two numbers per card, `reqtier` and `bonus`, and derives everything
  else from them -- and `Green Mushroom Card` publishes `bonus=12`,
  `reqtier=5.0` against that row's `12` and `5`. So `x2` is `bonus` and `x1` is
  `tier_requirement`.
  **The seven tiers are `bonus` times one to seven**, which the wiki's template
  hardcodes beside the bare value, so a card's whole bonus table is that one
  number and a patch note printing all seven would report one change seven
  times.
- **Three more stop publishing, all of them addresses rather than facts.**
  `MapRepo`, whose every field is one: `The Royal Castle` arriving says `Id 43`,
  `Portal requirements 1) 0` and a transition `To map 2` -- the map's index, the
  numbers the game checks before opening a portal, and where a door goes by
  *number*. `MapPortalsRepo`, which is two of those fields again keyed by the
  index instead of the name. And `CompanionPoolRepo`, whose members are
  positions in `CompanionDB`, so inserting one companion rewrites every pool
  after it -- and which banner a companion is pulled from is on the companion
  now, in a word, with its odds beside it.
- **A bubble's curve is one field, not three.** `x1`, `x2` and a `scaling`
  naming the game's own function are one fact, and `Scaling` -- the model the
  talents already held -- moves out of `talent_detail.py` into
  `models/common/scaling.py` so anything can hold it. `BubbleRepo` assembles it,
  because three columns are not a field.
  **The coefficients are not named, and are not meant to be.** `x1=2, x2=50,
  decayMulti` is *a multiplier approaching 3x, half of it at level 50* while
  `x1=23.5, x2=1.5, bigBase` is *23.5 base, plus 1.5 per level* -- `x2` is a
  rate under one function and an interval under another. `Alchemy/Power_Cauldron`
  calls `{{Bubble}}` with `|x1=1 |x2=0 |func=addDECAY` for *Roid Ragin*, so the
  wiki keeps them together and unnamed too, and `formula.describe` already reads
  208 of the 232 curves into English. This is the opposite answer to the card's
  two columns above, on the same test: the wiki names those and does not name
  these.
  **Bubbles are filed under their cauldron.** `Meta.kind = "cauldron"`, so the
  page reads as the alchemy screen does and the field stops being written on
  every row.
- **A growth curve is one sentence.** A talent's and a bubble's `Scaling` read
  as three lines that say nothing apart -- `Func decay`, `X1 60`, `X2 100` --
  and the three are one fact. `Scaling` joins `Drop` and `Component` in `SAID`,
  and `models.formula` supplies the reading it already had: *approaches 60,
  half of it at level 100 (decay)*, *5, plus 1 every 20 levels (intervalAdd)*,
  *multiplier approaching 7x, half of it at level 300 (decayMulti)*.
  **The function stays beside the reading**, so the line is still traceable to
  the row the game shipped. A curve `formula` has no branch for -- 24 of the
  232 bubbles -- is written as `addDECAY(1, 0)` instead: a name and its two
  arguments is a reference a reader can look up, and a sentence invented for a
  function nobody has read would not be. Written through `values.number`, not
  `Scaling.render`, which writes `1.0` where the game wrote `1`.
- **A lifted block is written at the row's own level.** `_inside` raised one
  one level down and the row path emptied the label instead, so an item whose
  set changed was headed by a blank `{{patchnote/bold||1}}` with its fields a
  level too deep.
- **An item does not say its own name twice.** `display_name` and
  `internal_name` are the only two of `BaseItem`'s seven fields that `Item`
  also has, and `Item` lifts the specific block onto the row -- so a renamed
  ring said `Display name | Bronze Div Ring | Silver Div Ring` and then said it
  again, under a heading that was already the name. Hidden on `BaseItem`,
  because the model that owns a field is the one that declares.
- **A very large or very small number is written as a power of ten.** The
  game's own source says `2e33` for the Ancientfish's health; parsed to a double
  and printed as an integer that is `1999999999999999891150461974085632`, which
  is 34 digits of precision the game never gave. Past `2**53` a double cannot
  hold every digit, so `values.reading` writes `2x10^33` there -- **125 of the
  export's 169,796 numbers**, all monster health, sell prices and the costs of
  upgrades, meals and bribes. And below a millionth, where a positional number
  is leading zeros a reader counts: **991 numbers, every one a drop chance**,
  down to `1e-9`.
  **`values.number` is unchanged and still writes an entity page.** Its stated
  reason holds there and not here: the wiki's templates do arithmetic on a drop
  chance, and there is a previous version of that page to compare against. A
  changelog line is neither -- it *is* the comparison, with both sides on the
  line. `{{Coindisplay}}`'s argument stays positional for the same reason, while
  the sentence beside it reads.
- **An NPC's placement stops being a patch note.** `derived_maps` is worked out
  here from the game's data and `NpcPlace.evidence` records what the working
  rested on, so `Bort` gaining `Blunder Hills` with `Evidence: actor` reported
  this project's inference as the game's news. Still exported, and its
  disagreement with `head.location` is still the finding it was written to be.
- **A build is always read at the current format.** The format version already
  answers exactly this question -- *did the shape of what the pipeline puts out
  change* -- and a worker bumps it in the fragment for the change that moved it.
  What was missing was anything asking.
  **re-extracts rather than refusing** when that is not the current one --
  announced in the block a fallback is announced in, before it starts.
  `NotExtracted` now means only that nothing archived can rebuild them. A
  directory recording no version is unknown rather than current, the same way an
  unstamped re-derivation is.
- **A page with nothing on it is not a page.** A repository whose every changed
  row moved only in fields it hides was still given a heading and two empty
  columns. `NpcRepo` between 1.20 and 1.20d is the case that showed it: two
  NPCs whose derived placement moved, hidden because it is ours rather than the
  game's, leaving nothing at all. Asked the way a renderer asks it -- a row that
  arrived or vanished is written whatever it holds, a row that only changed is
  written when it has something left to say -- and a repository that arrived or
  vanished whole keeps its page on that same reasoning. 1.20 -> 1.20d went from
  7 pages to 6.
**756 of 783 files byte-identical**, and the 27 that differ are exactly the two
models this task was asked to change and the TypeScript they generate --
`SpecificItemRepo` and `TalentTreeRepo`'s data, plus `talentTreeModel.ts` and
the twenty item models that inherit `BaseItem`. Nothing else in the export
moved.
**The changelog cannot show the two model changes until the format number is
assigned.** A changelog compares archived artefacts, and a re-derivation is
cached against the format version it was written at; both captures' caches say
13, which is what this checkout still reports. The pages read talent ids and an
item's old field list until the merge assigns 14 and the pair re-derives. The
export comparison above is the measurement that does not depend on it.
**Two of the brief's three faults were already gone.** The parent row that
printed its own children's JSON was fixed by commit `6ade7db`; re-rendered
today, a container line carries no value and no page in either pair holds an
ellipsis. The engine symbols in `Reference` were fixed at the source by task A80
-- they still appear on a page because the changelog compares *archived*
artefacts and every capture predates the format 13 bump, so they clear on the
next capture rather than needing anything here.

## 4.60.0 — 2026-09-04

**Format version 12 → 13.** The shape of the exported data changed, so a comparison spanning this release reports our own models as the game's until the older capture is re-derived.

- Every source now says how it was named. `SourceNamedBy` is recorded on all
  6,276 of them, so an empty `name` can be read: 458 are sources that never
  needed one -- the anvil is the anvil -- and 238 are gaps nothing in the game
  fills. Sources with no name at all: 5,749 -> 696.
- A drop names the monster it comes from. `Drop: w7b9` is now
  `Drop: Ancientfish`, from the game's own `MonsterDefinitions`, on 4,050 of the
  4,125 drop rows. The 75 that remain are five drop *tables* the game defines no
  monster for, kept and admitted rather than filled in.
- No exported source quotes the engine, and 234 of the 319 that used to say
  `Code: scripts.ActorEvents_1._event_KILL` now say what the handler is:
  `Code: Killing a monster`, `Code: Dungeons`, `Code: Trapping`. Eighteen
  handlers are classified by hand in `overrides/names/code_grants.toml` and
  sixteen more rows are derived, because a handler compiled into a *map's*
  behaviour is a map the game already names. **82 of the 104 items whose only
  source is code now have an answer instead of a category.**
- A vendor names the map it stands on and a task shop names its world, both from
  tables the game ships. 149 and 42 rows that read as bare indices before.
- 499 sources removed as repeats, none as a judgement. 481 were byte-identical
  copies produced by the game's own tables listing a row twice; the rest were
  references that said the item's own name back to a reader standing on its page.
  Every row that differed in chance or quantity was kept.

## 4.59.0 — 2026-09-04

- **A changelog page compares like for like.** 46 of the 51 captures were
  written at format 3 and 5 at format 12, and `wiki-changes` compared them as
  recorded -- so a field one of our own models gained reached a published page
  looking exactly like the game changing it. On 1.19b to 1.20 that was **9,243
  of 29,895 field lines** and **29 whole pages of repositories that never
  changed**. It re-derives both captures whenever the format versions differ,
  and says so; `--at-the-time` opts out.
- **No value on a page is cut.** `VALUE_LIMIT` is threaded through the eight
  helpers as a parameter instead of read from the module, and `wiki-changes`
  asks for whole values. **57 ellipses on 11 pages** are gone. The app and the
  terminal keep the limit, and their changelog is byte-identical -- measured
  over 76 files and 5,190 lines of report, where only the timestamp differs.
- **No value on a page is JSON.** A container one side has and the other has not
  now opens into its fields, and a whole list into its elements, so a new
  monster's drops read as drops rather than as
  `{"item": "Coral5", "chance": 2e-09, "quantity": 1, "kind": "Item", "q…`.
- **Nothing on a page is markdown.** A page note is prose on a wiki, and the
  emphasis a terminal wants is four visible asterisks there.
- **Changed rows are grouped by the kind of thing they are**, which the model
  declares as `Meta.kind` -- one field name, the way `Meta.title` already
  declares which field names a row. Declared on three models; every other
  repository holds one sort of thing and keeps its single heading. All nine of
  the reference's `SpecificItemRepo` headings come back from our `type` field.
- **A page's published name is derived rather than filed.**
  `_changes/<Category>/<Repo>.txt` is where the file goes; `Changelog/<version>/<Name>`
  is what the wiki calls it, split on the class name's capitals, with
  `SpecificItemRepo -> Items` kept as the one override the reference carries.
- **Which repositories publish is a list a person keeps**, in
  `overrides/layout/changelog_pages.toml`, with the evidence per entry. Eleven
  of 177 are excluded: `ItemRepo`, whose six fields are four joins and two
  names and which reads no section of its own; seven carried whole by another
  repository's row with nothing left over; and three whose every name a larger
  publishing repository has. A name in the file that no repository has is
  refused, so a rename cannot start a page publishing again in silence.
- **`wiki.settle` counts the class `wiki-diff` refuses to classify.** A value
  that differs between two builds we hold was moved by the game; one that is the
  same in all 51 has no evidence either way, and is reported as that rather than
  as ours. Of 1,606 unclassified parameter lines, **440 are proven the game's
  and 1,166 never moved** -- against a previous reading of "the game, in every
  case looked at".
**782 files identical on both sides**, because `Meta.kind` is class
configuration rather than a field. `renderer` false: nothing under `core/logic/`
is touched.
- **One tree per kind of page.** The wikitext export is
  `wikitext/repo/` and `wikitext/changes/` rather than nine repository
  directories beside `_changes/`. `_omitted.json` and `_uploaded.json` are
  records about the export rather than pages, and stay at the top of
  `wikitext/`.
- **The uploader is told which tree it walks.** `wiki.trees` holds the
  `wikitext` name, the `Tree` enum and `title_of`, and the tree decides the
  title -- an entity page is its own title, a changelog page is
  `Changelog/<version>/<Name>`. **The underscore rule is deleted**, not kept as
  a second guard: it could only say what a directory was not, and a repository
  whose name began with an underscore would have stopped publishing with
  nothing reporting it.
- **`logic/` is not created.** Nothing writes it, and a directory that always
  exists and is always empty claims something does. `Tree` has no `LOGIC`
  member for the same reason.
- **A repository whose rows never pair no longer passes by saying nothing.**
  When no row pairs, no field is compared, so nothing reaches `changed` and
  nothing reaches `gone` -- and a repository nobody can compare looked exactly
  like a repository with nothing wrong. `BubbleRepo` (244 rows against the
  fork's 6) and `TalentTreeRepo` (46 against 35) were both in that state.
- **`unpaired` is a third kind of declared difference**, keyed by repository
  because there is no field to name, declared and going stale like the other
  two. The complaint carries both row counts: "the rows do not pair" without
  them says nothing anybody can act on.
- **`Verdict` carries `ours_rows` and `theirs_rows`**, both defaulting to the
  number paired, so every existing caller means what it meant.
- **The guard is not weaker.** A field that keeps its name and changes what it
  holds still fails undeclared -- the `BuildingRepo.bonus` case -- and a field
  renamed with its values intact still needs no entry, which is the case that
  had to stay free because naming an unnamed column is what this project does.
  Both are now held by a test rather than by inspection.

## 4.58.0 — 2026-09-04

**Format version 11 → 12.** The shape of the exported data changed, so a comparison spanning this release reports our own models as the game's until the older capture is re-derived.

- `resources.mbs` is read through the type declarations the bundle ships, and
  the reader that scanned it for plain text is gone. One reader, one pass:
  `extract/resources.py` and `extract/resource_pass.py` are retired and
  `mbs_pass` writes `_resources.json` beside the maps, which already holds the
  declarations.
- **Two monsters were shipping under each other's names.** `sprite-2-214` is a
  pirate captain in a skull hat and went out as Boomy Mine; `sprite-2-215` is a
  spiky mine and went out as Dreadnaught Captain. `sprite-54-43` is a smelter
  and went out as `BossDoor3`.
- A sheet is now tied to its animation by the animation's **own id**, which is
  the number in the filename, rather than by counting. Counting was wrong on
  **75 of the 534** sheets it vouched for, measured against the size each
  animation records for its own picture.
- That size is the check the id rule rests on: the record says how big its
  sheet is, and on 1.20d it is the shipped PNG's own size for **855 of 855**.
  `Resource.aligned` is gone and a test stands in its place -- nothing counts,
  so nothing can lose count.
- **140 of 691 records were named wrongly**, mostly with the record's own id
  read back as text: `' '`, `'!'`, `'$'`, incrementing with the id. 22 of them
  reach the export -- 14 sounds (`'k'` was `GrassMaps`), 8 actor types.
- A sprite sheet is named before the sprite it belongs to. The actor type has
  one name for all of its files, so asking it first calls all 238 of sprite 2's
  pictures `Monster` and leaves the sprite export nothing to cut.
- `overrides/sprites/sprite_sheets.toml` is empty. The declared ids reproduce
  **57 of its 60** hand-worked bindings and all 35 hand-measured frame counts;
  the 3 they contradict are exactly the entries whose note says the picture
  could not be measured. The loader and its two refusals stay for a build that
  breaks the rule.
- One `sprite_grids.toml` entry moved to the monster it was always measured on:
  7x6 was counted off `sprite-2-215`, which is `w7b2` and has 40 frames, not
  `w7b12` and its 29.
- **416 export rows change and none is added or removed**: 159 display names,
  334 frame counts, 19 naming routes. Named assets 5,258 -> 5,275 of 18,390.
- The corrected pictures were looked at rather than assumed, and the one new
  sheet that is blank -- a 125x104 `MotherlodeFISH` -- is audited suspect and
  withheld rather than written.
- **The game does ship the sprite grid**, which `sprites/grid.py` said it did
  not: every animation declares `across` and `down` and they reproduce all 76
  grids counted by hand. Reading them would retire the detector, the audit and
  the override file together, so the claim is corrected and the work is not
  done here.
- **The talents go to Cargo in two tables, because a talent and its
  arrangement are two things.** `Talents` is one row per talent, **keyed by id
  and not by name** -- 680 rows carry 390 distinct names and one talent appears
  on as many as four tabs, so a name key would lose rows and join the wrong
  ones. `TalentTabs` is the arrangement: **485 slots**, 28 class tabs of 15 and
  5 special tabs of 13, holding 379 distinct talents.
- **Every number on every class page was checked against the data first:
  1,569 agree and 3 differ**, across the nine parameters the wiki types by
  hand. All three are the wiki being stale rather than the data being wrong --
  `Gilded Sword` has three rows and only one is on a tab, and `Charge Syphon`
  has no twin at all, so the page's `100 / 10` is the game's `4000 / 1000` from
  an older build.
- **`{` is *(Table 1)* and `}` is *(Table 2)*.** Across every class page the
  brace a description carries and the marker the wiki writes agree **342 of
  347**, and the five are one talent name reused by rows on no tab. **This is
  the opposite of what a brace means in a companion's text**, where the number
  is already written and the brace stands for a plus, so the two are converted
  by different code and neither guesses.
- **The pipe is the game's line break and cannot survive a template call**,
  where it would start a new parameter and take the rest of the sentence with
  it. It becomes `<br/>` in the data page, which is the same place the game's
  underscores are taken out.
- **A whole tab could be one query, and that was tried and dropped.** **90 of
  the 347 talent calls carry a note** and five carry a `max` -- a quarter of
  them -- and a one-query tab has nowhere to put any of it. `TalentFromStore`
  is one call per talent instead: every number comes from the store and
  everything hand-written is passed through, so a migration cannot silently
  delete a quarter of what people wrote.
- **Six talent names were spelled wrong, and a wrong name is a missing
  picture.** `TitleText` is `string.capwords`, which uppercases every word: the
  game's `FIST_OF_RAGE` became `Fist Of Rage` where the wiki writes `Fist of
  Rage`. `Template:Talent` builds `[[File:<name>.png]]` and MediaWiki forces
  only the *first* letter, so the two are different files. Measured against the
  live class pages, **347 of 353 were already right and exactly six were not** --
  four small words, one acronym, one letter after an apostrophe. They are
  spelled in `overrides/tables/talent_names.toml`, and the field stopped being
  `TitleText`, which would have re-derived every correction away.
- **The wiki spells one of them both ways, and only one image exists.**
  `Barbarian` writes `STR Summore` and `Squire` writes `Str Summore`; only
  `File:STR Summore.png` is uploaded, so **the Squire page has a broken talent
  icon today**. Publishing one spelling fixes it rather than choosing between
  two right answers.
- **`source` is not unused after all.** Nothing on the class pages sets it, and
  **all 43 special talents do** -- that page also sets `max` on all 43. Counted
  over both kinds of page the hand-written matter is `note` on 96, `max` on 46
  and `source` on 43, which is what `TalentNotes` declares. `parentTab`, on 41,
  is not stored at all: it names the tab a borrowed talent came from, which the
  two-call arrangement already says.
- **`TalentTable` renders a whole tab from one line**, and the notes survive
  because they are a **second table nothing generated writes**. Cargo's `join
  on` is an inner join, so joining the notes into the tab query would silently
  drop the **389 of 485 slots** that have none; the row template looks each one
  up instead.
- **The talents and their arrangement are two data pages, not one.**
  `Module:Talent/data.json` is 680 talents and `Module:TalentTab/data.json` is
  485 slots, on the maintainer's call and for the reason the tables are two: a
  build that only moves a talent between tabs leaves the talents untouched.
- **Whether one page could hold them was measured rather than guessed.** The
  wiki's own limit report for `Data:Companions` -- 93 stores in one parse --
  reads **6,273 of a million visited nodes, 12,646 of 2 MB of template
  arguments, and expensive-function count 1 of 100**. `#cargo_store` is not an
  expensive parser function, which is what would otherwise have capped a page at
  a hundred rows. At 1,165 stores the worst ratio is about **7.5%**, so one page
  would have worked and two is a choice about what changes together.
- **96 notes, 46 caps and 43 sources were lifted off the live pages** into
  `{{TalentNote}}` calls rather than retyped -- 133 calls over 132 talents.
  **`source` is not unused after all**: no class talent has one and **all 43
  special talents do**, which a sweep of the class pages alone had missed.
- **One talent needs two notes and the table says so.** `Happy Dude` is
  explained one way on `Beginner` and another on `Journeyman`, so `TalentNotes`
  carries an optional `Page`: a row naming a page wins there and the general row
  is used everywhere else. The maintainer's own field list had `Page` in it and
  this branch had dropped it.
- **Both tables carry a `NameKey`, written here rather than derived on the
  wiki.** An apostrophe cannot reach a Cargo `WHERE`: backslash escapes are
  stripped before the SQL is built, and two apostrophes are italic markup,
  which eats the opening quote as well. Deriving it in wikitext was tried and
  is fragile -- a value reaching a template may arrive as the character or as
  `&#39;`, so the same strip has two spellings to catch. **18 talent names
  carry an apostrophe and no companion name does**, but the two lists are the
  same author writing about the same game, so companions get the key too rather
  than wait to discover the first one as a broken page. 390 talent names and 93
  companion names, no collisions either side.
- **The notes tables display what they hold.** `Data:Talent notes` and
  `Data:Companion notes` render a sortable table as well as storing, so an
  editor can see the 133 entries that already exist instead of reading template
  calls. Checked before publishing: **no value would break a table cell** --
  six notes span several lines and one embeds a table of its own, and none
  begins a line with a pipe.
- **Two presentation choices moved out of the row template and into the
  editors' table.** The World 7 embargo image on nine companions and the colour
  on the exclusives were the wiki's decisions, not the game's -- the game gives
  those companions no rarity band at all -- and they were hard-coded against a
  group name. They are `CompanionNotes` rows now, so lifting the embargo is an
  edit to a data page rather than to a template.
- **`docs/publishing-to-the-wiki.md` records the shape and the traps.** Six
  pages per subject -- a data page the bot writes, a module and a store template
  that put it into Cargo, a data page that fires them, and a notes table only
  editors write -- and the wiki constraints that are documented nowhere a reader
  would look: that an apostrophe cannot reach a Cargo query by any escape, that
  `LENGTH()` is refused, that `join on` is an inner join, that a parser function
  strips the whitespace a heading needs, that a declaration does not build a
  table, and that `#cargo_store` is not an expensive parser function so size is
  not the limit anybody expects it to be. **Each cost a round of debugging**,
  and `action=parse` -- which renders without saving -- is written down as the
  way to find the next one before a page does.
- **The upload path is narrowed to the data pages, and the narrowing is
  enforced rather than remembered.** The bot will eventually send
  `Module:X/data.json` and nothing else: the module, the store template, the
  display templates and the notes page are written once by a person and then
  belong to whoever maintains the wiki. `data_pages.only_data` **refuses** a
  page that is not a `Module:*/data.json` under the `json` model, stopping the
  run rather than skipping it -- a page reaching that list is a change somebody
  made on purpose, and dropping it quietly would hide the decision. Today's
  three pages already satisfy it; the guard is for the fourth.
- **A Cargo query's result is a strip marker rather than text**, which is two
  more traps written down. `{{#if:}}` can test it; `{{#ifeq:}}` against the
  value it plainly holds returns false, and inside `[[File:...]]` the link
  never forms and the markup renders as literal text. A value has to be handed
  to a template with `format=template`, which delivers it as an ordinary
  parameter. And every single-value query needs `more results text=`, or the
  value arrives with a **More...** link stuck to it -- which is what put
  `[[File:World 7 Embargo.gif` on the page as text.
- **Extractable is not publishable, and the difference is the maintainer's to
  draw.** Asked for twelve companion pictures, this branch cut those and then
  offered eighteen more it had found -- which are **withheld from the wiki
  while sitting in the game files**, perfectly cuttable. The embargo is the
  wiki's, not the game's. **19 of 93 companions** are held behind the embargo
  image, each an `image` row in `CompanionNotes` so lifting one is deleting a
  line rather than editing a template. Written into
  `docs/publishing-to-the-wiki.md` because it is the one mistake here a null
  edit cannot undo: an uploaded image needs a sysop to remove.
- **A row that exists with an empty field is not the same as no row.** A
  single-value lookup that matches such a row returns something `{{#if:}}`
  treats as present, so the label renders with nothing after it -- the
  companions holding an `image` row and no source printed a bare **Source :**.
  Every lookup now carries `AND <Field> LIKE '_%'`, which is true only for a
  non-empty value; `<Field>!=''` is italic markup and `LENGTH()` is refused.
- **Documentation carries the rule, not the story of finding it.** `docs/` and
  the wiki pages' own documentation are rewritten to state constraints and
  instructions, with measurements kept and the process around them dropped.
- **`{{#switch:}}` fails against a query result too**, which is why a colour
  override did nothing: the row switched on the stored colour name and always
  fell to its default. A query result does work inside an HTML attribute, so
  `CompanionNotes` stores `ColourValue`, a CSS value worked out by the note
  template from a plain parameter, and the row uses it as it stands. Same
  shape as `NameKey`: compute the awkward form where it is easy, use it
  verbatim where it is not.
- **A companion's tournament power is two of the columns nothing read.**
  `_customBlock_Stuff2("PetTournyPOW", row, upgraded)` reads `CompanionDB`
  column **7** for a companion and column **9** when its second argument is 1 --
  and that argument comes from a field of the owned pet's own record, which is
  the upgraded copy sold in Pet Mart+. **93 of 93 companions have a higher
  upgraded power**, and power falls with the rarity band: King Doot 165, Rift
  Slug 125, Dedotated Ram 120, Slime 50. Both are published and the table shows
  them. **Column 8 remains unnamed** and stays on the developer question list.
- **Column 8 is the Pet Mart+ upgrade price, named from the game rather than
  the code.** Nothing in the bundle reads it by index, so it stayed a question
  until the maintainer read five prices off the shop: Pufferblob 3500,
  Dedotated Ram 2100, Molti 1400, Bloque 700, Santa Snake 450 -- **5 of 5
  match exactly**. The field is `upgrade_cost` rather than a currency name: it
  was reported as both green gems and Pet Crystals, and the number is the same
  either way. **A sentinel is not a price**: seven rows carry 9999 and are
  Glunko Supreme and the six Champion tiers, none of which the shop sells, so
  they publish no cost. 86 of 93 have one, 450 to 7,200 gems.
- **Nothing in the game says which `+` versions are released.** The game holds
  an upgraded copy, an upgraded power and a price for **all 93**, and no shipped
  list separates the released from the rest: the two sets' costs overlap
  exactly -- 1000, 1200, 1400, 1750, 2100, 2700, 3000, 3500 and 4500 each
  appear in both -- and a sweep of every extracted section found none that
  selects them. `PetUpg` is Breeding's, not companions'.
- **So the released set is `hasUpgrade` in `CompanionNotes`**, 19 rows the
  maintainer supplied. A companion without one shows no upgraded bonus, no
  upgraded power and a dash for its cost. **The upgraded bonus is also hidden
  when it is word for word the current one**, which is how a companion whose
  upgrade adds only tournament power reads -- 8 of 93 are written that way.
- **The talent table draws its own icon grid.** `Template:TalentPageTable` takes
  thirteen positional parameters and a Cargo result cannot be passed as
  parameters, so `TalentTable/icon` emits the same grid from the stored tab --
  five to a row, driven by `Position`, so a tab of any length lays out the same
  way. It sits **above** the two-column container rather than inside it, so the
  talents below still flow in two columns; a `bare=y` call draws none, because
  its output goes inside the page's own container, and such a page adds one with
  `iconsonly=y`. The hand-written template's thirteen slots fit a special tab and not a
  class tab's fifteen.
- **A seventh talent name was spelled wrong**, found by case-checking the
  special talents, which the first sweep had not covered: `Quest KAPOW!`, whose
  image is uploaded under that spelling and would have been missing under ours.
  **42 of 43 were already right.**
- **A tab slot whose talent the game never named is left out.** 50 of the 485
  slots hold an id with no name; without the guard the fourth special page
  rendered its four talents and nine blank blocks. `Special Talents` is now
  four calls -- 14,072 bytes to 1,951 -- and its four sections map one to one
  onto the first four special tabs, 13 + 13 + 13 + 4 = **43**, the count the
  page already had. The fifth tab holds one placeholder and no page.
- **The pages this project does not generate are kept in `wiki/`.** Twenty-one
  templates, modules and data pages, with a README saying which page each file
  is and who writes it. Nothing else on disk recorded them.
- **The gem shop's section names were two lists out of step.** A section is its
  position in `MTXinfo`'s three-by-six grid and nothing else, and the override
  named six lists where the game has eight -- so every section after the gap
  wore another's name. The game's own tabs settle it: **all 111 purchases now
  land in a named section**, against 16 sections on 3 tabs.
- **33 of the shop's 144 slots are empty and were being published.** The wiki
  drew them as rows reading "Name Of Item" against a cost of -1. `NAME_OF_ITEM`
  marks them; the item id does not, because `Blank` is also the id on a real
  purchase. **A named slot holding no item is not a purchase either** -- that is
  two more, and dropping them makes Time Candy 4 and Limited Specials 7, which
  is what the game's own panel and the wiki's own typed table say.
- **The shop and the game name the same thing differently** -- a Legion
  Commander Hat is a Legion Commander Bicorne -- on 31 purchases, and which
  name a picture is filed under is whoever uploaded it's choice. The table tries
  both, spending `#ifexist` only where they differ: **105 of 109 find a
  picture**, against 103 of 111 before.
- **The Tome's unlock levels are the game's own formula.** `Summoning.TomeLvReq`
  reproduces **all 118** levels the page listed by hand, and a metric added in
  the middle moves every level after it -- by hand, an edit to the whole table.
  Against that page, **313 of 315 field values agree**; both differences are the
  wiki holding older numbers.
- **A scaling shape the enum does not know no longer drops the tome line.**
  Refusing to name a shape is right; throwing away the name, quantity and total
  with it fails in the one direction nobody notices, because a new metric simply
  would not appear. The five known shapes are also no longer a guess:
  `Summoning.TomePCT` branches on that number and each branch is the shape its
  name claims.
- **An NPC's birth weight, star sign and maiden name are not the game's.** No
  section holds a zodiac name and no rule makes one -- they are assigned at
  random. They were carried in an override lifted from 3.0's export, which meant
  carrying that export's damage: `str.strip("$$NEWLINE$$")` strips a *set* of
  characters, so 41 values beginning `$ N E W L I` had lost their first letter.
  All three are now rolled from the NPC's name, and the table carries none.
- **The NPC quests, infobox and dialogue are published**: 346 quests across 94
  NPCs, 121 NPCs and 1,550 lines. Against the wiki's own quest table the
  requirements and the consumed flag agree on **344 of 344**; the three
  difficulties that differ read 1 where the game says 10, which is a truncation
  the wiki inherited.
- **Notes are written where somebody would look for them.** For a subject with
  its own page the note lives on that page and is keyed there, not gathered on a
  data page; `Data:NPCNotes` queries them back so they can still be reviewed in
  one place. It asks twice, because Cargo's `join on` is an inner join and a
  note whose number names no quest would vanish from a joined table silently.
- A bonus index: 33 bonuses named the way a player names them, and every row of
  every repository that grants one. New `BonusRepo`, exported as
  `repo/Misc/BonusRepo.json` and as TypeScript, with 1,793 rows placed.
- Every text field of every repository is now classified before anything reads
  it. `overrides/names/bonus_fields.toml` gives 155 (repository, field) pairs
  across 103 repositories a verdict, a shape and a reason; 107 of them state an
  effect and 16 state nothing of the kind. A field carrying text with no entry
  is refused and the report exits non-zero.
- The game's word and the player's word are reconciled without either being
  lost. A meal's `+{% Mob Fighting Damage` is stored exactly as the game wrote
  it and reached under *Pet Damage*, which appears nowhere in the export at all.
- `reports/bonuses.md`: the index, the wiki's own tabs checked in both
  directions, the proposals that do not bind, and the 4,787 statements no bonus
  reaches.
- The vocabulary the game hands over is five vocabularies, not one. `bonusKey`
  is on three repositories rather than two, and `StampBonusIndexRepo.bonus` and
  `DungeonItemRepo.bonus` are two more of the same kind: 472 distinct keys of
  which **11 appear in more than one**.
- A capture whose `_resources` predates the fields the reader needs now
  **refuses**, naming the capture, the section and the one command that brings
  that capture current. It used to answer: each record's own id read back as
  text, `'f'` where the answer is `Scenery2` and `'k'` for `GrassMaps`, with
  nothing raised and no count moved.
- **The typecode fallback is deleted.** It was a second reader of one section,
  and reading a build's table by another build's key is what produced those
  names -- a typecode is a position in the build's own type list, not a fixed
  number.
- **`formatVersion` cannot make this judgement**, so nothing is compared against
  it. It is stamped when a capture is *taken*: all five captures stamped with
  the current number held the older shape, having been captured hours before the
  extractor changed, so a comparison would have called five stale captures
  current.
- **Nothing is bulk re-derived.** All 46 older captures keep their bundle and
  pak, so any one of them is one command away when it is actually needed.
- `test_every_registered_repository_builds` reads a repository's problem **off
  the problem** rather than off how far the warning list moved. A repository is
  built once per version and cached, and `BonusRepo` sweeps the loader and
  builds all 177 first, so the count had stopped measuring anything: it called
  `CompanionRepo` silent on 46 captures where it had recorded 49 problems saying
  exactly why. **A table that is legitimately shorter on an older build was
  deciding whether the suite was green.**
- **The newest capture is the archive's own newest.** The test fixture dated
  captures from the transcribed manifest list, and the five newest record no
  manifest, so `1.20d` sorted below `1.19b` and every test drawing on it was
  checking a build five older than the one it named.
- A capture that cannot answer **skips** with the refusal as its reason, rather
  than failing. The corpus being old is not a fault in the code under test.
**319 of its 320 section files byte-for-byte**, `_manifest.json` among them. The
one that differs is `_resources.json`, which is Task A61's change and is declared
in Task A61's fragment.
- **A test names the build it is about.** 170 tests across 8 files asked the
  archive for whatever capture was newest, which made each assertion a claim
  about an unknown corpus: the same line meant one build today and another after
  the next capture, and a build moving read as a bug in the reader.
- **A build that is not extracted here is a skip, not a failure**, which is what
  makes naming one safe. `conftest.extracted(label)` and `exported(label)` look
  one up and skip with the reason where it is absent.
- **Every skipped build is named at the end of the run**, with how many tests it
  cost and the command that brings it in. A skip nobody sees is worse than a
  failure: a checkout missing one capture otherwise stops checking twenty-odd
  things and still reports success. Read off the skip reports rather than a
  counter, because `-n auto` runs every test in a worker.
- **A fresh worktree now runs green and says what it did not check**: with
  `generated/` absent, 2,898 pass, 80 skip and two builds are named, where it
  used to be 13 failures with no explanation.
- `unread_sections.sections_read()` expanded a repository's declared prefix
  against `1.20a` whichever build it was asked about, so a report on any other
  build compared one build's prefixes with another build's tables and called the
  difference unread. `version` is a required argument of it and of
  `extracted_sections` now.
- `extracted_sections` returned an **empty set** for a build that was not
  extracted. That reads straight into *tables read of total* and makes a missing
  capture look like an extractor that wrote nothing; it raises instead, naming
  the command.

## 4.57.0 — 2026-09-03

**Format version 10 → 11.** The shape of the exported data changed, so a comparison spanning this release reports our own models as the game's until the older capture is re-derived.

- **The prose this project held was 55% wrong.** Of the **261** values where
  either the wiki or our copy carries a paragraph, **143 differ**. Uploading what
  we had would have replaced what people wrote since with what they wrote before,
  on more than half of everything anybody has written.
- `wiki-prose` reads the live wiki and keeps what it says now. **2,991 pages this
  project writes carry prose, 2,438 distinct titles, read in 49 requests** of
  fifty at a time, one request at a time, a second apart, every page cached on
  arrival. **2,005 read, 674 do not exist on the wiki yet, 23 redirect, 289 exist
  and carry no infobox of their kind.**
- **Nothing edits the wiki and nothing logs in.** The client can do both and this
  reaches neither, proved two ways: a test that walks the syntax tree of every
  module in the read path for a call to `edit`, `log_in` or `credentials`, and a
  test whose wiki refuses any request carrying a body.
- **Every difference is printed rather than quietly taken**, and the kinds are
  counted apart because they are not equally worth a reader's time: **859**
  blank against blank, **22** a template the wiki renamed across hundreds of
  pages, **59** somebody rewrote, **57** the wiki has and we did not, and **5**
  we had and the wiki no longer does. The last deletes a sentence somebody wrote
  and is printed in full.
- **Enemy prose reaches the export for the first time.** 138 rows, **16 with a
  paragraph**. 3.0's `EnemyNoteRepo` holds 37 rows but only 21 paragraphs, and
  against the live wiki those are **6 unchanged, 6 rewritten, 1 removed, 1 a
  monster the game no longer ships, and 23 on pages that carry no
  `{{InfoEnemy}}`** -- so 37 was never 37 monsters' worth of prose.
- The read goes in a file of its own, `overrides/tables/wiki_prose.toml`, and
  `wiki_pages.toml` keeps the 3.0 cache, the page titles and the equipment sets.
  **Reporting drift needs both sides to still exist**: a scrape that overwrote
  the older copy could say what changed once and never again. **Every note comes
  from the wiki itself and nothing falls back** -- the only prose the older cache
  can still supply is 16 notes, every one on a page that was read successfully
  and no longer carries it, so a fallback resurrects somebody's deletion rather
  than filling a gap. `wiki_pages.toml` keeps the titles and the sets, which are
  not prose.
- **A page that does not exist on the wiki gets no entry**, and neither does a
  redirect or a page with no infobox. An empty entry would claim somebody had
  looked and found nothing to say, which is the one thing the absent/empty
  distinction exists to stop.
- **41 of `wiki_pages.toml`'s quest names had lost their first letter** to
  `str.strip("$$NEWLINE$$")`, and the file's header said none of them had -- it
  had been checked against the paragraphs and never against the `name` keys.
  `Eyexperience` was stored as `yexperience`, matched no quest the game ships,
  and rendered as the unwritten space, so **11 notes reached no page at all**.
  Repaired by reading the live pages, which is the repair route the header itself
  names. Five rows name a quest neither the game nor the wiki still has and are
  left alone.
- **No value lost a character**, and the check is not an assertion about the
  code. Every value is rendered, parsed back with the reader that will read it in
  earnest, and compared before the file is kept; the run stops and writes nothing
  if one does not match. **290 of 290 values were then found again in the cached
  page they came off, byte for byte** -- 4 beginning with `N`, 9 with `L`, 5 with
  `W`, 1 each with `E` and `I`, and 34 with a space.
- The other infoboxes were **measured rather than assumed**. Of the 289 pages
  with no infobox of their kind, `{{Boss}}` (6), `{{InfoDungeonEnemy}}` (23) and
  `{{SkillNode}}` (33) have **no `notes` parameter at all**, and every one of the
  128 `{{InfoStamp}}` and 28 `{{Fishingaccessory}}` pages has one and it is
  blank. Reading them would gain **nothing**, so nothing reads them.
- **`notes` has three answers, not two.** A page with no `notes` parameter, one
  carrying an empty parameter, and one carrying a paragraph are different, and
  the wiki's own pages are overwhelmingly the middle -- **1,674 of the 1,755 item
  pages read**. `prose.py` returns `str | None` and the writers emit the line
  wherever the page has it. That alone is **819 pages**.
- **Chest naming.** The game calls them `Bronze Chest(W1)` and the wiki calls
  them `Dewdrop Bronze Chest`, after the colosseum that drops them --
  `colosseums.toml` already held the six names. Applied in `Source.enemy_name`
  and in `item.py:_dropped_by`, because the wrong name was a red link in drop
  tables on pages with nothing else to do with chests.
- **`|setname=`, not `|setname = `.** The live wiki writes no space before `=`
  on any parameter; the spaced form came from 3.0's museum copy.
- **Equipment sets come from the game.** The wiki grouped equipment by eye
  before the game shipped sets, so `set_of` and its table are gone.
**Spoken text keeps its commas.** 3.0 stripped `,` `"` `;` from every line and
the wiki still shows it, but `Template:Quest` declares `Quest_Text` as
`Wikitext` and only `Rewards` as `List (,)`, and `Template:Dialogue/row` stores
nothing at all -- so a comma breaks nothing. Checked where it would: **0 of 721
reward components carry a comma of their own**.
**A record of what was last sent** lives at `exported/<version>/uploaded/`, so
"has this changed" is a local question rather than a wiki read -- 3.0's
`_isOld`, which is a better mechanism than reading the wiki to find out we have
nothing to say. `_written_pages` also stopped collecting `_changes/`, which
would have uploaded the changelog under its slugs.
- **Every companion group is named, and the three that looked nameless were the
  game's all along.** The buy screen draws no heading over the three pulled
  pools, which is why they were recorded as having no name; the Pet Park draws
  their banner headings, and the maintainer read **Legacy**, **Fallen Spirits**
  and **Shallow Waters** off them. Each name is **confirmed against the wiki by
  membership rather than by order** -- all 11 of Legacy's, all 12 of Fallen
  Spirits' and all 12 of Shallow Waters' companions are in the pool named,
  **35 of 35**. Each entry now says where its name was read: `glyph` and `font`
  for one drawn as a bitmap character, `seen` for one read off a running screen,
  and a test holds that every entry carries exactly one of the two.
- **`{` is the game's plus, not a slot to fill.** It writes `{5% All Skill
  Efficiency` where the wiki writes `+5%`, and the number is already in the
  string: on every row that opens with one, **23 of 26 equal the row's own
  `bonus` field**. **71 braces across 30 of the 93 companions** reached the data
  page as literal `{`. No companion string contains a `}`, and `+` already
  appears 35 times, so the two characters are distinct rather than one being the
  other's marker. Companion text substitutes it; **`core/wiki/item.py` still
  strips it and drops the plus with it**, which is recorded rather than fixed
  here -- it was measured on companions only.
- **The game runs two companion banners on two different pricing systems, and
  only one of them had been read.** Legacy gives **each companion its own
  weight** and scales it over **five** food tiers; Fallen Spirits and Shallow
  Waters split a band's share between its members over **four**. The two share
  no numbers at all. `core/extract/companion_legacy_odds.py` reads the second
  system off the syntax tree: the weights the companion screen pushes onto its
  own `_GenINFO[137]`, and the multipliers in the `COMP_foodtypeOdds` branch.
- **The weights are reciprocals, which is why three searches missed them.**
  The game stores `350` and the screen divides -- `100 / 350` is King Doot's
  0.28%. **None of the percentages the wiki prints is in the bundle in any
  spelling**, so a sweep for 0.28, 11.11, 15.1 and every band edge returned
  nothing and meant nothing. The number to have looked for was `6.62`. This was
  got wrong twice in this branch before the maintainer's screenshot settled it:
  first Legacy's chances were blanked as underivable, then restored as though
  the four-tier table priced them.
- **All three banners now reproduce the wiki**: Legacy **11 of 11** over five
  tiers, Fallen Spirits **12 of 12**, Shallow Waters **12 of 12** -- **31 of 35
  to the digit** and the other four a hundredth apart, all of them the commons
  at the first tier alone. **The game floors where this rounded**: its screen
  computes `Math.floor(x * 1e4) / 100`, and matching it turned agreement-within-
  tolerance into agreement outright on 31.
- **A band is clipped, not scaled past the end**, which is where the two odd
  bands come from: the greens rise with the tier but take only what is left, so
  they reach 27.04 rather than the 33.33 the multiplier alone gives, and the
  commons are the remainder and fall to nought. **"Tier 5 removes Legacy Common
  Companions" is that arithmetic** rather than a rule of its own.
- **Which banner is up is a saved option.** `PetSetInfo(999, n)` reads pool 2
  when `OptionsListAccount[351]` is nought and pool 0 otherwise -- Shallow
  Waters or Legacy, **never pool 1**, which is why Fallen Spirits shows in the
  Pet Park and cannot be bought. All 78 calls pass 999.
- **A fact may now read the whole file.** `Fact.block` takes None for a value
  the game keeps on an actor rather than in a `_customBlock_`; the weights are
  in no dispatch function, and refusing to look outside them would have made
  them unreadable.
- **The extracted odds reproduce the wiki exactly where they apply**: Fallen
  Spirits **12 of 12** and Shallow Waters **12 of 12**, within the wiki's own
  rounding. The only disagreements left are Legacy's, which is the finding
  above, and Exclusive's, where the wiki writes an explicit `0` for a companion
  that cannot be pulled and this writes nothing -- the same claim, differently
  spelled.
- **A talent said what it did and never by how much.** `TalentDescriptions`
  gives each of 680 talents four parallel lists and `TalentDetailRepo` read two of
  them; the second is ``[x1, x2, form1, y1, y2, form2]``, the two scalings a
  description means by *(Table 1)* and *(Table 2)*. They are now read, as a
  nested `Scaling` -- a function name and its two coefficients, which belong
  together and are meaningless apart, since `x2` is a rate under ``add`` and an
  interval under ``intervalAdd``.
- **Checked against the wiki's own hand-written parameters: 63 of 63.** Every
  parameter of all fifteen Barbarian talents, through the repository rather
  than off the raw table. The functions are the game's own and
  `models/formula.py` already evaluates every one, so nothing new was needed to
  turn them into numbers.
- **The question guard caught the first shape and was right to.** Loose `x1`
  and `x2` fields on `Talent` are placeholder names the unnamed-column report
  must be able to address, and they are not columns of its row. Grouping them
  under the model that owns them is both what the guard wanted and the better
  shape: a scaling is three things, not three fields that happen to sit
  together.
- Every item's sources are gathered from six more routes, and each source now
  names the repository it was read out of. Items with no source at all:
  **732 -> 574**; genuinely unaccounted, placeholders set aside: **673 -> 527**.
  `SourceRepo` goes from 1,684 rows and 2,771 entries to **1,971 and 6,781**.
- A seventh extraction pass reads the two calls the game hands items over with,
  and a new `CodeGrantRepo` joins them to the item list. It is where the
  purchasable bundles come from -- 24 of them, naming their own contents -- along
  with the pachinko machine, the event boxes and the dungeon's own drops.
  **123 of the 158 items that gained a source came this way.**
- `SourceRepo`'s drop route was reading only a monster's own list, so **98 items
  the project already knew a monster drops carried no drop source**. The shared
  tables are now read as well, with both chances multiplied through.
- Three `SourceKind` values that were declared and never emitted now are:
  `Refinery` for the nine salts, `TaskUnlock` for the task shops. Three are new:
  `Bundle`, `WeeklyShop` and `Code`.
- Every use carries a `UseKind` and every determined drop a `DropRoute` saying
  whether the monster's own list named the item or a shared table did. `UsesRepo`
  gains the five routes it never read -- the refinery, the salt lick, the town
  buildings, the lab chips and the vials.
- Which repositories may be mined at all is written down in
  `overrides/names/item_routes.toml`: **50 name an item id and 25 of them are not
  saying where it comes from**. A repository with no verdict fails the report
  rather than being swept up, and a test refuses a source whose origin is a
  mention.
**How `format` was measured.** The same capture exported with the old code and
the new: **5 of 172 repositories differ** -- `CodeGrantRepo` is new,
`SourceRepo` gains 287 rows and two fields, `UsesRepo` gains 5 rows and a kind,
`DetDropsRepo` gains a route on every entry, and `ItemRepo` changes because it
embeds sources. On the TypeScript side: two new enums (`useKindEnum`,
`dropRouteEnum`), two new models, one new data file, four changed.
**How `renderer` was measured.** Nothing under `core/logic/` is touched, and
re-extracting 1.20d with the new code leaves **every section byte-identical
except the new `_grants.json`** and the manifest that records it. The rules are
derived from those sections, so their text cannot differ.
**Nothing lost a source.** Checked directly against the previous export: of the
items sourced before, none is unsourced now.
- **The logic corpus goes from 1,069 rules to 1,497.** The extractor walked only
  the direct children of a dispatch function's body and matched only
  `if_statement`, so it found **1,069 of the 1,575** branches the bundle holds --
  and the 1,069 it found were *exactly* the direct children, which is what says
  the miss was structural rather than a naming or a rendering gap.
- **The larger cause is a minified ternary chain**, `"A" == e ? ... : "B" == e ?
  ... : ...`, which is what the compiler makes of a dispatch whose arms are all
  values. It accounts for **429** of the 506 missing branches. A chained
  `else if` accounts for **60**, and an `if` under an enclosing guard for **17**.
- **A branch is now taken wherever the dispatch key alone decides that it runs.**
  Every condition between a branch and its function body is settled against the
  key: `"X" == e`, `0 == e.indexOf("X")`, `-1 != e.indexOf("X")` and any `!`,
  `&&` or `||` over them have a definite answer for a given key with nothing left
  to the runtime. Deciding it by evaluating the guard, rather than by listing
  guard shapes known to be safe, is what keeps it one rule instead of five.
- **78 branches are refused, each named with the guard that refuses it**, and
  none is approximated. 51 sit behind a condition the key cannot settle -- most
  of them a sequence expression such as `if (DNSM.SkillStatsDN = 0,
  DNSM.SkillageDN = 0, 0 == e.indexOf("Mining"))`, which zeroes two attributes
  before it tests anything, so a branch lifted out of it would silently lose
  them. 27 sit inside another condition, where they run for their effect.
- **`ActionBlock` goes from 1 branch to 22**, including the four master-class
  abilities `KillGraveyardMobs`, `KillReindeer`, `KillArcaneMobs` and
  `KillWormholeMobs`, and `MakeOutpost_RG`. Its 21 missing branches were one
  `else if` chain hanging off the single branch we had.
- **`ArbitraryCode` holds 31 branches, not 70.** It is *called* with 68 distinct
  literals, but **37 of those it never tests** and 35 do not occur in its body at
  all. A literal handed to a dispatcher is not thereby a branch key, and a count
  of call sites is not a count of branches.
- **`Holes2`'s two gaps are separate numbers**: called-but-not-held is now **0**,
  down from 24, since all 24 were one ternary chain; held-but-not-called is
  **27**. They were never 24 and 17 -- 17 is the size of the overlap between the
  41 held and the 41 called, not of either gap.
- **A ternary arm renders with an explicit `return`.** The arm is an expression
  where every other rule's body is a statement, and it is the function's value
  for that key; rendering it bare would leave those rules unrunnable by the value
  check's statement half.
- **All 1,069 rules the corpus already held are byte-identical** -- formula,
  calls, reads and inputs -- 428 rules are added and none is lost.
- **How many rules are checked by nothing: 98 of 1,069 becomes 521 of 1,497.**
  **419 of that movement is the newly extracted rules** and nothing that was
  being checked stopped being: the number the value check runs went *up*, 967 to
  973. Only 9 of the 428 new rules can be run, because they are overwhelmingly
  branches that run statements for their effect and never return a value.
- **`against_bare` reports 1 dropped string and `distortion` 3 names assigned to
  themselves, over all 1,497 rules.** All four are on rules the corpus did not
  hold before, so nothing that was clean has broken -- and each exists to be read
  only because the branch now arrives at all.
- Branches written only as `"key" == e && doThing()` -- **72 of them** -- are
  deliberately not branches to the extractor. They carry an effect and no value,
  so there is no formula to show and no value check could run one.
- **Found in passing: "nothing reads this row" was a claim about the extractor.**
  `RandoListo2` was recorded as having one entry read by a named rule, and its
  other fourteen rows were named from their contents because no reader existed to
  name them after. It is **three**: rows 13 and 14 are read by
  `Holes2.Cglunko_upgBon` and `Holes2.Cglunko_upgCost`, both branches of a
  minified ternary chain. Any naming route that turns on a row having no reader
  wants re-running.

## 4.56.0 — 2026-09-02

**Format version 9 → 10.** The shape of the exported data changed, so a comparison spanning this release reports our own models as the game's until the older capture is re-derived.

- A map picture draws a created actor as **the picture its scene names for it**,
  not as its sprite's default. A scene writes the name into an attribute just
  before making the actor, so `GrasslandaTown` had a campfire at (188, 71) where
  the game has a small creature. 33 of the 376 created actors are named this
  way; the rest still fall back to the default and are counted apart.
- A portal is drawn **the colour its own behaviour gives it**, which depends on
  which map it stands on and which of that map's portals it is. `GrasslandaTown`
  is map 0, so its portal 0 is orange and its other two are green.
- A map carries `number`, the number the game's own code calls it by. It is
  **not** the scene id -- `GrasslandaTown` is scene 3 and map 0 -- and the
  behaviours that pick a sky or a portal's colour test the second one.
- **`reports/repo-overlap.md`** sweeps every pair of repositories and sorts each
  overlap into five kinds, so the handful worth joining can be told from the
  hundreds that are not. On 1.20d: **620 pairs at 90% key containment or better
  -- 6 same identity, 10 already embedded, 105 subset, 0 shared input, 499
  coincidence.** Written by `core.tools.reports.repo_overlap`.
- **`already embedded` is the kind that took two attempts to see.** A third pass
  reads the built rows and finds **14 repositories whose rows are already a
  *field* of another's** -- `RecipeRepo` is `ItemRepo.recipe`, `CardRepo` is
  `SpecificItemRepo.cardData`, four more sit inside `EnemyRepo`. On keys those
  read as subsets, and a subset says *cross-reference, do not join*, which is
  exactly backwards: the join is done and the parent is already there. The
  report records how many rows the carrier does **not** reach, which is what
  decides whether the carried repository still needs publishing -- 6 of the 14
  are complete, and `TalentRepo` carrying 92 of `ActiveTalentRepo`'s 93 is why
  that file stays.
- **500 of the 620 are positions inside positions, and that is the main result.**
  A repository keyed by a bare number shares every key of any shorter one, so
  most of the overlap corpus means nothing by construction. The four pairs with
  *identical* numeric keys -- `ArenaBonus`/`RiftTask`, `CarryCapacity`/
  `OrionUpgrade`, `SummonUnit`/`Worship`, `BellBonus`/`TaskUnlocks` -- are named
  as coincidences so nobody stops on them again.
- **The sweep runs a second time on names, and that pass found what mattered.** A
  key comparison cannot see two repositories that describe the same things and
  key them differently: the talent table keys by position and the attack moves by
  the move's name, **92 of the 93 moves are a talent**, and the two share not one
  key. The first version of this report called that family unrelated.
- **Two new parent repositories, and nothing is removed to make room for them.**
  Every table a parent joins is still published exactly as it was, because a
  reader holding one key wants that table and a consumer importing it by name
  must keep working.
- **`MapRepo`** joins the four tables that describe a map -- names, portal costs,
  the scene tables, the monster -- and keys them by the map's own internal name
  instead of by an index none of the files explained. 165 keyed rows, 327
  ordered. `MapNameRepo`, `MapPortalsRepo`, `MapSceneRepo` and `MapDataRepo` all
  stay.
- **That the map tables share an index is established, not assumed.** The game's
  own code reads `MapAFKtarget.indexOf(<monster>)` straight into
  `MapDetails[that]`; the 7 maps `MapName` calls a Town are exactly the 7 with no
  AFK monster; and **64 rows** of `MapMainNPC` name an NPC whose actor is
  compiled into the map file `MapName` gives. Each holds at offset zero and at no
  neighbouring offset. The evidence is in
  `overrides/names/repo_identity.toml`.
- **`TalentRepo` is now the parent, and the old one is `TalentDetailRepo`** --
  whose exported rows are byte-identical to what `TalentRepo` published before.
  The parent carries the talent table, the attack move and the enhancement as
  `detail`, `active` and `enhancement`, each whole. All three sources stay.
- **The item trio is cross-referenced and deliberately left as three files.**
  `ItemRepo`, `ItemDetailRepo` and `SpecificItemRepo` hold three different sets
  of fields about the same 2,461 items, and the last two **disagree in 408
  places** -- `displayName` on 280 rows, every one a card, and `Type` on 128.
  Each now says what the other two hold and which is the answer where they
  differ. The maintainer's call, with a parent built and withdrawn.
- **`OwlUpgrade` gains `bonus`**, the short bonus text `FeatherRepo` alone read
  -- so the two owl repositories no longer drop a column their own section
  carries. **`Bubble` gains `chance`**, the vials' brew chance, which was
  reachable only from `VialRepo`. **`Pet` gains `world` and `displayName`.**
**How `format` was measured.** The same capture exported with the old code and
the new. **No file removed.** Two added: `MapRepo` and `TalentDetailRepo`. Five
surviving files changed: `BubbleRepo` (+`chance`), `PetRepo` (+`displayName`,
+`world`), `OrionUpgradeRepo` and `PoppyUpgradeRepo` (+`bonus`), and
`TalentRepo`, whose `description` and `bonus` now sit inside its `detail` block
-- reachable unchanged from `TalentDetailRepo`, which is byte-identical to the
old file. **That last one is the only breaking change in the set**, and it is a
rename with the old shape still published beside it. No value moved on any field
that already existed.
**`renderer` is false**: nothing here touches the logic renderer.
**What was measured and left alone.** 620 pairs examined, two parents built.
`AssetRepo` shares a name with 28 other repositories and none is a join: a
picture is named after what it depicts, which is a reference.
`SteamAchievementRepo` inside `AchievementRepo` and `AccountWideQuestRepo` inside
`QuestNameRepo` are subsets, so they are cross-references. 11 of the 12 sections
read by more than one repository are read by repositories with **not one key in
common**, which is the measurement of how weak shared input is as a signal. And the
14 embedded relationships are a parent already existing rather than a job
outstanding -- they are named in the report so the next reader does not build
one that is there.
- `RANDOlist` entry names are worked out and recorded in one place. The store is
  `overrides/tables/randolist.toml`, which already named 91 of the 115 rows and
  now names 94; the section-index files keep saying only what *reads* a row,
  which is a different question and worth keeping.
- Nine `RANDOlist` rows named that nothing had named: `killroy_rooms_w6` (14 map
  ids, all 14 of Spirited Valley's maps), `ninja_knowledge_desc`,
  `ninja_upgrade_bonus_desc`, and a family of six -- `signature_item_bosses` and
  the five item lists that line up with it, one per boss. Their keys reach the
  export.
- **`RandoListo2` is named for the first time.** The game ships two of these
  sections and only one had ever been swept; the second had three names, all of
  them a reader's rather than a row's. It now has its own store, its own
  repository and **10 of its 15 rows named**, including both of its families:
  the ten garden imports (name, flavour, effect, bonus) and the twenty-four
  upgrades of one cavern (name, description, and two numbers per upgrade).
- A new question in the developer list, for entries no route reaches -- nothing
  reads them, nothing names them, and every value is a number, so they cannot
  name themselves either. **68 entries across 8 ragged sections**, and it is the
  one question that prints its entries' values, because the numbers are the
  whole of it.
- Anything asking whether a ragged entry is nameless now reads both name stores.
  Reading only the section-index files calls **31 already-answered `RANDOlist`
  entries nameless**.
- Pinned: the two modules that hold the whole of `RANDOlist` and pick something
  out of it subscript no row by a literal number, checked on the syntax tree.
  The release banner is found by its shape, and it is found in **51 of 51**
  archived captures that carry the list, exactly one version each.
- A map picture can be drawn **for a named player**, from their own save.
  `map_picture --save outside_data/saves/latest.json` answers the questions a
  map's `init` asks before it takes an actor out, so the picture shows what that
  player sees rather than everything the map holds. Of the **51 actors a map
  hides conditionally: 20 are removed for this save, 18 kept, 12 the save cannot
  answer, and 1 asks a question nothing here can read.**
- Every one of them is named on the page with the question and the answer --
  `Scenery 2: drawn; the map would remove it when 0 == OptionsListAccount[249]` --
  so a reader whose own game differs can see what was asked rather than guess.
- **The event comes from the build, not from a save.** A build names its own
  event and when it stops -- 1.20d ships `CropFun`, ending 2026-09-21 -- as
  literals compiled in, and **a build that names an event is a build made
  for it**, so the question is answered without a server or an account.
- With the event running, a map draws **the event's own ground**:
  `GrasslandaTown` is autumn with its event signs rather than green with its
  level signs. The bundle names two maps that have a variant and exactly two
  ship, so the rule and the art agree.
- Without a save nothing changes: every conditional removal is drawn, as before,
  and the page says nothing was read to answer it. The event is still answered,
  because it never depended on the account.
**Three answers, not two.** Removed, kept, and could not be told. A save that
does not carry a value answers *nothing* rather than *no*: "this account has not
got that far" and "the question does not hold" are different facts and only one
of them may hide an actor. Twelve of the 51 land there, mostly on whether an
event is running.
**A map can ask more than one question about the same actor**, and the actor
goes if any of them holds. Keeping only the last one -- which is what this did
first -- answers the wrong question.
**A removal outside `init` is reported and not applied.** The picture is the map
as it loads, and `GrasslandaTown` keeps its marble block through `init` while
`_event_Updating` takes it away a frame later once `_HideMarble` is set. That is
why a picture can hold something a player never sees, and the page now says so
against the six actors it happens to rather than leaving a reader to work it out
against their own screen.

## 4.55.0 — 2026-09-01

**Format version 8 → 9.** The shape of the exported data changed, so a comparison spanning this release reports our own models as the game's until the older capture is re-derived.

- Map pictures place actors correctly. An actor's point is **the centre of its
  sprite's default frame**, whatever animation is shown hangs from that point by
  its own origin, and growth is about the shown frame's centre:
  `x + w0/2 - originX - (grow - 1) * width / 2`. Measured against five
  screenshots of three towns it is 0.5 pixels out in x and 1.0 in y, worst case
  3.5, over thirteen actors.
- A map's `init` is read for ten calls instead of one: 265 actors are moved, 63
  grown, 46 stopped on a chosen frame, 351 sent to the back of their layer, 4
  taken out of the picture. Draw order follows the order the calls are made in.
- An **actor type resizes its own instances**, which no map mentions. Every NPC
  doubles itself, so all 121 of them were drawn at half size; `Scenery3` doubles
  only the pictures it names, `Event_cardo` among them.
- A map **creates actors its file never placed** -- 2 portals are placed across
  all 161 map files and hundreds are made as the map loads. 376 that state a
  literal position are drawn, and each carries the settings pushed for it, so a
  portal faces the way the map that made it asked: **22 of 40 are flipped**.
- A map's **sky is hung on its `StaticBG`** exactly as the ground is hung on
  `Backgrounds` -- both sprites are two pixels square. 157 of 161 maps get one.
  Backgrounds are tiles and are repeated: `ySnowaTown` is 1312 by 896 and its
  declared background is 600 by 540.
- `_maps.json` and `MapLayoutRepo` carry all of it, each field named for its
  source, so a patch that moves furniture in `init` reaches the changelog. The
  file's own `x` and `y` are kept as the file's beside them.
- New `core.tools.scenes.map_diff` draws every map whose row changed, once out
  of each build's own capture, with a third pane marking every pixel that moved.
  1.20a against 1.20d: **2 of 161 maps changed**, `GrasslandaTown` by 11,652
  pixels.
**Two guards on a self-growth are opposites and telling them apart is what makes
either usable.** `"Secretkeeper" != this._NPCname` holds for every NPC but one
and is the type speaking; `1 == this._FlipPortal` holds only where a map says
so. Reading the second as the type's own turned every portal in the game back to
front. A guard that asks an instance's own value to *equal* something is refused
now, and the value that settles it rides along with the creation instead.
**A test always runs, so a call inside one is not conditional.** The minifier
packs whole runs of statements into an `if` condition -- `GrasslandaTown` makes
its three portals inside one 387 expressions long -- and treating the whole `if`
as a guard left every map without a way out of it. Which child the walk came up
through decides it: the condition of an `if` or a ternary and the left of an
`&&` always run.
- The TypeScript export is compared against the 3.0 bot's **by value, not by
  name**: rows joined by the key each side declares them with, columns matched
  by what they hold. That finds the case a count of repositories cannot -- a
  field that keeps its name and changes its meaning, which no compiler and no
  test on either side catches.
- The report now **stamps which 3.0-side tree it read and when that tree was
  written**. There are three of them on disk, eighteen months apart, and a
  report generated against the stale one looks exactly like a right one.
- **`BuildingRepo.bonus` was an empty string in 27 of 27 rows** and is now the
  bonus text. The split marker was written with spaces and the column arrives
  with the game's underscores in it, so it never matched.
- **`SushiUPG` and `MineheadUPG` were read at the wrong columns.** Column 1 is
  the max level, not a base cost -- 33 of 45 sushi upgrades published a max
  level of 1 -- column 3 is the bonus per level, and column 4 a cost multiplier
  the export did not carry at all. Both tables' own rules say so.
- **`CompanionDB` rows are twelve columns wide and eight were read**, so every
  companion's second bonus and its two numbers went unpublished.
- **`NjEQ` is six models rather than one**, discriminated on the kind the game
  itself branches on. Column 3 is a hat's description and every other kind's
  bonus value, and the game's `ItemStat` rule names four columns the fork left
  unnamed.
- **`CritterRepo.baseShinyRate` publishes a fraction**, `0.05` rather than `5`.
  It is only ever used in arithmetic and a consumer multiplying by the game's
  own number was a hundred times out.
- **A float is written as an integer only below 2^53.** Above it the nearest
  float to a round number is not that number, so a cooking requirement of
  `2.5e43` was published as 44 digits, 27 of them binary noise.
- **Display text carries both forms.** The value is still the readable string;
  the text as the game shipped it is reachable beside it, and both cross into
  TypeScript as a `GameText` class that derives one from the other by the same
  rule we use. That settles 101 differences outright.
- Three `ColosseumInfo` columns take the fork's names, which their contents
  support. **The other twelve keep `xN`**: no rule in the deciphered logic reads
  that table at all, and they are asked about in
  `reports/questions-for-the-developer.md`.
- **Every difference from the fork is declared with a reason**, in
  `overrides/names/export_differences.toml` -- 94 fields that keep their name
  and differ, and 91 our rows carry under no name. `test_export_differences`
  fails on a difference nobody declared **and** on a declaration nothing
  measures.
- The unnamed-column sweep walks a repository's row subtypes, so a repository
  that builds one model per kind no longer takes its columns off the
  developer's list: **208 placeholder fields where there were 189**.
**312 of the 336 keyed and ordered files are byte-identical and 24 differ; no
file's row count moved.** Keys move in six repositories -- `ColosseumRepo`,
`CompanionRepo`, `NinjaItemRepo`, `SushiStationUpgradeRepo`,
`MineheadUpgradeRepo` and the ninja subtypes -- and the other 18 differ only in
values. The TypeScript side gains 8 files and loses none: `gameText.ts`, the
six ninja models and their kind enum.
- The wiki gets its pages back. A new `core/wiki/` package writes MediaWiki
  template calls from the models this project already builds, and four commands
  drive it: `wiki` writes one build's pages, `wiki-changes` writes the
  two-column changelog for a pair, `wiki-diff` scores the result against 3.0's
  own export, and `wiki-upload` prints what it would put on the wiki and stops.
- **Nine of 3.0's eleven repositories emit, 3,032 pages, and 1,391 of the 2,481
  pages both sides have are identical byte for byte** -- 1,184 of 2,043 items,
  176 of 286 monsters, 27 of 41 drop tables, 3 of 7 trap boxes, and the weekly
  bosses.
- **The reference export is a museum, not a snapshot, and dating it was the
  first measurement.** 3.0's `exported/repo/` JSON is 1.19 exactly; its
  `wikitext/` is older and not one age -- NpcRepo's pages match our 1.04 or
  earlier, EnemyRepo's stats fit a pre-1.00 capture. The exporter that wrote
  them is gone from 3.0 and the `writeWiki` methods that survive do not
  reproduce its own pages, so the files are the specification.
- **Byte-identity is reported and is not the acceptance.** 3.0's reader split
  the game's rows on commas, quotes and semicolons and lost all three from every
  line of dialogue it stored -- 1,192 lines across 92 of 95 NPC pages -- so
  NpcRepo can never match byte for byte without publishing text known to be
  wrong. 61 of 95 agree once the reference's own damage is set aside, and the
  comparison names four classes of damage rather than leaving them to be sorted
  by eye.
- **Every remaining difference examined was the game moving**, not our
  rendering: Djonnut's quest rewritten, Desert Davey's gate from Lv. 35 to
  Lv. 50, Green Mushroom 15 HP to 32, `Pet Egg` renamed `Mob Egg`, and 3.0's
  `noquest` a scraped count that was wrong for 23 of 94 NPCs.
- **The wiki's own prose is lifted into `overrides/tables/wiki_pages.toml`** --
  an NPC's paragraph and its quests' notes, an item's paragraph, and which
  equipment set a page groups an item in. The game says none of it and it
  survives only in 3.0's published cache. A quest absent from that file and one
  present with an empty note are different answers, and the page writes them
  differently.
- **Two repositories are not written and both are missing data rather than
  code.** `VendorRepo` needs the price a shop charges; `TalentTreeRepo` needs a
  talent's form, cooldown, action time, mana cost and its two table values,
  which are two of the four parallel lists `TalentDescriptions` ships and are
  not read. Neither is faked.
- **The uploader does not upload.** The plan is computed and printed every run
  and writing needs `--upload`. A page says it is ours three ways -- a marker
  comment, a category, and a manifest beside the export -- and only the comment
  on the page decides whether it may be edited, so a person who takes a page
  over by deleting the line has taken it over. The manifest is a record and
  never permission. No credential is in the repository and none is printed;
  reading needs no account, so the ordinary run never authenticates.
- **Fixed in passing**: one row of `overrides/tables/npc_heads.toml` was keyed
  by the wiki's page title rather than by the NPC's name, so a hand-written
  location, star sign and maiden name never reached that NPC and its joke fields
  were re-rolled on every run.
**How `format` was measured.** Exporting 1.20d with the old code and the new,
`NpcRepo`'s keys and every field path are identical and one row's *values*
differ -- Dog Bone gains the location, star sign and maiden name somebody wrote
down, and its `rolled` flag goes true to false. `NpcHeadRepo` goes **101 keys to
100**: the phantom row keyed by the page title is gone. A key that disappears is
a shape change, so this is `true` on the measurement rather than on the fact that
the export tree also gains `wikitext/`.
**How `renderer` was measured.** Nothing under `core/logic/` is touched --
`git diff --name-only main...HEAD` reaches `core/cli/`, `core/wiki/`,
`overrides/tables/`, `repos/`, `docs/` and `tests/` and nothing else -- so
`_rules.json` cannot differ by a character.
**Not done, and why.** `recipefrom` is a fourth scraped cache and is not lifted:
35 of its 84 values are the word `Start` and the rest link into pages this
project does not model. The changelog's values reach a page as a 70-character
window because `PatchPages` cuts them for reading; fixing that means threading
`VALUE_LIMIT` through `changelog.build`, which is shared display code changed for
one consumer's benefit. **Nothing has been uploaded to any wiki**, and the
command has never been run against one.

## 4.54.0 — 2026-09-01

**Format version 7 → 8.** The shape of the exported data changed, so a comparison spanning this release reports our own models as the game's until the older capture is re-derived.

- Every NPC now derives where it stands. `Npc.derivedMaps` lists each map the
  game's own data places it in, with the map's internal name, its display name
  and which source vouches for the placement. **112 of 121 NPCs placed, 9 in
  more than one map, 9 placed nowhere.**
- Two sources are joined and neither is blended into the other: an NPC actor
  standing on a map, named by the map's own compiled behaviour, and the shipped
  `MapMainNPC` table. Every placement records which -- **64 both, 40 an actor
  only, 19 the table only** -- because a table naming a map's headline NPC is a
  weaker claim than a figure standing on it, and a fifth of that table's values
  are monster ids.
- **The wiki's declared location is left exactly as it was**, byte-identical for
  all 121 rows. Where it disagrees with the map the NPC stands in, the
  disagreement is recorded and never resolved: `Trappers Folly` against
  `Trappers Folley` is the developer's own, and nothing says which was meant.
- `reports/npc-placement.md` is new: every NPC, both answers side by side, the
  **5 disagreements** with both spellings printed, and the 9 nowhere with what is
  known about each instead of a guess.

## 4.53.0 — 2026-09-01

**Format version 6 → 7.** The shape of the exported data changed, so a comparison spanning this release reports our own models as the game's until the older capture is re-derived.

---
**Phase 1 — the page's own sentences.** The three `.mbs` table links pointed at
`/assets` and `/sprites`, neither of which is a route, so both answered 404 —
and the sentence was wrong a second way nobody had noticed: *"there is no
parser for it"* is false for `resources.mbs` and `scenes.mbs`, and the reports
it would have pointed at are single-capture naming worklists that cannot say
what moved between two builds. Each table now names the section it decodes
into, and the sections comparison at the top of the same page reports it. An
unchanged byte count is no longer offered as evidence.
**Phase 2 — every version picker is in build order.** Four call sites were on
`archive.entries()`, so every picker listed the two newest builds at the bottom
under `1.00`. `views.picker_versions` is the app's one answer, and a test walks
the syntax tree of every module under `core/app/` to refuse a second.
**Phase 3 — the changelog is a document.** The index renders from each
comparison's `result`; `Comparison.body` is untouched and the CLI owns it. A
repository's page is two columns with collapsible entities, nested field
headings and struck-through old values; categories are tabs with no framework.
A nested field is opened three containers deep — measured — so one changed drop
no longer reports all nine. A file's name heads its entry above its pictures at
every width, and no page scrolls sideways.
**Phase 4 — the rule extract is highlighted, and the colours have a key.** By
the same classifier the rule browser uses, on the server. Three colour systems
share the page and they are settled by being three languages: a mark carries no
text colour, so a green token cannot read as an added line. The key is
generated from `Kind` and raises if a member arrives undescribed.
**Phase 5 — a third pane.** `core/diff/pictures.py` and a `/diff` route paint
every changed pixel of a redrawn picture. Both sides go onto the same plate
first, so a transparent pixel's hidden colour is not a change and a real alpha
change still is. A resized pair is refused rather than stretched.
**Phase 6 — `docs/app.md`.** Written last, linked from the README, and its
route table checked against the server in both directions by a test.
`overrides/README.md`'s `WRITTEN BY CODE` table is corrected: it said three
files, and 69 of 93 say yes.
---
- `core/diff/pictures.py` — compare two pictures, draw the third pane.
- `GET /diff/<old>/<new>.png` — that pane. 409 for a pair that cannot be
  aligned.
- `views.picker_versions`, `views.colour_key`, `views.marked_rule_html`.
- `diff.changelog.VALUE_DEPTH`, `FieldLine.inside`, `RowLine.groups`,
  `PatchPages.by_category`.
- `docs/app.md`, and `templates/_colour_key.html`.
- The `.mbs` files are read through the format's own description of itself. The
  engine that reads them is compiled into the bundle beside them and declares
  every type field by field, so the reader takes those declarations and computes
  each field's address the way the engine does. **165 of 165 packed `.mbs` files
  decode**, across five kinds.
- Two constants found by hand are now derived, and agree: an actor instance is
  **49 bytes**, and an actor type records its sprite **at address 61**. The
  `0xAF9290C0` that looked like a magic number is the hash of the type set, and
  the bundle states it -- so a build that changes its types now fails loudly
  instead of being read at the old addresses.
- **Every map the game ships is decoded**: `_maps.json`, all 161, with 688 of 688
  actors resolved to the sprite their type draws itself with, 496 regions and 530
  layers. Each map's own name agrees with the scene table 161 times of 161.
- **The NPCs have art for the first time**: 121 animations written as GIFs to
  `images/Npc/Sprites/`, 27 of them a single picture, none unresolved. They are
  named by the resource table's own word for them, and cut by the grid each
  animation states rather than by a grid searched for in the pixels.
- **A sheet's filename carries its animation's id, not its position.** Seven NPC
  ids are absent -- 14, 24, 31, 37, 38, 72, 125 -- and the shipped files skip
  exactly the same seven. The declared ids are the file numbers for 61 of 63
  sprites.
- **`behaviors.mbs` names nothing that can be stored.** It is the behaviour
  catalogue -- 248 scripts, 5,029 settings, 2,740 events, 268 blocks -- and its
  ids are per script, so of 766 distinct setting names 6 share a name with a save
  container and none of them names a slot. `reports/behaviours.md` says so with
  the numbers, and nothing from the file enters the naming pipeline.
- `game.mbs` declares 254 game attributes and **all 122 of the 122 containers the
  game indexes are among them** -- the container universe confirmed outside the
  JavaScript. Its lengths are starting values and not extents:
  `MonsterRespawnTime` is declared 12 long and the game indexes slot 468 of it.
- **Which picture each thing on a map shows comes from the map's own code**, not
  from the map file: `c.getActor(7).setAnimation("Furnace")`, joined to the
  instance number the file states. **330 of 688 instances are named**, 15 of them
  twice because the call is conditional; another 310 have one animation to choose
  from; 48 have nothing. It lands in `_maps.json` under `animationFromCode`,
  named for its source.
- **The ground is named the same way.** A map is one painted image and the map
  file does not mention it; the scene states a number and the `Backgrounds` actor
  turns it into `Plat13.png`. **156 of the 161 maps name exactly one**, and it
  lands in `_maps.json` under `platformFromCode`.
- `reports/maps.md` draws **the seven towns**, one per world, on their own ground,
  each with a count of how many of its actors its own code named. An actor is
  placed at its animation's declared **origin**, which is half the width and the
  full height for most things that stand on the ground -- the engine sets the
  physics body's origin to the negative of it. Drawing the frame's corner there
  instead lifts every actor by a different amount per sprite.
- **`_gameattributes`**: the game's 254 declared attributes with what each starts
  as. The field is `startingLength` and not `length` because the game grows them.
- Question 8 of the developer list asks the one thing none of this reaches: which
  picture the 48 remaining things on a map are meant to show.
**Found while verifying, and fixed.** One test in `test_cli.py` pointed
`OVERRIDES_DIR` at a temporary tree and then emptied three named caches while it
was still pointed there, so the next read refilled them from the fake -- leaving
every later test in that process with an override tree holding one invented row
and none of the real ones. It shows up as three unrelated failures in
`test_save_slots.py`, and only when the two files land in the same parallel
worker, which is why adding tests anywhere can surface it. The fix is to put the
real tree back first and then clear *every* cached reader rather than the three
that test knew about, which is what `forget_everything_read` is for.
**What a map holds is keyed by name, so a patch report can say which thing
moved.** A comparison labels a keyed entry by its key and a listed one by its
position: `Actors -> NPCs 18 -> X: 273 -> 254` rather than `Actors [14] -> X`.
Measured first -- a map's layers, actors and regions are each unique within every
map the game ships -- and a repeat is reported rather than dropped. A behaviour's
events stay a list, because four handlers called `Created` on one script is
ordinary.
**How the two flags were measured.** `renderer` is false and measured: 1.20d
deciphered with `main`'s code and with this branch's, 60 files including
`_rules.json`, byte-identical. `format` is the awkward one and is declared true
on the dispatch's rule -- *"true if a new exported artefact appears"* -- because
`images/Npc/Sprites/` did not exist before. **The exported data itself is
unchanged**: 1.20d exported both ways is 330 files, byte for byte identical, and
nothing this task adds is read by any repository. If the flag is meant to warn
only about the keyed export's shape, it should be false; the measurement is here
either way.
**And then the cache settled it.** The re-derivation cache is gated on the format
and renderer counters, so with neither moved it served entries written before the
three repositories existed and the changelog reported no map changes at all,
while printing that it had re-derived. That is decision 223's distortion arriving
through a different door, and it is the concrete case for the bump: `format` is
true, and if the counter does not move at merge the first changelog across this
boundary is wrong in exactly that way.
**Found while measuring, and deliberately not fixed.** The two readers of
`resources.mbs` disagree. The older one finds a record's name by scanning for its
first plain-text run, which for a sprite is its first animation's name: names
agree on 551 of 691 records and differ on **all 63 sprites**, so sprite 2 is
recorded as `mushG` rather than `Monster` and sprite 54 as `h@`. Its animation
scan finds 675 where the declarations hold 855, and vouches for the position of
534. The actor-to-sprite id agrees 63 of 63. Both readers are kept -- the older
one's names are what the archive already holds, and changing them is a change to
shipped data. The new artefacts use the declared reader, because a `spriteName`
of `h@` in a new file would be shipping a name known to be wrong.

## 4.52.0 — 2026-08-31

- **Nothing this task adds can name a run of save slots, and that is the
  result.** Of the 204 runs the bundle's loops walk on 1.20d, **3 carry a name
  and a person typed every one, 124 have evidence and nothing to call it, and
  77 have no evidence of any kind.** The save-slot ceiling did not move at all:
  **910 of 2,862 rows have no route before this and 910 after.**
- A new evidence class, `compared`: the game reads a save slot and calls one of
  its own blocks at that index, in one expression --
  `save.TowerInfo[66 + i]` against
  `_customBlock_WorkbenchStuff("TowerBuildReq", i, 0)`. **117 comparisons over
  739 sites across 35 containers.** It says what a slot is measured against,
  which is a fact about the slot and not a word for it, so it carries
  `names_alone = False` and proposes nothing.
- The route's false-positive test is arithmetic and is **counted on every run
  rather than asserted once**: the index has to be the call's own argument plus
  or minus a whole number. 869 sites reach it, 113 are refused across 20 route
  pairs, 19 of which are refused everywhere -- **13.0% of the sites, 14.3% of
  the pairs** -- and all nineteen were read: every one is indexed by something
  else, `save.StampLevel[e / 1000]` beside `StampDetails(e)`. Without the test
  the route reports 133 route pairs; without the "a call the game named" test as
  well, 535; loosened all the way, 2,667 over 35,843 sites.
- A container's runs cut it into blocks. Of the **53** containers whose loops
  walk a run, **38 tile from slot 0 with no hole and 14 of those end exactly
  where the newest real save's list ends** -- corroboration from outside the
  bundle. `save.TowerInfo` is `[0..26] [27..53] [54..61] [62..65] [66..92]`,
  93 slots against a save holding 93.
- **A gap is a result and carries its reason.** The 15 containers with a gap
  have 28 holes; `Divinity[0..11]` has all twelve slots spelled at a literal
  index elsewhere, so the loops simply do not walk it, while
  `CogOrder[109..227]`, `Printer[0..4]`, `MonsterAlive[0]` and
  `Number2Letter[25]` are reached by nothing at all.
- **The stripe does not generalise, and the measurement is the finding.** A
  block as wide as a table the container is read beside, where another block
  shares that width, is that table's rows held again. Of the 25 aligned
  containers only 7 have runs, and exactly one is striped: `TowerInfo`, three
  blocks of 27 against a 27-row table. `AchieveReg` (420 of 420) and
  `PrayersUnlocked` (25 of 25) are 1:1 rather than striped.
- `reports/save-spans.md` is new: a dossier for **all 204 runs**, ceiling first,
  every clause a quote from the bundle or a real save, and the 77 with nothing
  saying so in the same shape as the rest. No generated sentence about what a
  loop is doing.
- The developer question list gains **question 7** -- what does each stretch
  hold, one per row -- with `save.TowerInfo[27..53]` on it. It is measured
  against `WorkbenchStuff("ExtraMaxLvAtom")` once, and one call cannot separate a
  remaining cost from a stage counter, so it is a question rather than a name.
- A slot span is now storable, keyed `span = [66, 92]`, so the review view has
  an accept button for one. No code writes a span entry: every route that
  reaches a run reaches it without a name.

## 4.51.0 — 2026-08-31

- **`save.TowerInfo[9..17]` is named** -- Pulse Mage, Fireball Lobber, Boulder
  Roller, Frozone Malone, Stormcaller, Party Starter, Kraken Cosplayer, Poisonic
  Elder, Voidinator -- from the bundle rather than from anybody's transcription,
  and the developer question list no longer asks what that run of slots is.
- **A new evidence class: the paired index.** The game reads a save slot and a
  shipped table's row **at the same index inside one expression**, which says the
  container is indexed by that table's rows. 28 alignments over 390 sites on
  1.20d, and where the table's first column identifies its rows, **653 slots take
  a name across 14 containers**. All `proposed`; nothing binds.
- **Corroborated by four real cloud saves**, which the bundle did not produce: 26
  of the 28 alignments are consistent, **13 of them exact** -- AchieveReg 420 of
  420, MapBon 327 of 327, StatueLevels 32 of 32 -- three are refuted at the tail
  and those slots are left unnamed. 630 names at 0.9, 23 at 0.7.
- **The game reaches a slot two more ways, and 81.0% of its subscripts now reach
  a named slot**, from 78.7%. A loop with literal ends fixes its variable, and a
  local can hold a container; every subscript that still cannot be followed is
  counted with the reason, 8,998 of them for sitting in no loop that fixes
  anything.
- **"Read and never written" was three answers under one number.** Of 849 slots:
  119 are written after all, inside a loop or through a local; 539 are in a
  container written at some other index; and **191 -- not 849 -- are the ceiling**
  where the server fills the container and no code will ever say what is in it.
- **Two of the three access paths the work set out to follow are much smaller
  than their site counts.** `gameAttributes.h.X` is 14,206 sites and reaches no
  numbered slot at all: every one assigns the whole container. The aliased path
  is 9,268 bindings and 196 subscripted uses that resolve.
- **A run of slots a loop walks is a subject in its own right**, and the bundle
  states 204 of them against the 7 the deciphered corpus does -- closing a blind
  spot that could not be reached by any route keying on a slot read individually.
- **`naming --write-proposals` gives a computed name somewhere to live.** Off by
  default, appends only, never edits an entry a person may have touched, and
  never writes anything but `proposed`. 106 rule inputs and 4 asset families had
  a name and nowhere to put it, so `logic --with-proposals` could not print them
  however it was invoked.
- Every entry now records the **confidence** the route derived, so writing a
  proposal down no longer costs it its place in the review queue.

## 4.50.1 — 2026-08-31

- The re-derivation cache is keyed on the code as well as the bundle. A cached
  entry is served only while the format and renderer versions recorded beside it
  are the ones this code writes, and an entry recording neither is rebuilt --
  nobody knows what made it, and assuming it was this code costs a reader a wrong
  number where assuming it was not costs one rebuild.
- Measured on `changelog 1.20b 1.20c`, whose cached entry was written before
  4.50.0 moved the renderer counter: **31 of 165 repositories and 109 changed
  rules with the entry served, 16 and 20 after rebuilding it.** The cache was
  reintroducing, inside the feature that removes it, the exact distortion the
  feature removes -- while printing `already re-derived, reading the cache`.
- A rejected entry now says which counter moved and that it is rebuilding, and a
  served one names the stamp it matched rather than asserting it checked.
- The cache still saves the pipeline. A second `changelog 1.20c 1.20d` over a
  current cache takes **3.2 seconds** and reports the same 1 changed repository
  and 0 changed rules as the cold run that filled it.

## 4.50.0 — 2026-08-31

- The archive says which build each capture holds. `manifest.version` never held
  a version — it held the name of the directory the extraction was written into,
  which is a label for `update` and a short hash for `capture`, `sweep` and every
  re-derivation. Renamed `extracted_as` across all 51 captures, one line each and
  no value changed. **51 of 51 resolve to a label, 0 report a hash as a version.**
- The section comparison now also reports when both manifests carry the same
  `sha256` — one build compared against itself, which reports no changes
  correctly and uselessly and which nothing else could see.
- `renderer_version` joins `format_version` in `pyproject.toml`, declared from a
  fragment's `renderer:` field. The shape counter cannot see a rewrite rule: it
  alters no exported key, so a change that moves every rule's text ships
  `format: false`. That is how a changelog came to report **247 changed rules
  against a true 20** and be believed.
- A changelog spanning a renderer change re-derives both sides itself instead of
  printing the distorted count under an advisory warning. A shape change still
  only warns, and a pair with no archived bundle still gets the three comparisons
  a rendering cannot distort.
- The sprite export is reproducible: **590 of 590 GIFs byte-identical** across two
  full runs, from 0 of 590. The transparency colour was drawn with an unseeded
  `randrange`; it is now searched for on a fixed lattice.
- **Every GIF's bytes move once, on this release.** The picture does not — 590
  GIFs and 6,768 frames are RGBA-identical to the previous output and no
  animation's frame count changed — but every file differs, so the next asset
  comparison across this boundary will show art churn that is ours and not the
  game's. Compare with `--rederive`, or expect 590 rewritten files.
- All seven slot spans have a verdict. Three are confirmed by two independent
  routes each — `FarmUpg[20..99]` Exotic Market levels, `Divinity[12..23]` the god
  each character is linked to, `Dream[2..15]` Equinox upgrade levels — one is
  proposed, and three have no save-data evidence at all and are now questions for
  the game's developer rather than guesses.
- A save-index override may name a run of slots, spelled `span = [20, 99]`, and a
  confirmed one reaches the rendered logic as
  `# walks save.FarmUpg[20..99 = Exotic Market levels]`.
- The README is a front door rather than a tour of every command. Every number is
  re-derived and every sample block pasted from a run; `docs/commands.md` is
  generated from the argument parser and linked rather than restated, so a new
  flag can no longer make the page wrong.

## 4.49.1 — 2026-08-31

- The depth problem was a measurement artefact and nothing was changed for it.
  An `elif` parses as an `if` inside the previous `else`, so a flat dispatch
  table measures as deep nesting: `app/server.py:_route`, recorded as nested
  twelve deep and unholdable in a reader's head, measures 13 naively and 1 in
  fact. Across the package 83 functions look four or more deep and 29 are, none
  over five, and 23 of those 29 are 10-27 line methods in `repos/` whose nesting
  is the shape of the game's data.
- Function length is now counted in lines of code, with the docstring excluded.
  60 of 2,285 functions exceed 40 lines that way and 142 do counting the
  docstring; the 82 in between are functions that were documented rather than
  long. `sprites/animate.py:split` is 59 lines and 11 of code.
- Seven modules split, each proved against real data rather than assumed:
  `store/sprites.py:write_report` from 162 lines of code into one function per
  document section; `checks/value_bundle.py:_call` into one per call form the
  engine has a convention for; five of the seven `naming/subjects` collectors
  into one function per outcome; `export/images.py:export_images` and
  `_folders`; `checks/against_bare_values.py:main`; `store/new.py:gather` into
  four readings of one report.
- `logic/simplify.py`, 1,415 lines and 58 small functions, becomes three modules
  along the boundaries its own section markers already drew:
  `simplify_scaffolding.py` (the five peephole passes), `simplify_hoists.py`
  (naming a repeated read), and `simplify.py`, which keeps the three public
  names and the pass order that is the hardest thing in it to get right.
- `Pictures` names the four values that say where a capture's art can be found
  on this machine, taking `picture_source` from six parameters to three,
  `export_version_images` from ten to seven and `export_version_sprites` from
  eight to five.
- `standards/coding_style.md` describes the codebase that exists. It had claimed
  to describe 14,800 lines against 62,799, and every figure in it was stale:
  197 model files and 173 repo files rather than 92 and 82, 683 files
  type-checked rather than 626, 2,409 tests in 41 seconds rather than 2,182 in
  about a minute.
- Files over 400 lines went 34 to 35. Splitting a function makes a file longer,
  because each part takes a signature and a docstring.

## 4.49.0 — 2026-08-31

- Everything the game does not name now carries a verdict. **4,095 rows** across
  seven subjects -- save slots, section indexes, slot spans, rule inputs, asset
  families, dispatch functions and unread tables -- with **176 confirmed, 1,996
  proposed, 1,923 that no route reaches at all**, each of the last recording
  which routes were run and found nothing. `python -m idleonwikibot naming`.
- Coverage is measured over rows with a verdict, not rows with a name. Nothing
  was promoted: all 176 confirmations predate this work, and only `confirmed`
  binds, exactly as before.
- Confidence is derived from which *independent* routes agree, and the rule is
  written down in one place: **0.9** two independent routes agreeing, **0.7** one
  strong route, **0.4** two routes that read a row differently, **0.2** one weak
  route which names a system rather than a thing and so carries no name at all.
  A size or shape match is not a route and scores nothing.
- `overrides/` is five folders, and which one a file is in says what kind of
  claim it makes: `names/` needs evidence, `layout/` cannot have any. A file is
  addressed by its stem through one declared map, and a stem nobody declared is
  refused rather than searched for.
- `save_indexes` and `section_indexes` are folders of files, one per container or
  section -- 22 and 28. A regeneration touching `HolesInfo` now rewrites
  `HolesInfo.toml` and leaves the other 27 alone, with hand-worked entries
  surviving; 21 of the 22 save-index files are written by no code path at all.
- Every override header says whether code writes it and what a regeneration does
  to a hand edit. `versions.toml` claimed to be the only written file under
  `overrides/`; there are three, and one of them is the file whose wholesale
  regeneration lost five hand-worked entries once already.
- A review view that orders rather than lists, worst first by how many things a
  name would name times how unsure it is, with the evidence above the buttons.
  Accepting and rejecting are one row at a time and there is no shape of request
  that could carry more; a rejection keeps the name that was turned down and
  survives regeneration, so nothing proposes it twice.
- The rule browser gains a dropdown of the **57 logic functions** beside its
  search box, and the two compose: `Holes` narrows 1,069 to 102, then "well"
  narrows that to 2. "All functions" is still there and is still the default.
- `idleonwikibot/core/harness/runner.js` is committed. A blanket `*.js` written
  for the game bundles had swallowed the harness's own source, so
  `test_harness.py` failed in every fresh checkout.
**`format` measured, not judged**: `export --version 1.20c` from `main` and from
this branch produce byte-identical `repo/` (165 files), `list/` (165) and `ts/`
(381). `logic --markdown` with no flag is byte-identical over 59 of its 60 files;
the 60th is the index README, whose one sentence names `overrides/logic_ids.toml`
and now names `overrides/names/logic_ids.toml`, because the file moved. Every
rule page, `_rules.json` and `_residue.json` are unchanged, and the archived
`rules.json` for 1.20c was never touched.
- **98 of 1,069 rules are checked by nothing** -- the first time that number has
  been known. `against_bare` reaches every rule and is a drop check; the value
  check cannot run 102; the game comparison reaches 334; a rule in neither of the
  last two has no check of any kind. "0 missing of each kind" is silent about
  those by construction.
- New check `distortion`: a rendering that keeps every token of the game's rule
  and still means something else. Two questions decidable on the tree -- a loop
  bound the body moves, and a name assigned to itself. **0 of each over all 1,069
  rules now, 6 on the corpus before this release.** Both sides are asked about
  the bound, so `Ninja.GenerateItem`, where the game itself moves it, is not
  reported.
- The inliner refuses a value it cannot keep true: where the substitution crosses
  a write to a name the value reads, where the use runs before the assignment,
  and where the value would rebind without brackets. Six rules described a loop
  the game does not run -- `ArbitraryCode.CardChanceDaily` among them.
  `Ninja.door` computed a different sum.
- An alias reaches only what comes after it, and not past a branch that returns.
  Six rules compared a whole container to a number where the game tests its own
  input; `Labb.Dist` claimed the game writes `save.PlayerDATABASE = 0` and
  `Divinity.Bonus_Minor` that it writes to `CustomLists.GodsInfo`.
- A counter the loop body reassigns keeps the compiler's letter rather than being
  called `index`, and a nested loop over the same letter gets its own name. The
  cache is spelled `cache.DNSM` everywhere, not `cache.DummyNumbersStatManager`
  in 126 places.
- A read's subscripts count as containers, so `DungeonCalc.RNGdropID` no longer
  says `while DungUpg_entry == -1` where the game re-reads a fresh slot; and two
  containers sharing a text prefix are two containers, which gives twelve rules a
  name they should always have had.
- A repeated **value** is named, not only a repeated read. `Sailing.BoatUpgCostQty`
  spelled one 155-character product three times in each of three branches; 21
  rules, 5,061 characters of repetition, and no rule gets longer.
- `new/` answers every group it collects, including with "none": sections were
  gathered and never printed, and a logic function that arrived whole is one
  arrival rather than a flat list of its rules.
- The changelog stops previewing things that are not pictures. Eleven of 1.20c's
  thirty redrawn assets are font metrics or `.mbs` tables; a font now renders as
  its glyph sheet and says whether the letters moved or only the spacing, a scene
  is named (`scene-78` is `xSpaceaaTown`), and a table points at the report that
  would show what moved. Where a picture genuinely cannot be shown the message
  gives the true reason and the command that fixes it.
- Either half of a redrawn image opens large on click, with the keyboard closing
  it. No new dependency.
- `idleonwikibot/core/harness/runner.js` is tracked. The blanket `*.js` ignore
  meant for game bundles left it out, so a fresh clone could not run
  `rules_against_the_game` or the oracle at all.

## 4.48.5 — 2026-08-30

- Each non-image kind already has an answer this project holds and is not using.
- **A font has a picture.** Every changed `.fnt` has a `.png` beside it, and the
  two do not always move together: on 1.20b → 1.20c `font-101` and `font-107`
  had their **glyphs redrawn**, while `font-106`, `font-109` and `font-259` only
  **moved their spacing**. Two different patch facts, both currently rendered as
  a broken image slot.
- **A scene has a name, already parsed.** `_scenes.json` holds 161 `id → name`
  entries: `scene-3.mbs` is **`GrasslandaTown`** and `scene-78.mbs` is
  **`xSpaceaaTown`**. The changelog prints the filename while the project holds
  the name — decision 167's `TalentRepo` printing `**225**` over a row that said
  `Castle Convene` underneath.

## 4.48.4 — 2026-08-30

- **The changelog previews things that are not pictures.** Of 30 redrawn assets
  on 1.20b → 1.20c, **11 are not images** — 6 fonts and 5 `.mbs` — and all 11
  are queued for an `<img>` preview that renders *"not decodable yet (archived as
  gzip -- Task A14)"*.
- That message is wrong three times: **Task A14 does not exist** (absorbed into 16
  by decision 86), the stated reason is not the reason (`_viewable` fails because
  they are not pictures), and *"yet"* promises a fix that is not coming.
- **And it loses news.** `scene-3.mbs` and `scene-78.mbs` changed in 1.20c — two
  maps changed — shown as two broken image slots. A change in `resources.mbs` is
  how a monster's sheet mapping moves, and that too was rendered as a failure.
- Task A51 also gains click-to-zoom on a redrawn image, in the app, with no
  lightbox dependency. It is M → L at six parts.

## 4.48.3 — 2026-08-30

- Task A50 gains the rule browser's dropdown. **The unit is the logic function,
  not the rule**: 57 functions against the 1,069 rules, and against the **165**
  repositories the data browser's dropdown already carries — so the shape is
  proven at more than twice the size.
- **The dropdown and the search compose.** Narrow to a function, filter within
  it, with `residue only` working alongside both, and an **all functions** entry
  that keeps today's whole-corpus search reachable.
- `docs/commands.md` regenerated: it recorded 141 arguments and the parser now
  carries 143.

## 4.48.2 — 2026-08-30

- **Task A48 runs last and alone**, and not only for ordering. Its check is that
  the export comes out byte-identical against a tree kept from before — **any
  other task merging mid-flight moves that baseline**, and the one guarantee the
  task rests on stops meaning anything. No worktree; nothing else in flight.
- **Task A51 gains Part D.** `new/` collects new sections and never prints them,
  while sprite sheets — also empty — answers in full. One empty group explains
  itself and the other is silent, so a reader cannot tell "no new sections" from
  "not tracked".
- And a **logic function that arrived whole** is not the same statement as rules
  added to an existing one. `RoyalG` came with **63 rules**; a flat list renders
  that as 63 bullets. Decision 146 settled this for the changelog and `new/`
  should read the split rather than derive it again.

## 4.48.1 — 2026-08-30

- Task A50 gains the overrides reorganisation: **30 flat TOML files into five
  folders** — `names/` (8 files, 3,128 entries), `tables/` (15, 1,780),
  `sprites/` (3, 702), `layout/` (3, 74), `archive/` (1, 262). All 30 placed,
  nothing left over.
- The axis carries information rather than tidying: **`names/` claims something
  about the game and can be wrong about it; `layout/` claims only that you would
  rather look in one place.** Decision 124 already records that distinction for
  `asset_groups.toml`; the tree now shows it.
- **`versions.toml`'s header is false.** It says it is the only file in the
  directory that code writes; `section_indexes.toml` is written too, and that
  file already lost five hand-worked entries once when a run replaced it.

## 4.48.0 — 2026-08-30

- **Decision 190: a task may have its own worktree.** Measured — a worktree
  checks out its own `archive/`, `exported/latest/`, package and `.claude` in
  **11 seconds**, with the LFS paks materialised for real (1.8 GB of content,
  not pointers). Removal without `--force` took 1.2s and the real archive was
  untouched.
- **`git worktree` never destroyed the archive; a junction did**, and the reason
  that junction existed — `archive/` being gitignored — was removed by decision
  140. There is nothing left to link.
- **The worker cannot merge from a worktree, and git enforces it**: `main` is
  checked out in the primary tree, so `git switch main` refuses. Decision 95's
  queue-of-one stops being a convention and becomes a property.
- Three rules: only where the brief says so, never `--force`, and the worker
  never removes its own worktree. Tasks A48, A50 and A51 are marked eligible;
  anything writing to `archive/` is not.

## 4.47.3 — 2026-08-30

- The plain rule page is fenced ```` ```python ````, so GitHub highlights it
  server-side where it strips the `style` a `<pre>` would carry. A Python lexer
  is wrong about the 763 of 13,744 lines this project deliberately made not
  Python -- `then`, `is not set`, `[71 = Dungeon XP]`, `?name` -- and right
  about the rest at no cost to the file.
- The changelog gets the same `--colour` toggle. Its plain form drops the spans,
  the gutter and the wash and keeps every mark: **155,946 characters to 48,278**,
  longest line **1,617 to 164**.

## 4.47.2 — 2026-08-30

- `logic --markdown` writes a fenced code block again, and the colour moved
  behind `--colour`. The pages are read as text as well as rendered, and a
  `<span style>` per token took the 57 of them from **644,135 characters to
  4,037,577** with the longest line going from **984 to 6,921** -- greppable to
  ungreppable. Measured both ways on 1.20c.
- The changelog keeps its spans unconditionally, because there the marking is
  the content and a fence renders none of it. The app is untouched: it has a
  stylesheet, so it draws every rule in its kinds at no cost to any file.

## 4.47.1 — 2026-08-30

- A slot name nobody has confirmed now renders in the comment grey rather than
  bold ink. Drawn as the loudest thing in the read, `?Meal levels` said the
  opposite of what it means; a confirmed `= Dungeon XP` keeps its weight, because
  that one is the fact the atlas paid for.
- The same grey covers a proposed input name, `floor(?ninja)`, which is the same
  claim. With `style` stripped the two used to be identical; the
  confirmed-against-proposed distinction is now carried twice, by the `=`/`?`
  marker and by the weight of the name after it.
- **A published rule says something the game does not do.**
  `ArbitraryCode.CardChanceDaily` renders `while e < len(s[save.AFKtarget])` and
  then reassigns `s` on the next line, so the bound changes every iteration. The
  game binds `t` once before the loop and the bound is fixed.
- The inliner substituted a value whose base is reassigned inside the scope it
  landed in — Task A29's family, and a member of it that survived because 29's
  fix was scoped to statement position.
- **Nothing in the project can see this.** Every check is a *drop* check or a
  *value* check: `against_bare` counts calls, reads and strings and a compiler
  temporary is none of them; the value check cannot run the rule; and
  `rules_against_the_game` needs a `_customBlock_` counterpart it has not got.
  Task A51's first deliverable is **how many rules are checked by nothing.**

## 4.47.0 — 2026-08-30

- The rewritten logic is drawn in its kinds on every surface that shows it -- the
  written pages, the changelog, the app's rule browser and the terminal -- from
  **one classifier**, so none of them can disagree with another about what a token
  is. Measured on 1.20c, **94.4% of identifier tokens get a kind**; the rest are
  the game's own parameter letters and engine residue, and they render plain
  rather than guessed at.
- It colours the things a Python highlighter cannot: `then` on 394 lines, `is not
  set` as one phrase on 80, an index annotation split into its slot number, its
  `=` or `?` and the name, on 313. **The player's save, the developer's cache and
  a shipped table are three colours**, so a rule says what it is made of before a
  line of it is read.
- **Nothing depends on the colour.** Every kind is redundant with the words
  underneath it, two are drawn by weight and slant rather than hue, and the
  changelog's marking is untouched: stripped of every `style`, a marked rule is
  character for character what it printed before.
- The changelog now shows a change **and** what the change is made of in one
  block. The mark carries three ways -- everything unmarked steps back, the
  changed run takes a faint wash, and the line takes a coloured gutter -- because
  bold alone stops being findable once every other token has a colour.
- **A table read in the app is a link.** 591 of 609 reads across 84 names go to a
  section view listing the repositories built from that section. Ten sections have
  two or three, covering 158 reads, so the destination is the section and never
  one of its repositories; the eight names no repository is built from get no
  link, and the page says so.
- The rule pages leave the ` ``` ` fence for a `<pre>`, which is what lets a rule
  be code and highlighted at once.
- A read a rule spells over and over is named more often and in more places.
  Hoists **23 -> 62**, units still repeated three times or more **200 -> 160**,
  characters spent on repetition **30,714 -> 23,265**, across 43 of 1,069 rules.
  `AFKcode.AnvilPA` spelled `floor(save.AnvilPAselect[index])` sixteen times and
  now spells it twice.
- The threshold is **characters saved, not how long the read is**: 17-character
  `save.UserInfo[0]` spent 799 characters and was refused, while
  `save.AnvilPAstats[2]` at 25 sites clears nine characters and still is.
- A name is lifted to the top of the scope where the read is **one value**, which
  inside a loop is the body and not above it -- both guards intact, the second now
  asked about the body it lands in.
- A hoisted local takes a name its own read states: `BaseBreedChance_entry` where
  the atlas confirmed the slot, `?WishCounts_entry` where it is only proposed, and
  the container's name where the read offers nothing.
**five hoists the old pass made are now refused**, each clearing fewer characters
than its own name is long.
- Added Task A50, the largest on the board. It **inverts the naming default**:
  every unknown row gets a proposal weighted by evidence, instead of nothing
  being named until proven. **Decision 22 is untouched** — it governs what
  *binds*, and only `confirmed` still does.
- Measured: **1,693 bare numeric subscripts with no name at all**, against **124**
  confirmed index names today. Plus 572 input-parameter sites across five
  letters, 268 asset families, 48 ragged indices, and **179 of 236
  `_customBlock_` functions the corpus does not cover**.
- **`unreachable` is a verdict**, the maintainer's call: `save.TowerInfo[9..17]`
  has one indexed write in the whole bundle and the reference names no `Tower`
  index. Coverage is measured over rows with a *verdict*, not rows with a name.

## 4.46.5 — 2026-08-30

- Task A49 gains a kind: **a name this project invented.** `RANDOlist_entry` and
  `index` render in the same colour as the game's own `i` and `s` today —
  **691 sites** across the corpus, and the same distinction `then` already gets.
- On inferring a better name: **2 of 20 hoists can be improved without inferring
  anything**, because the read already carries a confirmed `[N = Name]` the hoist
  throws away. `BaseBreedChance` is one of them.
- **9 of 20 carry only a `?proposal` and must not be used.** A local named after
  a proposal launders it into something that looks confirmed, and the `?` has
  nowhere to go. The other 9 have nothing better than the container name.

## 4.46.4 — 2026-08-30

- Task A49's palette is closed. Of the three things put up as defects, **one was**:
  `is not set` splitting across two keywords and a word of ours. The comment
  lines and the `?annotation` both stay — the annotation renders as number,
  marker and words because those *are* three different things.
- A `cache.` read and a `cache.` write stay one colour. Colouring by position
  rather than by kind is a different idea and does not enter here.
- **The only open question left in Part One is where a clicked table read goes**,
  which matters because `CustomLists.Research` is read by three repositories.

## 4.46.3 — 2026-08-30

- Task A49 settled four ways: **no `python` fence anywhere** (the pages are read
  locally, so the one argument for it is gone); **`save.`, `cache.` and shipped
  tables are three colours**, which is decision 65 made visible; **`is not set`
  becomes one phrase**; **the comment lines stay**.
- New scope: **table reads are clickable, in the app only.** Measured — **84
  distinct `CustomLists`/`CustomMaps` names, 76 reaching a repository, 553 of 571
  reference sites (96%) becoming links.** Read off `app/crossref.py`, which
  already links a repository to the rules that read its section; this is that
  mapping backwards, not a second one.
- **A section is not always one repository** — `Research` is read by three — and
  picking one arbitrarily is decision 22 wearing a hyperlink.

## 4.46.2 — 2026-08-30

- Task A49's colour engine is ours, and it is smaller than it sounds:
  `core/logic/tokens.py` already tokenises a rendered rule and six modules import
  it. Tested — a dotted container path comes out as **one token**, a quoted
  string comes out whole, and `then` is a token, so unlike a Python lexer ours
  can colour it. **The work is a `kind` per token, not a tokeniser.**
- One classifier, three renderers. Decision 150 already learned that two
  implementations of one judgement disagree invisibly.
- **Flagged rather than glossed: on GitHub our engine produces no colour at all**
  — it emits `<span style>` and GitHub strips `style`, while a ```` ```python ````
  fence is highlighted server-side. The changelog must be ours because it carries
  marks; the rule pages carry none, so where they are read decides.

## 4.46.1 — 2026-08-30

- Task A49 gains a second half: **250 units repeated three or more times in one
  rule, across 40 of 57 logic files, spending 39,500 characters.**
- The mechanism already exists — Task A33 built it — and three things stop it
  firing. Its threshold is on the read's **length** (`_LONG_READ = 40`), which is
  true of one occurrence and false of forty-seven: `save.UserInfo[0]` is 17
  characters and spends 799. It counts the read without its pure call, so it
  would hoist `save.AnvilPAselect[index]` and leave `floor(...)` spelled 13
  times. And it will only lift to the top of a rule.
- **That last one is a correct argument with too narrow a conclusion.** Lifting
  above a loop would be one value standing for many; lifting *into the body* is
  not, because `index` is fixed within an iteration. **86 of the 250 sit in
  rules with a loop.**

## 4.46.0 — 2026-08-30

**Format version 5 → 6.** The shape of the exported data changed, so a comparison spanning this release reports our own models as the game's until the older capture is re-derived.

- Fifteen repositories for thirteen tables the game ships that nothing read:
  ninja equipment, the Fountain and Cosmo upgrades, the Emperor's bonuses, the
  Rift's tasks, rewards and monster ladder, the Death Note, the talent
  enhancements, the arcade reward tables, the stamp bonus vocabulary, the
  carry-capacity bags, the obol enums and seven items' extra descriptions.
  **576 rows.** Tables nothing reads goes **149 to 136 of 310**, and tables a
  repository reads **161 to 174**.
- Where the game's own rules name a column, the column is named from that.
  `Cost_FountainUPG` gives the cost curve, `CanWeAfford` gives the currency,
  `Fountain_UpgUnlocked` gives the prerequisite, `RiftCompleted` pairs each rift
  task with its requirement, and `DNSM.EmperorBon[e] += EmperorBon[1][e]` pairs
  each Emperor bonus with the 48 positions that grant it.
- `NjEQ`'s four columns that mean different things from one kind of gear to the
  next keep neutral names and reach `questions-for-the-developer.md`, with
  `HoleFountUPG`'s unread column beside them.
- The save-slot atlas goes **143 entries across 5 containers to 227 across 22**,
  swept key by key through `idleon-efficiency` and cited to file and line.
  Agreement with this project's own write inference: **144 of 227 reached
  independently, 83 never written at all, 13 disagreeing.** Nothing is confirmed;
  every entry is still a proposal.
- `Spelunk[13]` was named "Epilogue unlocks" from a read of `spelunk[13][2]` -- a
  name for one cell put on the whole row. The row is the Coral Reef upgrade
  levels; both names are now recorded at the depth each is true of.
- An asset family with more files than its table is printed as a question rather
  than as the game's own answer. `ChestB` is 10 files for `ColosseumRepo`'s 6 and
  read as settled; four families -- `Sushi`, `SushiUpg`, `RGres`,
  `HoleUIbuildUpg` -- have one file per row and are ready to confirm.
- `reports/questions-for-the-developer.md` regenerated against **1.20c**. It
  opened "All measurements are from build `1.19`" and every count in it was
  1.19's.
**How `format` was measured.** Every one of the 15 repositories is a new file in
`repo/`, `list/` and `ts/`, so the export holds 30 JSON files and their
interfaces that it did not hold before -- `165 repositories -> 711 files` against
150. No existing model gained, lost or renamed a field: outside the new files
this branch touches only `core/tools/assets/`, which is a report generator and
not part of the export, and two tests. The export's problem list is byte-identical
at 32, and the keyed row count moves 41,354 to 41,919, all of it in the new files.
**What did not finish, and why.** None of the three loops is done and none was
expected to be. 136 tables are still unread, and 19 of them are translations of
tables already published while most of the rest is OpenFL runtime scaffolding.
The families loop stopped where the evidence did: four are answered outright and
the maintainer confirms them, which this branch does not do. The save sweep
covered 22 of the reference's 23 literal-index keys; the twenty-third,
`Territory`, is read as a column of every row and no literal path can express it.
- Added Task A49: syntax highlighting for the logic output. **541 of 1,069 rules
  parse as Python** — but highlighters are lexers, not parsers, so the bar is
  lower: **~530 of 5,971 lines** carry a non-Python construct and **24% of
  identifier tokens are Python keywords or builtins**.
- The rule pages fence with no language tag, so ```` ```python ```` is a one-word
  change with no dependency.
- **The changelog cannot have both.** Task A45 put it in a `<pre>` because a fence
  renders no emphasis, and a fence would colour the code while destroying every
  mark. That is the decision in the task.

## 4.45.3 — 2026-08-30

- Added Task A48. A health check found the readability trend has reversed:
  functions over 40 lines went **2.6% to 6.4%** (43 of 1,661 to 133 of 2,065),
  `core/logic/simplify.py` grew 337 to **1,048** past a cap this project wrote
  down, and `store/sprites.py:write_report` at **177 lines** is the longest
  function ever measured here.
- Depth is the finding length misses: **59 functions nest four or more deep** and
  `app/server.py:_route` nests **twelve** — at 32 lines it passes every length
  rule the project has.
- `standards/coding_style.md` opens by describing "the existing 14,800 lines".
  There are **56,144**.

## 4.45.2 — 2026-08-30

- **`RELEASES.md` credited the wrong developer.** Its header said the changelog
  directory records what *Krome* changed. Krome Studios has nothing to do with
  this game; the bundle names `Lava_Flame2` and the game's own source comment
  reads *"Lava needs to fix this"*. Corrected to "the game's developer".
- Added Task A47, taking Task 4's unblocked halves: asset families, the
  save-slot atlas, and **149 of 310 tables the game ships that nothing reads**.
  140 of those were never within 3.0's reach, **so the repositories still to
  gain are not in 3.0 at all** — the port's denominator is nearly exhausted and
  the game's is not.
- Task 4 is marked blocked on the developer rather than open: 24 of its 29
  outstanding repositories read a ragged index nothing can name.

## 4.45.1 — 2026-08-30

- The whole suite now runs across every core, and it is the default: **2,182 tests in ~41 seconds** where it was 180. Nothing is sampled and no test asserts less than it did.
- Two markers name occasions rather than costs. `slow` needs the installed game's bundle; `archive` runs over every capture the archive holds, so its cost grows with the archive rather than with the code. `pytest -m "not archive and not slow"` is **2,108 tests in 15 seconds** for the development loop, and is opt-in -- the command you forget to type is still the one that checks everything.
- `test_monster_sheets` fell from **62.5s to 14.5s** with all 9,976 of its sheet checks intact, by deleting three duplicate reads: every capture's `data.json` read once per test, a second full re-read inside one test's own loop, and 9,976 picture reads of 226 distinct pictures.
- `pytest-xdist` added, at `--dist load`, measured against `loadfile` and `loadscope` over three passes each.
- **The narrative is out of the package.** 411 marker occurrences across 159 files, and 221 references to the 3.0 fork across 138 more, are down to four -- all of them data rather than history. Every rule, trap and measurement they carried is kept, restated in present tense. The export is byte-identical across all 305 files touched.
- `tests/test_logic.py::TestSaveIndexAnnotation::test_it_runs_as_part_of_annotate` passed only in company: its fake overrides directory was missing a file `annotate()` reads. Fixed; the class now passes alone.
- `standards/coding_style.md` and `MASTER_STATE.md`'s dispatch template both changed, since they are what produced the weight in the first place.

## 4.45.0 — 2026-08-30

- **The rule is the address.** Every changed rule now prints under its edit
  bullets with the changed parts marked where they sit, folded in a `<details>`.
  **23 of 23 edit bullets on 1.20b → 1.20c carry an address**; none did before.
- The marks go on the text, not down a gutter: **removed struck through, new
  bold, changed italic**, with colour added as a `<span style>` the emphasis
  survives without. GitHub strips `style` and keeps the tags, so nothing is ever
  invisible in any renderer. Spans are cut from the original strings by character
  offset, so the text is the build's own spacing.
- A `<pre>` block and **not** a fence. A fence renders no emphasis, and outside
  one a rule's own characters — `Have_ban_i`, `"GODSHARD_SET"`,
  `save.OptionsListAccount[484]` — are markdown syntax.
- **`9 times` became `in 9 places`, counted off the marking.** The number and the
  marks a reader counts are one computation. `BoatUpgCostQty` has three cost
  branches and a ternary the compiler writes three times; nine cannot be
  collapsed to three by counting anything structural, because the third branch is
  shaped differently — so the count says places and the rule shows all nine.
  Where the marking has no run that is the fragment, **no count is printed**.
- One path where there were two. The `MarkedLine` gutter and its ```` ```diff ````
  fence fired **zero** times on this patch and are gone.
- The app's template rendered no `edit.beneath` at all, so a branch edit showed
  its reading and dropped its reads while the other two renderers showed them.
  All three now agree, and the sentence they print is assembled once.
- **`exported/<version>/new/`** — what a patch brought, read off the four
  comparisons that already ran rather than computed again. 1.20c: 79 pieces of
  art (**73 with no display name**, shown by internal name), 1 logic rule, 1
  companion, 3 item definitions, 2 slab items, 0 new sections. Sprite sheets are
  answered even when the answer is none.
- The art is copied in and **not published**, on the maintainer's call:
  `latest/`'s own copy already skips any folder called `images`, and `.gitignore`
  now says so too. `index.md` and `new.json` travel with every name, count and
  size.
- **Two defects Task A43 found are fixed.** Bare `logic` resolved the installed
  build instead of the newest capture and then hunted `sections/<hash>`; its
  error suggested a command that would have made that permanent. And
  `sections-diff 1.20b 1.20c` printed `1.20a -> 1.20c`, reading its labels out of
  the manifest's provenance. A manifest recording a version that is not its own
  label now says so on the report — `sections/1.20a/` records itself as a bundle
  hash, and nothing else would have told anybody.
- **`format: false`, measured not judged.** Nothing under `models/`, `repos/` or
  `core/export/` was touched, and the archived `_rules.json` on both sides of the
  pair is byte-identical — `archive/` is committed and `git status` is clean.
- **Task A46 folds into Task A44** (decision 94), because they collide rather than
  because both are tidying: **49 of the 80 files in `tests/` carry the narrative**
  the docstring sweep strips, and the suite half restructures `tests/`.
- Measured for the suite half: **2,173 tests take 213s and 1,931 of them take
  34s.** One test parametrises over all **50 captures** (~57s, **+1.1s every
  patch day**) and its docstring calls that growth a feature -- it was written
  when the archive held one capture.
- `pytest-xdist` approved, on 24 cores. The rule that follows: **parallelism is
  lossless and sampling is lossy, so parallelise first and only sample what is
  still slow.**
- One constraint covers both halves: **remove the weight, keep what it was
  carrying.** Nothing is deleted until it exists somewhere else, and nothing is
  made faster by making it assert less.

## 4.44.1 — 2026-08-30

- Task A45 absorbs the two defects Task A43 found and was told not to fix: bare
  `logic` resolves the installed build by hash instead of the newest capture, so
  Rule 4 is implemented in five commands of six; and `sections-diff 1.20b 1.20c`
  prints `1.20a -> 1.20c`, the right comparison under the wrong name.
- Board tidied: the value check reads **973 of 1,070**, not the 865 it carried
  from before Task A37; a duplicated counters line removed; Task A44 unblocked.

## 4.44.0 — 2026-08-30

- **1.20c captured, and named by the code rather than by hand.** `update` with no
  `--version` printed *"named 1.20c: the build states 1.20, which is already
  captured, so this is the next hotfix of it"* -- decision 174's first live
  firing. 50 captures now, 1.00 to 1.20c, every one with its bundle and its pak.
- **Decision 96's format warning fired on a pair that mattered**, for the first
  time since it was built: 1.20b at `formatVersion 3` against 1.20c at `5`. Both
  readings were run and compared block by block. **The logic diff reported 247
  changed rules; re-derived it reports 20.** Data and assets came out
  byte-identical between the two readings, so the whole contamination was Tasks
  33 and 37's rendering changes and none of it touched a model's shape.
- **What the game actually changed:** 0 new sections, 0 removed, 0 newly failing;
  6 sections resized; 16 of 150 repositories moved; 1 rule added, 2 removed, 20
  changed; 79 new assets, 30 redrawn, 0 removed. A new event -- High Low for
  Buried Treasure, Baskets for Coolers -- a new companion, **Verminous**, and
  **Ricecake** promoted out of *"not officially in the game and may never be"*.
- **Rule 4's first live test found a defect in half of it.** Bare `export`,
  `validate`, `images` and `sprites` all pick the newest capture and say so; bare
  `logic` exits 2, because `resolve.bundle_for` never asks the archive when no
  label is given. **Reported, not fixed.**
- **`sections-diff` prints a build nobody typed** -- `1.20b 1.20c` answers
  `Sections: 1.20a -> 1.20c`, off the manifest's provenance string rather than the
  label. **Reported, not fixed.**
- Counters re-measured on 1.20c: **41,354 rows** across 150 repositories, 314
  sections, 18,390 assets (5,258 named), 1,069 rules across 57 logic functions,
  32 export problems, `_customBlock_` 57 of 237 covered, 2,165 tests passing.
- Added Task A44: the package narrates its own history where it should state its
  own behaviour. 6,808 comment lines carry 292 `decision N` references, 51 task
  numbers, 40 dates and 34 mentions of the maintainer.
- The constraint that makes it safe: **nothing is deleted until it exists
  somewhere else.** Several tried-and-failed facts live only in a docstring, and
  those are the highest-value lines in the codebase.
- `standards/coding_style.md` changes in the same task. Its current wording --
  *"a comment that records a rejected option is worth its lines"* -- is what
  wrote all 292, and leaving it means the narrative regrows.
- Added Task A45. On 1.20b -> 1.20c the changelog produced 12 edit bullets across
  8 logic pages and **not one** of them says where the change is; the diff-fence
  colour path, which already works, fired **0 times**.
- `Sailing.BoatUpgCostQty` reports an edit *"9 times"* where the game made
  **three** changes -- three cost branches, each a ternary the compiler writes
  three times. A number true about the rendering and false about the game.
- Also scoped: `exported/<version>/new/`, somewhere to go and look at what a
  patch brought -- 79 new assets on this one.

## 4.43.1 — 2026-08-30

- Added Task A43: the first patch since the layout move, the CLI rules and the
  logic rewrites. Measured first -- the new build states `v1.20`, so Rule 3
  should name it `1.20c` with nothing typed, and the worker has an answer to be
  wrong against.
- Named the trap: every capture is `formatVersion 3` and the code is `5`, so
  this is decision 96's first real firing and a plain changelog will report
  Tasks A33 and A37's own rewrites as the game's.
- Task A42 gets a board row. It was raised and run without a brief, so the row is
  the only record it happened.

## 4.43.0 — 2026-08-30

- The app shows a **real progress bar** where a real count backs it. It is
  driven by parsing the command's own streamed output, so the terminal and the
  page read the same number and nothing was added to the CLI to feed the
  browser. A test lifts the pattern out of the template and feeds it real
  output, so the two cannot drift apart silently.
- A design system built on the eight existing colour tokens rather than
  replacing them: a type scale, spacing on a 4px grid, focus and hover states,
  and a **dark theme that follows the OS setting**.
- **The game's art keeps a light plate in dark mode.** Its sprites are drawn for
  a light canvas and many are dark line art on transparency, and the view that
  shows them exists to decide whether a picture was redrawn.
- Command forms are stacked fields -- name, control, help -- instead of three
  columns of a table, so the input is the widest thing on its row rather than
  the narrowest, and a focused field looks focused.
- The navigation marks the page you are on, sub-pages included.
- **A run strip on every page**, showing what is running and how far along.
  One run at a time is enforced across every tab and the terminal alike, so a
  run started anywhere now shows up everywhere rather than surfacing as a
  refusal you could not have predicted.
- Long tables keep their tight rows and gain sticky headers, so a 500-row view
  still says which column you are reading.

## 4.42.0 — 2026-08-30

- The package top level is now the three folders a person adds to -- `models/`,
  `repos/`, `overrides/` -- plus `reports/` for what the tools write and `core/`
  for all the machinery. Eleven packages moved; nothing was flattened or
  rewritten on the way.
- `tools/` is five subpackages grouped by what each module reads: `checks/` (15
  modules, the bulk), `assets/`, `saves/`, `port/`, `reports/`.
- `docs/` is the manual and nothing else: three hand-written pages plus a
  generated `commands.md`. The eleven tool-written reports moved to
  `idleonwikibot/reports/`, with a README saying which tool writes each.
- **One word per concept across the whole CLI.** `--version` is always which
  build; a pair of builds is always two positionals; an explicit input file is
  always `--bundle` or `--pak`. `--label` is gone.
- **`--version 1.19` now reads the archived 1.19 bundle**, rather than naming an
  output directory while parsing whatever Steam had installed. A label the
  archive does not hold warns unmissably and falls back.
- **Nothing is named by hand any more.** Bare `update` hashes the installed
  build, reports it if it is already captured, and otherwise reads the build's
  own stated version out of `RANDOlist` and letters a hotfix itself. Measured
  across the whole archive first: 49 captures, 21 stating their label exactly,
  28 agreeing via a hotfix suffix, none silent and none ambiguous.
- The CLI had been saying for months that the game does not state its version and
  a name must therefore be supplied. It was false in nine places, and all nine
  are corrected.
- On the read side `--version` is optional and means the newest capture, in build
  order, and every command says which build it chose and which file it read.
- New `commands`: every command, what it does and what it needs, printed or
  written to `docs/commands.md`. Generated off the real parser, so it cannot
  drift from the CLI it documents.
- New `new-repo`: writes a model, a repository and a test for one section,
  pre-filled from row 0 of the real data with each cell's value beside the column
  it binds. Types are left as a marked decision rather than guessed.
- `export`, `images` and `sprites` show progress bars backed by real counts --
  150 repositories, 14,914 pictures, 219 sheets. Every other long command names
  the step it is on, because nothing else has an honest denominator.
- The captures table is 21 releases rather than 49 flat rows, buttons look like
  buttons, the destructive path says what it is before the typing, streamed
  output tells an error from a progress line, and `--version` offers the archived
  labels instead of an empty text box.
- **Fixed: the rule and data browsers were opening on the oldest build in the
  archive.** They read capture order where they meant build order, and capture
  order has run newest-first since 48 builds were recovered in one afternoon.
**652 files across `repo/`, `list/` and `ts/`, byte-identical, no file gained or
lost.** Moving a module and renaming an argument cannot change the data, and this
confirms nothing else did either.

## 4.41.2 — 2026-08-29

- The last three context files compacted, held back while Task A37 was writing to
  them. `context/` is **443,405 -> 217,734 bytes**, 51% off, roughly 56,000
  tokens a worker no longer reads.

## 4.41.1 — 2026-08-29

- **Task A41 folds into Task A40** (decision 94). Both are cleanup and both move or
  rewrite `cli/`, `app/`, `tools/` and `logic/`; a rename colliding with an edit
  is the worst merge this repository can produce, so they could never have run in
  parallel. Three parts now, ordered layout -> CLI -> app, because the move is
  mechanical and doing it first means every later edit happens once.
- `context/decisions/logic.md` compacted, 65,341 -> 26,988 bytes. Chains that
  moved more than once are stated as chains -- 46 refined by 51, 163 corrected by
  Task A26 -- because the movement is the lesson.

## 4.41.0 — 2026-08-29

- The page-against-bundle value check runs **973 of 1,070 rules**, up from 865,
  and all 973 agree; **0 disagreed at any point**. Eight read-spelling
  conventions the two sides did not share: the `str(x)` cast (24 rules), a
  method call keeping its receiver (24), the engine's own class registrations
  (22), `x.indexOf(y) != -1` as `y in x` (14), five smaller ones together (11),
  `while cond:` (6), a counted loop's span note (6) and `e++` (1).
- A loop the range idiom cannot count now says `while cond:` instead of
  `for (cond):`, which named no variable and walked no sequence on a page that
  is otherwise Python-shaped. 31 rules. No construct is added to the statement
  runner -- a `while` becomes the same loop a `for … in range` already becomes.
- `!x` is rendered `not x` and a counter step alone on a line is rendered
  `e += 1`, so the page uses one spelling for each idea rather than the
  compiler's alongside its own. 4 and 17 rules.
- An index annotation no longer carries a character that ends an argument, so
  `Talent(1, 289 = WOAH, THAT WAS FAST!)` stays inside the argument it
  annotates.
- Our rules against the game's own functions: **1,530 agree, 14 differ**, up
  from 1,527 agree.
- The 97 rules the check still cannot run are named and grouped rather than
  counted: 32 name different reads on the two sides, 32 build an object and push
  onto it, 21 render an assignment or a comma effect inside a condition, 5 never
  return, 4 spend the statement budget and 3 fail on a real value.

## 4.40.2 — 2026-08-29

- Task A37 has a dispatch prompt. It was raised by Task A35 as a brief only, and
  a brief without a prompt cannot be dispatched.
- Task A40's prompt body was Task A35's, copied and never retailored: it told a
  GUI worker to read `docs/save-slots.md` and not to commit the account's save.
  Rewritten against the app.

## 4.40.1 — 2026-08-29

- **Two tasks were numbered 37.** Task A35 raised "the rest of the statement
  language" as 37 while the GUI brief was being written under the same number;
  neither worker could see the other. The statement-language task landed first
  and keeps 37, and the GUI task becomes **40**.
- Tasks A35, A36, A38 and A39 filed to `done/`, and the board's links follow them.
- Build state re-measured at 4.40.0: **2,092 tests** passing, `ruff` clean,
  `mypy --strict` clean over 534 source files.

## 4.40.0 — 2026-08-29

- `harness/` runs the game's own compiled functions in Node, over a real cloud
  save, with no game running and no account involved. **237 rule functions
  reachable**, against the 57 the deciphered corpus covers.
- One line is spliced into the bundle -- an `eval` accessor -- and where it goes
  is found by the parser: the nearest enclosing function that *declares* the
  object a rule function hangs on.
- `python -m idleonwikibot.tools.harness_oracle` validates the harness against
  431 answers recorded from a live client. **130 of 353 reproduce one exactly**;
  the other four outcomes are counted and named rather than hidden.
- The developer's caches are warmed by running the batch twice, so the game's own
  rules fill them from the save. Nothing here writes a cache.
- `python -m idleonwikibot.tools.rules_against_the_game` puts our deciphered
  rules against the game's own functions over one real save: **1,527 agree, 14
  differ across 5 rules**, 337 rules compared. The first real test the corpus
  has had.
- Two fidelity defects found by it, both in the evaluator: `asNumber` belongs in
  the arithmetic and not in the read (`Holes.BuildCost` returned 50 where the
  game returned 6), and `==` is JavaScript's rather than Python's. The
  page-against-bundle check is unchanged at 865 of 1,070, zero disagreements.
- The CDP route the brief was built on was written and deleted: the handle it
  needs (`__idleon_cheats__`) appears zero times in the shipped bundle, and a
  live client cannot be put in the suite. `websocket-client` came and went with
  it; the dependency set is four again.

## 4.39.1 — 2026-08-29

- Added Task A37: the app's whole styling is 68 lines and it shows. Progress bars
  only where a real count exists, and six named awkwardnesses.

## 4.39.0 — 2026-08-29

- Four real cloud saves and 431 of the game's own recorded answers are committed
  under `outside_data/`, with a README saying what each set can and cannot prove.
- `save/` reads a save through the game's own key table: 775 of the newest
  save's 797 keys placed, and the 22 that are not are named.
- A save is dated by its own clock and tied to a build by the `GameVERSION` that
  build refuses to start against. Across all 49 archived builds those numbers
  rise strictly with the hand-assigned labels, which is an independent check on
  49 labels nothing else could verify.
- `docs/save-slots.md` reports **148 refutations first**: 138 slots the writes
  call flags hold something else, 10 it calls counters hold text. Nothing is
  named from a save value, and nothing is promoted to `confirmed`.
- 742 of the 848 slots the game reads and never writes now have a real value
  beside them, which is the ceiling no code moves.
- A length correlation prints only where the container's name and the section's
  share a word: 6 save slots of 78 size matches, and 3 rows of 46 in
  `docs/unknown-indexes.md`. A number prints in full and a string only by its
  shape, because some of them carry other players' account names.
- The value check runs the rules that are more than one expression:
  **865 of 1,070 rules run on both sides and every one agrees**, from 668.
- `python -m idleonwikibot.tools.oracle` checks our rules against the game's own
  answers: **87 agree, 2 disagree**, and both disagreements rest on save state
  recorded 16 hours before the save was taken.
- `python -m idleonwikibot.tools.absurdity` runs every rule over the real save
  and judges the answer: 1,661 runs judged, 2 flagged.
- `docs/questions-for-the-developer.md` gains a fifth question -- the 11 keys a
  real save carries that the game's own save routine never writes.

## 4.38.2 — 2026-08-29

- Task A35 Part C gains the oracle: 431 of the game's own `callFunction` answers
  already on disk, 283 checkable against rules we have.

## 4.38.1 — 2026-08-29

- Tasks A35 and A36 merged: one save loader, one question round, three parts.
- Three of their open questions answered by measuring the saves.

## 4.38.0 — 2026-08-29

**Format version 4 → 5.** The shape of the exported data changed, so a comparison spanning this release reports our own models as the game's until the older capture is re-derived.

- **A loop that stops early reads like one.** The compiler writes "walk until
  this stops being true" as a counted loop with the guard welded into its own
  condition and a second name shadowing the counter --
  `for (i < N and (n = i++, keep_going))`. `n` is the counter; `i` is only its
  successor. **8 rules** now read as a range with an `if … break`, and the
  statements the comma list runs each pass are kept, in order, above the break.
- **`_` is not a variable name.** It means "I am not used" to every Python
  reader, and **267 lines across 43 rules** read it after assigning it. It is
  `temp` -- named after what it is, a scratch register the compiler reuses for
  a different thing each time, and not after any one of them.
- **Negating a comparison flips it.** `if not save.Sushi[5][index] >= 0` is the
  machine's negation and nobody means it; the page says `< 0`. A compound
  condition still takes a `not`, because flipping the `<` inside `a < 1 and b`
  would claim something the game never says.
- **A constant is written out exactly.** `FarmingStuffs.NextCropChanceDENOM`
  tests `6942e-8` and the page said `t == 0.000069` -- not a tidier spelling but
  **a different comparison**. `Spelunk.AmberDenominator` returned
  `1000000000000000042420637374017961984` where the game writes `1e36`. One
  cause for all three rules: a six-decimal format that rounded anything finer
  and invented digits for anything larger.
- **An apostrophe in the game's own prose stopped eating the line.**
  `AchieveStatus(235 = Zero G Scorin')` was read as an opening quote, so every
  bracket after it went uncounted and the layout gave up.
  `ArbitraryCode.MonsterCash` was **992 characters on one line** because of it,
  and `SkillStats.AllSkillxpz` 844. Both are 86.
- **A long value breaks where the game joins it** -- at `then`, at `and` and
  `or` inside a bracket, and at the questions of a condition standing as a
  value. `RunCodeOfType.AllowUI` asks fourteen questions and printed them on one
  line of 728 characters. Lines over 120 characters after layout: **128 to 91**.
- **The page stopped claiming a write the game never makes.** `(e = D).h.X = v`
  came out as a chain, which the peephole split into a write to `e` -- and once
  the temporary resolved, into `cache.DNSM = v`, a claim that the whole cache
  had been replaced by one value. **12 rules** said it.
- **A cache probe says what the game is asking again.** Nine had drifted to
  `"K" not in cache.DNSM`, where the rule means *has this been worked out yet*.
  Probes reading `is set` / `is not set`: **45 to 80**.
- **Three new checkers, each asking a question the last one could not.**
  `against_bare` asks whether every name the game uses is still on the page.
  `against_bare_numbers` asks the same of every constant -- **0 missing of
  1,070**, and it is what found the three wrong constants above.
  `against_bare_arithmetic` counts the operators -- **13 rules of 1,070 differ
  and every one was traced** to a decision already taken, so no page adds where
  the game multiplies. `against_bare_values` **evaluates**: both sides under the
  same random values, thirty environments each. **668 rules agreed every time
  and none disagreed.** The 402 it cannot run are reported as unchecked, never
  as agreeing.
**How the `format` flag was measured.** The same capture rendered by `main` and
by this branch: the keys are identical and 54 rules changed text, of which
**15 still differ once compiler names are masked**. Those 15 cannot be compared
across the boundary without re-deriving, which is what the flag means. The other
39 are the `_` to `temp` rename being absorbed by decision 40's masking, which
is `temp\d*` joining `index\d*` in `diff.canonical.MINIFIED` and is the whole
reason a rename cannot masquerade as a change the game made.
**Left for the architect.** The release itself. `docs/unknown-indexes.md` is not
regenerated -- `tools.index_atlas` needs a 3.0 tree this machine does not have,
so the 41 slot labels this branch stopped printing will appear on its next run;
the code path is pinned by tests instead.
- Branches cleaned, board remeasured at 4.37.0, finished briefs archived.
- Tasks A35 and A36 unblocked: four real cloud saves exist and their location and
  discriminating power are written into both briefs.

## 4.37.0 — 2026-08-29

**Format version 3 → 4.** The shape of the exported data changed, so a comparison spanning this release reports our own models as the game's until the older capture is re-derived.

- **Every rule this project shows now goes through one layout.** The 1,070 rule
  pages, the app's rule browser and the changelog block used three different
  renderers, and the pages had the worst of it: the longest line on a rule page
  was **3,552 characters** and the rule browser printed the formula raw. One
  read of the game to a line, with the width as a backstop. Rules with a line
  over 120 characters: **329 to 155**, median longest line 76 to 65.
- The compiler's associativity brackets are gone from a shown rule. `A + B + C`
  is written `A + (B + (C))`, so a 21-bonus sum arrived with 21 closing brackets
  stacked on its last line. The sum's own bracket stays -- `1 + (A + B)/100` is
  not `1 + A + B/100`.
- A bracket that opens on a line now closes on a line, and a call's arguments
  break at the comma. 55 lines across the archive had a bracket closing
  somewhere invisible.
- **Nothing the layout does changes what a rule says**, and that is measured:
  of 1.20b's 1,070 rules, 653 are a single expression and **all 653 parse to the
  same expression afterwards**. `ResearchStuff.ResearchEXPmulti` and
  `Minehead.CurrencyGain` were then read against the game's own bytecode token
  by token.
- **A data page says a repeated finding once.** `SlabItemSortRepo` reported
  1,514 changed rows and every one was `Order` rising by 1, 4, 5, 13 or 14 --
  fourteen insertions shifting every later item. `ItemRepo` was 1,509 of 1,518.
  Ten rows before a shift collapses, one line per constant, and the rows that
  changed for another reason are still listed. `ItemRepo` **820 lines to 127**,
  `SlabItemSortRepo` **818 to 82**.
- `AssetRepo` stops restating the assets comparison. 157 of its 171 changed rows
  were a picture's byte length, and all 157 are among the 175 that comparison
  reports as redrawn -- which finds 18 more, art repainted at the same size.
  Declared on the model, counted on the page, and the reader is told where they
  are reported.
- Three small ones on the logic side: `Talent(1, 237 = PIT O' PAGES)` no longer
  has a space in the apostrophe, `getbonus2(1, 238, -1)` no longer splits the
  minus from its number, and a bare `round` with its brackets cut off is no
  longer reported as a term.
- Change lines in the logic changelog carrying more than one term: **6 of 129 to
  4 of 144**.
- **A loop counter is called `index`.** The compiler numbers its locals with
  whatever letter is free, so the corpus was full of `for s in range(9)` and,
  worse, `for _ in range(5)` -- which says "I am not used" to every Python
  reader while the body goes on to use it. A counter over a range is an index,
  which is the one name in this package that comes from the code rather than
  from a guess. **129 rules**; the other 34 keep their letter because something
  after the loop still reads it.
- **A ladder of three arms or more is written out.** `Minehead.Button_uHave`
  chained 59 `?:` arms into a single line of **2,568 characters**; it is 118
  short branches now, longest line 204. **90 rules.** A choice between two
  values is still shown as one value.
- **An or-chain of equality tests is one question.** `Summoning.VaultUpgBonus`
  asked `t == 32 or t == 1 or ...` thirty times and now asks `t in (32, 1, ...)`
  once, keeping the game's order and its own duplicate `999`. **13 rules**, and
  the three chains left are refused because an arm of each asks something else.
- **A read spelled seventeen times gets a name.** `WeeklyBoss.TaskQTY` answered
  17 of its 26 questions with the same 87 characters and a different final
  index. Named once at the top after the container it reads --
  `PlayerDATABASE_entry` -- each branch is now `return PlayerDATABASE_entry.Lv0[1]`.
  **13 rules.**
- **A label that names five slots names none of them.** `WeeklyBoss.TaskQTY`
  reads `MapDetails` at 1, 53, 116, 158 and 205, and all five came out labelled
  `TaskQTY`. **41 labels across 12 rules** are gone from the pages, and the
  slots are asked about in `docs/unknown-indexes.md` instead.
- **Seventeen rules were being cut in half.** A comma list inside a condition
  was rendered as statements, putting a newline inside the condition's own
  brackets -- `for (i < round(...) and (n = i++` on one line and
  `save.Sushi[5][n] >= 0)):` on the next, neither of them balanced, neither of
  them anything a reader or a later pass could parse. **Unbalanced lines: 34 to
  0.**
- **One spelling for a condition.** `WeeklyBoss.TaskQTY` asked the same question
  26 times and bracketed it for the first 17, because a real `if` arrives
  unbracketed and a ternary arrives wrapped. **172 bracketed conditions, none
  left.** That exposed a bug in the comparison itself: `unbracketed` deleted the
  bracket character and welded its neighbours, so ten rules differing by exactly
  one bracket were reported as changed -- inside the function whose purpose is
  that they compare equal.
- **Nothing above drops anything the game does, and it is measured.** Every
  `_customBlock_` call, `getGameAttribute` read and string literal is taken off
  each branch's own parse tree and looked for in that branch's rendered text:
  **0 missing of each, across all 1,070 rules.**
- Rules with a line over 120 characters after layout: **171 to 129**.

## 4.36.0 — 2026-08-28

- The walking GIFs no longer stutter. The frame at `DeathFrame - 1` is the walk
  loop's repeated closing frame -- pixel-identical to the frame at `MovingFrame`
  on 170 of the 219 sheets -- and the game shows it in neither the walk nor the
  death. Walking now matches `IdleonSprite` on 98 of 102 animations, from +1 on
  98; the death is unchanged at 111 of 114 and the idle at 94 of 114.
- A death fades over six dissolve steps and then an empty frame, which is what
  the code's own comment had always claimed. Rat's death reads
  693, 564, 470, 349, 218, 125, 0.
- `changelog old new` writes its pages into `generated/exported/<new>/` instead
  of writing nothing. `--markdown DIR` sends them elsewhere, `--no-markdown`
  suppresses them, and a re-run replaces that capture's pages rather than
  merging into them.
- `update` refreshes the committed `generated/exported/latest/` from the capture
  it just wrote -- a real copy, `images/` excluded, replacing rather than
  merging. 720 files and 54 MB, 0.6s.
- "The build before this one" is now read from `overrides/versions.toml` rather
  than from capture order, which stopped meaning anything when 49 builds were
  recovered in one afternoon. A bare `changelog` reported `1.00a -> 1.00`; it
  reports `1.20a -> 1.20b`.
- Changelog pages backfilled for 1.19, 1.20 and 1.20b.
- The logic changelog reads one term to a line. **30 of 96 change lines carried
  more than one term on 1.19 -> 1.20; 6 of 129 do**, and the worst line went from
  22 terms to 3. Rules shown whole fell from 9 to 7.
- A rule the term matcher cuts through is now read off its own wrapped line
  diff, pairing each changed line with the near-identical line it rewrote.
  `KillPerKill` and `RooCatchFishQTY` stop claiming the change could not be
  isolated, and `DamageDealed.Max` reads
  `Added Companions 170 (Magician Grub), as a multiplier` where it printed two
  200-character lines.
- Compiler renames are masked in the whole-rule diff as well as the term one.
  11 of 34 changed lines on that pair were `o` becoming `_`.
- A balanced fragment that is half a branch -- `if X >= 1 then 1e21 else` -- is
  no longer reported as a term. 52 such fragments across the archive's 48
  adjacent pairs; the 13 that are a whole clause are parsed, and one names its
  condition and lists its reads a line each.
- The compiler's associativity brackets are dropped where a rule is shown whole,
  so a 21-bonus sum reads as 21 lines rather than 21 closing brackets stacked on
  the last one.

## 4.35.1 — 2026-08-28

- Board refreshed at 4.35.0: Tasks A31 and A32 done and archived, 49 captures
  recovered, twelve merged branches deleted.

## 4.35.0 — 2026-08-28

- Every capture carries a signpost: a file named after the version, `1.20.md`,
  beside its artefacts. The archive stays keyed by the bundle hash, so renaming
  a build still moves no archived byte -- it moves a few hundred.
- `generated/sections/` and `generated/exported/` are renamed from hashes to
  version numbers at the end of the naming pass. Each directory is identified by
  the hash in its own `_manifest.json`, never by what it is called.
- `MapDataRepo` guarded the world index and not the map index, five lines apart
  in the same loop. `MapAFKtarget` outruns `MapName` on builds older than about
  1.05 and reaching past the end raised `IndexError`, which ended an unattended
  sweep at its 28th build. It reports and skips the row now, and 18 captures
  that had 13 repositories have 136 to 139.
- 49 builds recovered from Steam and captured, `1.00` through `1.20b`: every
  manifest published between 2025-11-06 and 2026-08-25.

## 4.34.1 — 2026-08-28

- `recover --run` and `sweep` read the Steam account name from
  `$IDLEON_STEAM_USER` when `--username` is not given, so it need not be typed
  and is not stored anywhere in the package. There is no default account: one
  that belongs to somebody else should not be reachable by cloning. The password
  rule is unchanged and stricter -- there is no password argument.

## 4.34.0 — 2026-08-28

- `sweep` no longer takes its window from a date. It walks the depot's history
  newest first and stops at the first build whose `RANDOlist` states no version,
  which is the edge of the era the game names itself in. A date was a guess
  about where that edge is; the banner is not.
- A build that states no version is not captured. It is asked before anything is
  exported or deciphered for it, so the edge costs a download and an extract
  rather than four minutes of work that is then thrown away.
- `--years` survives as an optional bound for a run somebody wants to keep short.

## 4.33.0 — 2026-08-28

- A capture records the Steam depot manifest it came from, in `versions.toml`
  and in the register. The hash says which build a capture is; only the manifest
  says where to get those bytes back, and it is what lets a long fetch resume.
- `sweep` walks the depot's history oldest first -- two years is 99 of its 225
  manifests -- capturing each build under its hash and naming the whole run in a
  second pass. A build states its release and not its hotfix, so a label is a
  fact about an ordered run rather than about one build.
- An `app.asar` handed to `extract` as the bundle is opened rather than hashed.
  Hashing the container files a real build under an identity nothing else will
  ever agree with; it did, and a recovered `1.20` was reported as an unknown
  build for it.
- A capture with no label now reaches the register. It used to write every
  artefact, its bundle and its pak, and leave no row saying they were there.
- A capture records the release its own data states, so the naming pass no
  longer reads it out of `generated/`, which is scratch.
- `false` in the version table reads back as nothing rather than as the truthy
  string `"False"`.
- Three builds recovered from Steam and captured complete: `1.20`, `1.20a` and
  `1.20b` of 25 August 2026. `1.20`'s bundle had been lost and is back.

## 4.32.1 — 2026-08-28

- **`recover --run` finds steamcmd where people actually put it.** It ships as a
  zip with no installer, so unzipping it leaves nothing on `PATH` — and the
  finder only asked `PATH`, so it would have reported steamcmd missing while it
  sat in `C:\steamcmd`. It now tries the conventional locations too, and
  `--steamcmd <path>` always wins, because a convention is not a rule.
- When it is genuinely absent the refusal says how to install it, in four steps,
  and says why typing `steamcmd` does nothing.

## 4.32.0 — 2026-08-28

- **`recover --run` fetches one build with steamcmd**, so the downloads can run
  unattended after a single interactive login the maintainer performs. Logging
  into the Steam client does not help: its console is a tab in the GUI with no
  stdin. `steamcmd` caches its session, so the password is typed once, by a
  person, and never appears here — `steamcmd_argv` has no password argument.
- It refuses rather than improvises: it will not install steamcmd, and without a
  username it says so. A cached session is a credential, and that is said out
  loud rather than left to be discovered.
- One build per run, not a sweep. Whether Steam still serves a pruned manifest
  is untested, and a sweep interrupted partway would give the build after the
  gap a missing build's letter.

## 4.31.0 — 2026-08-28

- **A build nobody can name with certainty is captured under its hash.**
  `capture(label=None)` writes no row in `overrides/versions.toml`, so the table
  keeps meaning "a person has said what this build is called". The reading side
  needed no change: `VersionEntry` already fell back to the short hash, and such
  a capture shows as `25daf0ee63c5` until `archive relabel` names it. Its stated
  version is still read and reported — that is the evidence that decides what to
  relabel it to.
- **The recovery sweep runs oldest to newest, and that order is what names the
  builds.** A build states its release and not its hotfix, so `1.20` and `1.20a`
  both say `v1.20`; in order, the first build stating a release *is* that
  release and the next is its `a`. `within_sweep` sorts rather than trusting its
  caller, because the order decides a name rather than a presentation. A pruned
  build is a gap that would give the next one the missing letter, so a run that
  cannot fetch something says so.
- **A sweep goes back about a year** — older builds are a different game, the
  developer having renumbered after 2.52. `--days` moves it per run.

## 4.30.0 — 2026-08-28

- **`recover` finds a lost build's Steam manifest id, and never downloads
  anything.** The brief said the local depot cache was empty; measured, Steam's
  own cache beside the client holds **667 manifests, two of them for Idleon's
  depot** — the installed build and one from six hours earlier that this machine
  no longer has. That older id is what a download is asked for by, found without
  asking SteamDB. Which build it is cannot be read from the manifest, so it is
  reported as an id and nothing more; the hash decides after a fetch.
- The fetch is `download_depot` in the Steam client's own console, against the
  session already logged in there — nothing installed, no credential typed
  anywhere new. `recover --manifest <id>` states the command, where the download
  lands, and how to identify what arrives. It runs none of it.
- **A build states its own version, and a capture now checks it.** `RANDOlist`
  carries the release banner and the banner names the version —
  `Summer_Event_v1.19`, `Royal_Guardian_v1.20` — and nobody had looked. Found by
  shape, never by index: it sits at row 61 of 115 and moves. `capture()` refuses
  a label the build contradicts, since the archive is committed and has no
  second copy; a hotfix suffix agrees, because `1.20a`'s bundle states `v1.20`
  and correctly. A build whose data names no version is captured and reported —
  an absence is not a disagreement.
- **A capture's label is a release, then `a`, `b`, `c`.** The first build of a
  release carries no letter; every one after takes the next. All seven labels
  already recorded fit, and `1.20` already held exactly `['', 'a']`. The shape is
  enforced where labels are recorded and refused rather than corrected; the
  sequence is offered and not enforced, because the archive lost six of its seven
  captures and `1.20a` is held while `1.20` is not.

## 4.29.4 — 2026-08-28

- **A rule's `inputs:` header lists what that rule reads.** The parameters come
  from the enclosing dispatch function, so every branch of
  `_customBlock_Breeding(e, t, i, s)` inherited all of them whether it touched
  them or not: measured, **1,303 of 1,947 declared names never appear in their
  rule at all**. The header now lists **594**, and **493 of the 975 rules print
  no `inputs:` line** rather than an empty one.
- A name the rule writes before ever reading was never the caller's argument and
  goes silently -- `Breeding.ShinyBonusS` showed `t` as an input and as
  `for t in range(4)`, and its real input is `i`. A name read as the input and
  *then* reused stays and says so: `inputs: t (read, then reused as a counter)`,
  33 of them, because `DungeonCalc.RNGdropID` branches five ways on `t` before
  turning it into a counter.
- **The suite's shared decipherer was annotating today's bundle with the
  previous build's tables** -- the mismatch `cli/logic.py` refuses at the
  command line, running unremarked in `tests/conftest.py`. It surfaced as 17
  tests skipping with "game bundle not available" while the bundle loaded fine.
  Measured before repointing: all 17 pass against the archive's newest capture
  and not one asserts a 1.19 value. **1,681 passed with 17 skipped becomes
  1,698 with none.**

## 4.29.3 — 2026-08-28

- The 30 tests reading the real, installed corpus no longer hard-code `"1.19"`.
  A session-scoped fixture, `tests/conftest.py:newest_capture_label`, asks the
  archive for its most recent capture's label instead, so a future capture
  loss or relabel costs test data, not thirty broken tests.
- Every pinned number was re-measured against `1.20a` rather than adjusted:
  all of it held (World 6's row counts and field values are unchanged from
  1.19), so no assertion changed and none was weakened.

## 4.29.2 — 2026-08-28

- Task A26 Part B now covers `update` refreshing the committed
  `exported/latest/` — copied, not linked, and without `images/`.

## 4.29.1 — 2026-08-28

- Added Task A32: recover the lost builds from Steam by manifest, identified by
  hash and by the version the game states in `RANDOlist`.

## 4.29.0 — 2026-08-28

- `generated/exported/latest/` is committed and overwritten by each capture:
  one directory, and `git diff` on it is what the patch changed. Decision 141.

## 4.28.8 — 2026-08-28

- **A span now sits on the loop it describes, not on the read.** Task A27
  resolved a computed index to the slots a loop walks and wrote it onto the
  read, so `save.TowerInfo[9..17]` claimed a line reads nine slots when at one
  iteration it reads one. Measured: **all 24 span sites are inside a loop body
  and none outside**, so the read was the only place a span could appear and the
  only place it was wrong. The read is left as the compiler wrote it and the
  loop header carries `# walks save.TowerInfo[9..17]` -- 24 sites become 11
  notes across 10 rules. `#` appears nowhere else in the 1,070 rules.
- **The atlas records that two routes reached the same slot.** Task A24's write
  inference and its transcription agree on **106 of the 143 recorded slots**,
  disagree on 11, and 26 are never written at all -- computed on every report
  run and written down nowhere. Each entry now carries `corroborated_by`,
  `write_evidence` and `unmatched`, and `source` stays unblended because a name
  transcribed from another project is a different kind of claim from one read
  off the game's own code.
- **No new name was written in, and the measurement is why.** Of the write
  inference's 813 proposals, **508 have no name at all** and of the 305 that do,
  every English phrase comes from the transcription: the write route's own 162
  names are the *container the value was read from*, so `save.UserInfo[0]` --
  the player's username -- would have been printed `?OptionsList`.
- `overrides/save_indexes.toml` stopped claiming a proposed entry "never reaches
  the deciphered logic". Task A25 made that untrue; the header now says behind
  the flag only, marked only, and never in a capture.
- **One rule's temporaries no longer leak into the next.** The rewriter cleared
  its inline map with the assignment that filled it, so every candidate value
  was rendered through the *previous* rule's map: **19 of the 57 logic functions
  changed what a later rule said**. The corpus is now order-independent -- 0
  rules differ between two decipher orders, from 2 before.
- **A value is never substituted into an assignment's target**, which is a place
  and not a value. That is what printed
  `cache.DNSM.GrimoireTotLV + save.Grimoire[r] = …` -- an assignment to a sum.
  In statement position such a line is dead and goes; in expression position it
  stays, because there its value is what the expression evaluates to.
- **The inliner no longer inlines a value that steps a counter.** `h = t[u++]`
  and `_ = h` chain onto one increment, so substituting stepped it twice.
- Together: **55 of 1,070 rules change**, and `Summoning.GrimoireUpgTotal` --
  which rendered one way from the CLI and another in `_rules.json`, the second
  reading perfectly while saying the loop counter steps twice per iteration --
  now reads `for r in range(len(CustomLists.GrimoireUpg)):` with
  `+= save.Grimoire[r]` under it.

## 4.28.7 — 2026-08-28

- Step 2 of every prompt: a question shows one real input and what each option
  produces from it, plus a recommendation. Decision 139.

## 4.28.6 — 2026-08-28

- Task A29 gains part C: 595 write-derived save-slot proposals never reached the
  overrides file, so `--with-proposals` shows only the 143 transcribed ones.

## 4.28.5 — 2026-08-28

- Recorded why the save-key transcription stopped at 5 of 28: not a technical
  limit — 22 of 28 map cleanly — but the brief's framing. This round sweeps the
  reference exhaustively.

## 4.28.4 — 2026-08-28

- Task 4 gains a third counter: the save-slot atlas covers 5 of the 28 save
  keys `idleon-efficiency` names, leaving roughly 53 names untranscribed.

## 4.28.3 — 2026-08-28

- Task A29 gains part B: a span rendered inside a loop body says a rule reads
  nine slots when it reads one. All 15 spans are inside loop bodies.
- Task A27 archived to done/; prompt written for 29.

## 4.28.2 — 2026-08-28

- Corrected a finding Task A27 recorded a wrong diagnosis for, and raised it as
  its own task. The rewriter carries **one rule's temporaries into the next**:
  `rewrite()` clears its inline map with the very assignment that fills it, so
  `_collect_inlinable` renders every candidate value through the *previous*
  rule's map. Measured over the 57 logic functions, each in a fresh decipherer,
  **19 of them change what a later rule renders as**; two show it on the page.
  Both candidate fixes were built and measured, and neither is safe alone --
  the second returns an empty string from a handler used in expression position
  and leaves a line ending on a bare `or`. Documentation only: no code changed
  and the deciphered corpus is byte-identical to 4.28.1.

## 4.28.1 — 2026-08-28

- `logic --markdown` deciphered the whole corpus **twice** -- once for the pages
  and again for `_rules.json` -- while the comment above that call said
  "Deciphered once, then written three ways". Every per-run count a decipherer
  carries was therefore exactly double: the indexed-read counts Task A27 added,
  and Task A25's save-slot count, which is why `526 proposals` was recorded for a
  file holding 263. The records are now built from the rules the page loop
  already deciphered. The 60 pages, `_rules.json` and `_residue.json` are
  byte-identical before and after; only the reported numbers move, to the true
  ones.

## 4.28.0 — 2026-08-28

- `logic --with-proposals` now reaches input names as well as save slots.
  `overrides/logic_inputs.toml` gained a verdict and the twenty proposals
  `docs/logic-inputs.md` had been holding on its own; only a confirmed name
  prints by default, and a proposal is marked `?ninja`. A rule that assigns to
  its own input's letter is refused and said out loud, because there one name
  would stand for two values.
- A save slot is a **path** of any depth. `overrides/save_indexes.toml` takes
  `path = [11, 37]`, `index = N` still means `path = [N]`, and the annotator
  names every bracket independently, so `save.Holes[1 ?Villager levels][3]` is
  writable and a row name can no longer be printed over the slot inside it.
  The write and read finders walk the chain: **1,420 written slots, from 949**,
  471 of the new ones two or more deep. `docs/save-slots.md` is regenerated at
  813 proposals from 595 and says what moved.
- **`Holes[11]` is removed from the atlas.** It is read as owned jars, gloomie
  kills, golem kills, a dawg-den best score, three monument rounds, a challenge
  time and a cavren's layer, so no name belongs on the row; its nine slots are
  recorded at their own depth instead. `Holes[9]` is narrowed to the ten slots
  its name is true of.
- The engine's minified classes are printed as what the bundle calls them.
  Haxe writes `c.__name__ = "com.stencyl.behavior.Script"` for every class it
  emits -- **1,075 of them, and no letter bound to two** -- so `c.randomInt(1, 6)`
  is `randomInt(1, 6)`, `new l()` is `new StringMap()`, and `Utils`,
  `StringTools`, `FirebaseStorage`, `Engine`, `GameModel`, `ShapeReader`,
  `HxOverrides` and `ItemDefinitions4/5/6` keep a name. A receiver is resolved
  per site against the scope chain, so the eleven `u`s and five `t`s that are
  ordinary values are left alone. `n.__cast` is untouched.
- `Utils.contains(x, y)` reads `y in x` and `Utils.mapCount(x)` reads `len(x)`,
  both proved by reading those functions in the bundle. 94 rules stop listing
  engine machinery -- `randomFloat` in 20, `contains` in 15 -- in their Uses
  line as though it were a piece of Idleon.
- Two residue categories added **before** the fix, so both sides are measured:
  `engine-namespace` 95 rules -> 4, `engine-constructor` 14 -> 0. The five old
  categories had been reporting a corpus cleaner than it was by 49 rules.
- A C-style `for`'s initialisers are lifted above the loop, where they belong:
  the initialiser runs once, before the first test. `for (` headers that do not
  close on their own line: **183 -> 11**, and the eleven left are an assignment
  welded into the *condition*, which runs every pass and must not move.
  `uncounted-loop` 137 -> 77 rules, `post-increment` 127 -> 66, rules carrying
  any residue 257 -> 215.
- That fixed two renderings that were **saying something false**. A three-line
  header hid the counter's own initialiser, and the peephole folded it into the
  header: `ShinyBonusS` printed `0 < t`, a loop condition that never changes.
  And the adjacent collapse checked only the next statement for a use, so in
  71 rules it dropped the line that set a name while something later still read
  it. Both fixed at the source.
- An indexed save read now says which slots it walks:
  `save.TowerInfo[9 + s]` under `for s in range(9)` is `save.TowerInfo[9..17]`.
  25 spans across 10 rules, every one checked against the bundle by hand, and
  `logic --markdown` prints the four ways a read is left as it was.
- **The brief's premise for that last one was wrong, and the measurement is
  the result.** Of the 698 save subscripts whose index looks like a loop
  variable, **504 are the rule's own input** -- `t` 447, `i` 51, `s` 6 -- and
  only 62 are a loop variable with a derivable bound. `save.Ninja[floor(t)]` is
  one slot the caller chose. Naming the input is what makes those readable.

## 4.27.6 — 2026-08-27

- Tasks A27 and A28 merged into one logic overhaul: five parts, ordered
  cheapest-and-safest first, with the loop-header transform last and alone.

## 4.27.5 — 2026-08-27

- Added Task A28: engine identifiers leaking into the rendered logic (673 sites,
  most untracked by the residue count), and the mangled loop headers that make a
  rule unreadable even when every name in it is right (182 across 121 rules).

## 4.27.4 — 2026-08-27

- Task A27 also covers two-dimensional slots: 1,012 reads the atlas cannot key,
  and a check that the 16 existing `Holes` entries are not naming a row as a slot.

## 4.27.3 — 2026-08-27

- Task A27 also extends `--with-proposals` to input names: Task A25's flag reaches
  save slots only, so 20 proposed input names had no way to appear.

## 4.27.2 — 2026-08-27

- Task A27 scoped to every computed save index: all 539 classified into four
  groups, each with its own rendering.
- Corrected the count from 943 to 539 — the earlier pass swept in 263 literals
  carrying proposed names and double-counted nested brackets.

## 4.27.1 — 2026-08-27

- `logic --with-proposals` can now be combined with `--markdown`, on the
  maintainer's direct request -- it was refused outright in 4.27.0. Writing
  marked proposals into `generated/exported/<version>/logic/` now prints a
  `WARNING` naming the destination, since that is exactly what
  `archive capture` reads verbatim into a capture that can never be
  regenerated: regenerate without the flag before capturing, or a proposal is
  baked in for good.

## 4.27.0 — 2026-08-27

- `logic --with-proposals` shows a save-slot name nobody has confirmed yet,
  marked `save.OptionsListAccount[71 ?Dungeon XP]` rather than the confirmed
  shape's `[71 = Dungeon XP]`. Off by default; verified byte-identical against
  the installed build with the flag absent. Refused together with `--markdown`,
  so a proposal can never reach `_rules.json` or the archived pages.
- A run with the flag on reports how many save-slot names it showed and how
  many of those were proposed rather than confirmed.
- The test suite parsed the same 24 MB game bundle five times over, in three
  files. One session-scoped fixture (`tests/conftest.py:real_decipherer`)
  makes that one parse: the full suite went from 63.4s to 28.9-29.3s, measured
  across repeated runs.
- The five real-bundle tests are marked `@pytest.mark.slow` (registered in
  `pytest.ini`); `pytest -q -m "not slow"` runs the other 1,594 in ~18.5s. The
  full run (step 6, and CI) still runs everything -- the marker only changes
  what an opt-in filter chooses to run.

## 4.26.2 — 2026-08-27

- Added Task A25: an opt-in flag to render proposed save-slot names with every
  one visibly marked, and a session-scoped bundle fixture plus a slow marker to
  take the suite from 63 seconds to about 25.

## 4.26.1 — 2026-08-27

- Board swept at 4.26.0: Tasks A22 and A24 done and archived, branches deleted.
- Verified both against their acceptance criteria rather than their commits.

## 4.26.0 — 2026-08-27

- The numbered save slots can be named again. `extract/writes.py` collects every
  write to a `save.<attribute>[n]` as an AST node -- the assignment, its
  right-hand side and the function it sits in -- and `tools/save_slots.py` ranks
  what that is worth into `docs/save-slots.md`. **8,077 writes across 949 slots,
  595 of them proposed**, against the 22 writes the deciphered rules corpus holds.
- The ceiling is reported rather than implied: **368 slots are written only with
  constants** (282 of those only ever 0 or 1) and cannot be named this way, and
  **648 more are read and never written**, which this method cannot touch at all.
- The cloud save's key table is extracted as a new section, `_savekeys.json`:
  **175 entries across 174 keys**, read out of the game's own serialiser. This is
  what says `OptLacc` is `OptionsListAccount`, and it is measured rather than
  inferred -- the game states it.
- **135 save-slot names transcribed by hand from `idleon-efficiency`**, each
  citing the file and line it came from. 110 of them are also reached by a write
  here, which is two independent routes to one answer; 15 name something the
  writes do not, and are listed for review rather than resolved.
- Confirmed names are printed inside formulas --
  `save.OptionsListAccount[369 = Emperor kills]`. Nothing is confirmed yet, so no
  formula has changed; `overrides/save_indexes.toml` is where a person turns a
  proposal into a name.

## 4.25.9 — 2026-08-27

- Idle animations no longer end on a walking frame. `MovingFrame` is a count of
  idle frames, not the last frame of the idle, so the idle is `frames[:n]` and
  the walk starts at `n`. Proved from the game's own actor code in the bundle
  and corroborated by the resource table's per-frame durations, not by matching
  a frame count. Against the hand-tuned tool's output the idle now agrees on
  109 of 109 comparable animations, where every one differed before.
- A monster that never stands still gets no `Idle` file. 43 of the 219 sheets
  have `MovingFrame == 0`; 19 of them had a real walk written out under the
  idle's name with a one-frame idle beside it. 617 animations become 610.
- A rule the changelog shows whole is now broken one read of the game's data or
  the player's save per line, so the ordinary line diff finds the change.
  `ArbitraryCode.KillPerKill` showed 3,580 characters to find the 80 that moved
  and now marks two lines of 40. The stored `_rules.json` is untouched and
  asserted byte-identical.
- A row a patch added says what it is. 387 rows across 1.19 to 1.20 read
  **new** with both value columns empty, including a whole new card whose
  monster, effect and category the repository was already holding.
- A field whose value is a list or a nested object is diffed inside the value:
  which index moved, which field path moved, and a long string windowed around
  the change instead of cut from the start. 312 rows of one comparison printed
  the same 70-character prefix in both columns.
- A row keyed by a bare number is headed by its name with the number kept
  beside it -- `Castle Convene  (225)`. 30 repositories are keyed by a number
  and 8 ship a name; seven models declare which field carries it.

## 4.25.8 — 2026-08-27

- Dispatch template rewritten as bullets: 1,417 to ~1,190 tokens per prompt,
  while adding the format-bump rule.
- Workers never push; the architect pushes and handles releases (decision 136).
- Step 8 spells out what `format: true` means and how to measure it (137).

## 4.25.7 — 2026-08-27

- Recorded express permission to use `idleon-efficiency`'s source, and that its
  author maintained WikiBot 3.0. Task A24 harvests the atlas with attribution;
  the corroboration rule stands, because permission settles what may be copied
  and not whether a name is right.

## 4.25.6 — 2026-08-27

- Task A24 gains `idleon-efficiency` as a second opinion: 170 named save-index
  bindings, the `OptLacc` to `OptionsListAccount` key mapping, and the rule that
  it corroborates rather than sources. Decision 76c.

## 4.25.5 — 2026-08-27

- Added Task A24: infer the numbered save slots from the game's writes.
- Reopened decision 76 as 76b, on two stated grounds — the developer has no
  documentation, and 76's own proposed route was mis-measured.

## 4.25.4 — 2026-08-27

- Task A23 folded into Task A22, and Task A22 gained a third part: the changelog
  showing a new row's data, diffing inside lists and nested objects, and heading
  a row by its display name rather than its internal number.

## 4.25.3 — 2026-08-27

- Added Task A23: a whole rule shown as one 1,800-character line still hides the
  change. Measured on `KillPerKill` — 80 characters changed of 3,580 shown.

## 4.25.2 — 2026-08-27

- Board swept and re-measured at 4.25.1: porting 130/159, naming 36/304.
- Tasks A11, A19, A20 and A21 archived to `done/`; Task A10's brief archived as
  folded into 09. Twenty-one merged branches deleted.

## 4.25.1 — 2026-08-27

- The developer question list is 245 lines, down from 630. The columns question
  was a heading and a numbered row per table and is now one bullet per table --
  51 tables on 51 lines, each naming the table and the positions in it that
  nothing names.
- Sampled values moved out of the public list and into the internal one, for
  both the unnamed columns and the ragged indices. The person the public list is
  written for wrote these tables, so the table and the position are the whole
  question; the person reading the internal copy is working out what a column
  is, and needs the values to do it.

## 4.25.0 — 2026-08-27

- **Eleven more unread tables are read**, taking coverage of the game from **150 of 310 to 161**. The export is 150 repositories, 652 files, 32 problems.
- **`QuestNameRepo` gained the join it never had.** `SceneNPCquestOrder` is 349 long -- the same as the quest-info table -- and its *n*th entry is the **internal name** of the quest the *n*th row describes. That is the same string `NpcRepo` carries, so the two tables now join directly instead of by NPC and dialogue index. Checked both ways: **346 of 346** of the dialogue's quests are named by the order table, and the only two extras are the two lines found at the very start of this task that carry a quest title without being quests -- Scripticus's `Git Gud` and Desert Davey's task-board introduction. Pinned as a test.
- `QuestsToRECLAIM` names the **40** quests that can be handed in again -- a field now, rather than a table nobody read.
- `MapSceneRepo` joins the four map tables nothing had read: each map's NPC, its side gathering target, where it leads and its interface nodes. 270 of the 327 maps have an NPC and there are 303 exits, three of which name a scene the game gives no destination index for -- carried as absent rather than as map zero, which would read as "back to the start".
- `SteamAchievementRepo` says which of the game's 420 achievements each of the 130 Steam ones comes from, and carries the name so the mapping can be read without a second lookup. `SteamAchieves` is a **separate** repository and deliberately not joined to it: 130 against 61 lines up nowhere, and pretending otherwise would file one achievement's numbers under another.
- `RoyalResourceRepo` carries eighty rows of four numbers with not one word anywhere in the table. Nothing in it can be named from the data, so all four columns are asked about -- catalogued rather than left out, because a table read and admittedly not understood is worth more than one nobody has opened.
- **182 unnamed columns in 51 tables now reach the developer**, from 169 in 47.

## 4.24.0 — 2026-08-27

- **Eleven tables nothing had read are now read**, taking coverage of the *game* from **133 of 310 tables to 150**. The export is 144 repositories, 627 files, 40,511 keyed rows, 32 problems.
- `ArmoryUpgradeRepo` (83 upgrades) needed no new model at all: `ArmoryUpg` is the same ten columns as the Grimoire, Tesseract and Vault, tooltip marker and all.
- `VialRepo` closes a gap *inside* an area only just ported. `BubbleRepo` has the vials' text; the three tables saying what each is brewed from, how often that works, and what each level costs had never been read. The fourteen level thresholds are read once rather than copied onto all 86 vials.
- `GameClassRepo` joins four class tables -- family bonus, account bonus, promotions and names -- none of which anything read. They line up from `ClassNames`' second entry, checked by reading rows rather than by trusting lengths.
- `SkillRepo` gives the game's own skill list, and **`ExpType` is now checked against it instead of trusted**. That enum was copied out of 3.0 by hand; it agrees exactly, once two things are said out loud -- the enum is offset by one because the game's skill 0 is Mining and `ExpType` reserves 0 for the class level, and `Choppin` is the game's word in its skill panels where `Chopping` is its word in the list. **The game ships twenty skills and the enum names ten**, now a recorded gap rather than a latent surprise.
- Also: `OccurrenceRepo` (43 named secrets and their riddles), `WorshipRepo` (8 totems and the maps they stand on), `GuildTaskRepo`, `ExoticMarketRepo`, `OrbletMarketRepo`, `MineheadUpgradeRepo`, `TowerTraitRepo`.
- **36 more unnamed columns reach the developer** -- 133 in 39 tables to 169 in 47. Every column in the eleven that could not be proved keeps a neutral name and is asked about with its table, its number and six sampled values.
- Three names joined the placeholder list, each measured: `NAME MAGNI` fills 19 of the Exotic Market's 80 slots, `Name` fills 37 of the 80 occurrences, and the skills' four spare slots are named `21` to `24`.
- The registry test runs against both captures and skips the tables a capture has not got. `ArmoryUpg` and `OrbletMarket` are World 7 and 1.19 predates them; the export already skipped such a repository and the test now agrees with it.

## 4.23.0 — 2026-08-27

- **A new sweep answers a question the port tracker cannot: how much of the *game* is modelled.** `docs/unread-sections.md`, from `tools/unread_sections`, lists every table the extractor writes that no repository reads.
- The numbers reframe the port. **133 of the game's 310 tables are read; 177 are not, and 168 of those were never within 3.0's reach either** -- its own reader can name 131 tables. So 4.0 already reads more of the game than 3.0 ever could, and finishing the port finishes 3.0's coverage rather than the game's.
- Each row carries its size, its shape and its first values. Where every row of a table is the same width, the models that read rows of that width are named -- **a hint and never evidence**, in the sense decision 24 fixed: 127 asset families match some table's row count exactly and nearly all of it means nothing. It earns its place anyway, because `ArmoryUpg` is ten columns with the tooltip marker, which is exactly the `TieredUpgrade` shape already built for the Grimoire, the Tesseract and the Vault.
- What the first read turns up, beyond interface scaffolding: the alchemy vials' ingredients, chances and thresholds -- a gap *inside* an area just ported, since `BubbleRepo` has the vials' text and not what they are brewed from; `Occurrences`, a whole content system with descriptions; the class tree and its family and account bonuses; the game's own skill names, which would replace an enum copied from 3.0 by hand; the worship system; two more markets; and its own patch notes.
- `TieredUpgrade` now declares its width, so a short row is reported rather than quietly accepted.

## 4.22.0 — 2026-08-27

- **The developer question list gained a fourth question: what are these called?** 66 internal ids reach the game's tables with no display name in the item or monster definitions, so nothing in the data says what a player sees for them. They are asked by the table they came from, never by the repository that read it, because the document has to be readable by someone who has never seen this project.
- Getting there meant fixing three things that would have wasted the reader's attention:
- **`UsesRepo` filed 319 uses under ids like `"0"`.** A recipe or bubble can ask for a meal, a liquid, a spice or a quantity of jade, and the component builder strips those to a bare index -- `Meal0` becomes item `0` of kind `Meal`. Only components that name an item are indexed now; the rest are counted and reported.
- **`SourceRepo` filed 740 of 1,782 drops under things that are not items** -- coins, a link to another drop table, and the packed codes for a recipe or a talent book. The drop's own `kind` says which is which, and the same filter applies to quest rewards.
- **`GemShopRepo` reported 0 of 144 rows named**, because its key is the shop's own label -- `2 HOUR LANTERN` -- and asking the item namespace about that is the category error `repos/names.py` exists to prevent. It no longer opts in; the row carries `item` for whoever wants the name.
- A model's repr can no longer reach the document. `row_id` falls back to one when a row carries no id field it can read, which was sending `PetStat(pet_id='_', x1=0.0, ...)` to someone outside the project; `pet_id` is an id field now, and anything that still looks like a repr is refused.
- The game's own padding is not asked about: `FILLER` is not something anybody forgot to name, and neither is the single `Z` that fills 161 of the map table's 327 slots.
- Shipped-name coverage is **9,580 of 9,896 rows across 23 repositories**, up from 2,455 of 2,715 across 15 when the naming work started.

## 4.21.1 — 2026-08-27

- **The developer question list now asks about what is actually blocking the port.** It did not: `index_atlas` found an index only when a repository wrote it as a literal number, and the hole repositories index through an enum -- `data[HoleOrder.BellBonusTypes.value]` -- while the sushi ones use a class attribute. So the 8 `HolesInfo` entries and 6 `Research` entries that between them block 24 repositories were absent from the list, and the repositories reading them looked as though they needed no answer at all.
- Indexes a 3.0 repository reads went from 43 to **67**, and the unidentified ones from 24 to **34**. That is the number going the right way: each new one is a question that was being missed.
- **A regeneration no longer discards hand-worked entries.** `overrides/section_indexes.toml` invites editing -- "a name you work out by hand is better than one inferred" -- and then the generator replaced the file outright. Five entries were lost that way the first time it ran after they were added. It merges now, keeping everything already there, and keeps a `note` where one is written.
- The questions themselves: 56 save-slot containers, **29 ragged indices**, and **133 unnamed columns across 39 sections** -- up from 74 in 21 when this task began, because every port since names what it can prove and leaves the rest neutral.

## 4.21.0 — 2026-08-27

- `TalentTreeRepo` ported, the last repository that could be. **Coverage 130 of 159 (82%)**, from 75 of 160 (47%) when the task began. The export is 133 repositories, 585 files, 31 problems.
- **Every repository that can be ported is ported.** The 29 outstanding are not work left undone: 24 read a ragged-section index nobody has named, 3 sit behind those, and 2 are transcribed from the bundle's actor setup rather than from any section. The logic cannot settle the indices -- `_rules.json` reads 16 `HolesInfo` entries and every one is already named, while none of the unnamed ones appears at all.
- **A talent tab carries talent ids, not talents.** 3.0 embedded a full copy of each talent -- name, description, both formulas and its attack move -- in every tab that showed it, so a talent on two tabs was two copies to keep in step.
- **The layout is derived, not written down.** `TalentOrder` is one flat run of 680 ids: 41 class tabs of 15, then 5 special tabs of 13. 3.0 wrote the 615 where the special tabs start as a literal; it is `classes x 15` here, so a class added to the game moves the special tabs by itself. The arithmetic is checked against the section's length on every run.
- `NOPE` joins the placeholder list: it is the game's name for a class slot it keeps but has not filled, 12 of the 41.

## 4.20.0 — 2026-08-27

- `ActiveTalentRepo` ported: **93 attack moves**, taking coverage to **130 of 159 (82%)**.
- **The section was never missing.** It was recorded as "`atkMoveMap` not extracted in 1.19" and treated as blocked; the data has been there all along under the name of the module that builds it. The bundle reads `nb.atkMoveMap = new l, nb.addAtkMoveDef("BLAH", {...})`, and `addAtkMoveDef` is one of the registering methods the extractor already shims -- so all 93 moves have been sitting in `scripts.CustomMaps` since the shim was written. No extractor change was needed.
- `CustomSourceRepo` is recorded as moved rather than outstanding: its data is `overrides/custom_sources.toml` and `SourceRepo` reads it. It declares no section and never did.
- The four fields nobody has worked out keep the game's own names -- `K`, `D`, `s`, `inputReq` -- as 3.0 kept them. The section is a mapping rather than rows, so the unnamed-column sweep cannot address them; they are named in the model's docstring instead.

## 4.19.0 — 2026-08-27

- **Every repository that can be ported is ported: 128 of 160 (80%)**, from 118. The export is 131 repositories, 577 files, 40,080 keyed rows, 32 problems. The 32 outstanding all wait on an answer nobody has yet, not on work.
- **The four aggregators are done.** `SourceRepo` gathers 3,654 sources for 1,736 items across ten routes -- monster drops, anvil recipes, anvil production, four kinds of shop, quest rewards, post office rewards, and the hand-written table. `ItemRepo` is the far side of decision 78's 14-repository closure: 2,458 items, each with its recipe, its sources, its set and its slab position. `EnemyRepo` joins 410 monsters to five tables. `UsesRepo` reads the sources backwards -- 1,944 uses across 647 items.
- Neither aggregator copies a display name it did not compute. 3.0's `UsesRepo` stored rendered strings like `"Boxing Gloves Recipe"` beside every reference; a name copied is a second copy to keep right, so these carry which repository and which row and let the reader look it up.
- **A `Source` is one model with a `kind`, not seven classes.** 3.0 had seven `Source` subclasses differing only in the wikitext each rendered -- decision 111's answer, applied again.
- **`CustomSourceRepo`'s 405 lines of Python became an override.** All 44 of its calls are accounted for: 49 sources covering 305 items, read out with `ast` rather than by eye. 34 carry a wiki page; the nine that are prose rather than a name carry none, because half a link is worse than none.
- **Five ragged indices named on content evidence**, a kind this project did not have before. `Research[30]` is 63 sushi names and `[36]` their unlock descriptions; `Spelunky[6]`, `[7]` and `[14]` are 15 tunnel names, boss depths and lore lines. No logic rule reads any of them, so `rule` evidence was never going to arrive; each entry says what its contents are.
- **The six sushi rows are not parallel**, and reading them as though they were is the trap. Names, descriptions and bonuses run 63; the knowledge category runs 58 and each value indexes an eleven-entry table. A sushi's knowledge takes two hops, and the five past the category list have none rather than borrowing another's.
- `PetRepo` bounds-checks every hop. 3.0 indexed four lists by a pet's unlock order -- and one by `unlockOrder - 1` -- with no test at all, so a pet added past the end of any of them would have taken another pet's bonus.
- `GemCostNum` joins the blank vocabulary: the gem shop writes it where a price belongs on the rows whose name reads `NAME OF ITEM`.

## 4.18.0 — 2026-08-27

- Seven more repositories ported from 3.0, taking coverage to **118 of 160 (74%)** from 111. `BubbleRepo`, `ColosseumRepo`, `CompassUpgradeRepo`, `EquipmentSetRepo`, `ItemSetRepo`, `LabBonusRepo`, `VendorRepo`.
- **Six `RANDOlist` entries named for the first time.** The five compass upgrade groups each name themselves by their contents -- `Elemental_Vision`, `Tempest_Damage`, `Tempest_Defence`, `Jade_Coinage`, `Abomination_Slayer_I` -- and together they partition 165 of the 173 upgrades with no overlap. The other 8 belong to no group and carry an empty one, where 3.0 wrote `Unknown`.
- **A colosseum enemy's quantity is column 1, not column 2.** Column 2 is the platform it stands on: its values run 0 to 4 where the quantities run 8 to 20. Caught by a wave reading `0x jarSand`.
- **The lab table is in two pieces and the second is found by shape.** `LabMainBonus` holds bonuses 0 to 13 and four more live in `NinjaInfo`, a ragged section of unrelated rows; they are the only four eight-column rows there, numbered 14 to 17. 3.0 reached them by adding three unrelated constants and subtracting one, with a comment saying the subtraction worked around its own reader.
- **A vial names what it is made from and never how many.** Bubble rows are 12, 16 or 17 columns; the wide ones pair ingredient slots 5-8 with quantity slots 11-14, and a vial's column 11 is its bonus key. 3.0 paired the two runs unconditionally, so a vial came out as `Copper` times `OrangeBrew`. An ingredient with no quantity carries -1, which is this project's existing word for a reference rather than an amount.
- **`ItemSetRepo` refuses articles.** It groups equipment by the first word of its display name, and `The` clears the four-item threshold easily -- 19 items begin with it. 3.0 published a `The` set, which is the invented label decision 22 exists to refuse.
- `VendorRepo` carries a shop's map index rather than resolving it, which is what made 3.0's shop repository depend on a map repository in order to print a label.

## 4.17.0 — 2026-08-27

- A logic rule whose changed terms cannot be sliced cleanly is now shown **whole**, marked line by line, instead of as a fragment. Term-slicing assumes an expression tree; a rule that is a procedure has none, so the matcher cut wherever the text diff landed and produced half an expression -- `RoyalG("StatueBon", 2, 0) / 100) * (1 +)` -- printed in bold as though it were a finding.
- The test is bracket balance: a fragment whose brackets do not close is not a term. Cheap, total, and needs no parse tree.
- Whole means one block, not two: each line is marked `-`, `+` or unchanged, rather than printing the old rule and then the new one. 1,070 rules have a median of one line, but the largest is 200 -- printing that twice is 400 lines to find one change in. Past the limit the unchanged runs collapse to a count, said out loud rather than dropped.

## 4.16.0 — 2026-08-27

- The NPC group is ported, taking coverage to **111 of 160 (69%)** from 108. `NpcHeadRepo`, `NpcRepo` and `QuestNameRepo`. The export is now 114 repositories, 503 files, 30 problems -- the three added none.
- **122 NPCs, 1,551 dialogue lines and 346 quests**, and the join between the script and the quest log is exact: every one of the 346 quests has a title row in `SceneNPCquestInfo`, and every row points at a real line. 3.0 reached the same data with three regular expressions over the section's *text*; the extractor evaluates the game's own `addLine_` calls, so every line arrives as a named mapping.
- **A quest is identified by which dialogue line it is, not by its title.** 3.0 keyed quests on the title and fell back to the word `Filler` where a line had none, so two unnamed quests on one NPC collided. Decision 113 settled the same question for boss attacks the same way.
- **Three quests were published at difficulty 1 and are difficulty 10.** 3.0 read the column as `diff[0]` -- the first *character* -- so `10` became `1`. `The Fresh Prince of the Tundra`, `Divine Endeavor` and `Royal Bidding`.
- **`NpcHeadRepo` can regenerate.** 3.0's was a `FileRepository` over a wiki scrape whose `generateRepo` raised outright. The world is the game's -- seven `RANDOlist` entries name which NPCs belong to which world, and two of them, `npcs_in_spirited` and `npcs_in_shimmerfin`, are named here for the first time. Everything else is `overrides/npc_heads.toml`.
- **41 values in 3.0's table had lost their first letter** and 37 are restored. Its reader called `str(value).strip("$$NEWLINE$$")`, and `str.strip` treats its argument as a *set of characters*. Proof: 41 of the 95 rows start lowercase, which no surname, star sign or map name does, and **zero** start with `$`, `N`, `E`, `W`, `L` or `I` though 23 of 3.0's own 149-name roster do. `eo` is Leo, `ibra` is Libra, `urm Highway` is Wurm Highway. The four reading `ee` are not restored -- Lee, Nee and Wee are all real -- so those NPCs get a fresh seeded roll instead of a guess.
- `noQuest` is deliberately dropped: it was the wiki's count of an NPC's quests and disagrees with the real count for **23 of 94**, always low, because the game added quests after the cache was taken. `NpcRepo` counts them exactly.
- Quest rewards are classified by the name the game writes -- coins, experience, an unlocked recipe, a talent book -- through a builder kept separate from the crafting one, so a mis-parsed ingredient can never come out as a reward.

## 4.15.0 — 2026-08-27

**Format version 2 → 3.** The shape of the exported data changed, so a comparison spanning this release reports our own models as the game's until the older capture is re-derived.

- Nineteen more repositories ported from 3.0, taking coverage to **108 of 160 (68%)** from 93 (58%). The export is now 111 repositories, 487 files, 30 problems. `AnvilRepo`, `BellActionRepo`, `BellBonusRepo`, `CardSetRepo`, `ConstellationRepo`, `CritterRepo`, `FishPoolRepo`, `GodInfoRepo`, `GrimoireUpgradeRepo`, `HarpNotesRepo`, `HoleBuildingRepo`, `JewelRepo`, `TesseractUpgradeRepo`, `UpgradeVaultRepo`, `WeeklyBossRepo`, and the four two-section repositories released separately.
- **`f` is the game's blank, and now reads as one.** It is not an artefact of reading the bundle: the game ships `"4th_Bucket! 1 2 3000 f Adds_yet_another_bucket_at_the_Well!"` as a single string. Measured on 1.20a a bare `f` appears **196 times across 8 sections** -- 105 in `SpelunkRocks`, 81 in `HolesBuildings` -- always where a number would be. It joins `_`, `filler` and `blank` in the shared blank vocabulary, which turns what were hard validation failures into an honest "no value".
- **Three tables that were three near-identical repositories are one.** `GrimoireUpg`, `ArcaneUpg` and `UpgradeVault` hold the same ten columns; 3.0 had three bodies of the same code, each repeating a block of comments about which column was which -- including the two it had not worked out. Those two keep neutral names and are asked about per table.
- **Rows 3.0 lost, measured and kept.** `FishPoolRepo` keyed on the fish, but `FishEquinox` lists Fish13 in all four of its slots and `MotherlodeFISH` lists Fish14 in all four of its, so six of its twenty rows collided away; it is keyed by pool and slot now. `HoleBuildingRepo` zipped 107 buildings against 106 orders and dropped the odd one out; the extra keeps its row and the mismatch is reported.
- **`GodInfoRepo` keeps a pointer where 3.0 followed it.** Each row's `bonusIndex` names another row, and 3.0 copied that row's three bonus fields over the god's own -- so what it published for a god was three fields from somewhere else with no record of where.
- **`ConstellationRepo` derives a constellation's world from its map index.** 3.0 named them from a running row count corrected by hand -- `1 + n - 12`, `- 23`, `- 34`, `- 44`, `- 54` -- which is a table of row positions written as arithmetic, contains a branch that can never fire, and skips the letter `F`.
- `BellActionRepo` and `HarpNotesRepo` carry no game data at all: the bundle drives both by index and names neither, so the labels moved from Python lists into `overrides/hole_tables.toml`.
- **Column bindings are inherited.** The harvest pops `column` out of each field's schema extra and `model_fields` are shared with the parent, so a subclass came out knowing only the columns it declared itself. `VaultUpgrade` is the first model in the tree to subclass a column-bound one; every other model subclass has a parent with no columns, so nothing existing changes.

## 4.14.0 — 2026-08-27

- Four more repositories ported from 3.0, taking coverage to **93 of 160 (58%)** from 89 (56%). The export is now 96 repositories, 428 files, 32,536 keyed rows, 24 problems -- the same 24, so the four added none. `DungeonPassiveRepo`, `IslandInfoRepo`, `StarSignRepo`, `TomeRepo`.
- These four read two sections side by side, and in each case the second is a different table describing the same things from another angle. The join is what the port is about: star signs are joined on the index `SSignInfoUI` writes in its own first column rather than on row order; islands and their artifact counts by position; tome lines to the interface order held in `NinjaInfo[32]`.
- **A crash 3.0 would have taken is now a reported problem.** `StarSignsRepo` looked its interface rows up with `next(filter(...))`, which raises `StopIteration` and ends the build; a sign with no interface row now keeps its bonuses and says the placement is unknown.
- **`IslandInfo`'s first column is not read at all.** All 17 rows carry the same literal `Sahara`, so it identifies nothing and repeating it on every row would look like data. Two of the 17 rows also read `4.6.3` and `9.11` in a column 3.0 typed as a number and called `cloudsUnlocked` -- its own numeric type swallowed both as -1. The value is kept as text and the column is on the developer question list.
- A tome line whose scaling number names no shape this knows is refused rather than published under a shape it may not have; the shape decides how the score is computed.
- Bonus lines stay lists. 3.0 joined a star sign's three bonuses into one space-separated string that cannot be split again, and wrapped each dungeon passive in a model holding a single field.
- **The unnamed-column sweep learned to handle a repository that reads several sections.** It refused outright before, on the grounds that "column 6" does not say column 6 of what -- correctly, but that left the first such repository unable to ask its question at all. A repository now names the section its rows come from with `columns_from`, and naming one it does not read is refused.

## 4.13.0 — 2026-08-27

- Eight more repositories ported from 3.0, taking coverage to **89 of 160 (56%)** from 81 (51%). The export is now 92 repositories, 411 files, 32,301 keyed rows, 24 problems. `ChapterRepo`, `DiscoveryRepo`, `PetStatRepo`, `PostOfficeRepo`, `TaskDescriptionRepo`, `TaskShopDescRepo`, `TaskUnlocksRepo`, `WeeklyShopRepo`.
- What these eight have in common is that the game nests their rows -- by world, tunnel, shop or chapter -- and the group's *position* is the only thing that says which group a row belongs to. Each row now carries its group, so a consumer no longer has to reconstruct it from the file's shape.
- **Rows 3.0 discarded are kept.** `PostOfficeRepo` threw away any row that was not three columns wide, with the comment "Lava needs to fix this"; measured on 1.20a that is exactly one five-column row per post office, six in total, now carried on the box. `TaskShopDescRepo` keyed only on the group index and passed a whole group of eight rows to a twelve-field model, so five of every six rows never reached the export -- all 48 are there now.
- **A latent 3.0 defect is not reproduced.** `TaskUnlocksRepo` had a bare `return` in the middle of its loop, guarded on an item name: hitting it would have abandoned the whole build, losing every later world as well as the rest of the one it was in. No row on 1.20a trips it, so it never fired.
- Four new problems, all of them real and none of them silent: `TaskDescriptions` ships one row 14 columns wide where the other 115 are 15 (`Achievement_Hunter`, missing its third column); two task names are used twice; and `PetStats` holds a ninth group of 30 four-column rows past its eight worlds, which nothing in the bundle explains, so it is left unread rather than forced into the pet model.
- **`tools/port_coverage` counted eight source repositories under the wrong name.** It keys rows on the fork's file stems but resolves dependency edges on class names, and 8 of the fork's 165 files disagree -- `DiscoveryRepo.py` holds `SpelunkingDiscoveryRepo`, `NPCNoteRepo.py` holds `NpcNoteRepo`. A candidate now carries both, so a repository counts as ported under either. This is worth one point of coverage on its own and it is why `TunnelRepo` read as unblocked when it waits on `DiscoveryRepo`.
- The unnamed-column sweep grew from 74 columns in 21 tables to **93 in 26**, because the new models name what they can prove and leave the rest neutral. Every one carries its section, its column number and six sampled values.

## 4.12.0 — 2026-08-27

- Six more repositories ported from 3.0, taking coverage to **81 of 160 (51%)** from 75 (47%). The export is now 84 repositories, 374 files, 31,922 keyed rows, 20 problems -- the same 20 as before, so the six added none.
- `CardBonusRepo`, `CardSetBonusRepo` and `EtcBonusRepo` read the game's three id-to-bonus tables. 3.0 had three repositories whose bodies were byte-identical apart from the section name, each running the same regular expression over section text; these share one base, because the extractor now hands the table over as a mapping. Verified by id against 3.0's export: 181 shared ids, **one difference** -- `IDforETCbonus` id 2 was renamed `% DROP CHANCE` to `% DROP RATE` by the game after 3.0's capture. 40 ids are new since.
- `SlabItemSortRepo` gives the Picture Book's ordering, 1,925 items, each carrying the display name the game ships.
- `ArenaBonusRepo` gives the Arena's 16 wave-rank bonuses.
- `DungeonTraitRepo` gives the nine dungeon trait sets. Their names, rank requirements and sizes were nine hand-written blocks of Python in 3.0 and are now `overrides/dungeon_traits.toml`; the sets are cut from consecutive counts and the total is checked against the section on every run, so a trait added to the game is reported instead of shifting every later set by one.
- Three 3.0 defects corrected rather than reproduced: descriptions are no longer `.title()`-cased, so `UNLOCKS 3RD MOB` keeps the game's capitals instead of being published as `Unlocks 3Rd Mob`; the slab's duplicate guard no longer tests an item's first character; and two wrapper models holding a single field each are gone, so a trait list is a list of strings rather than `[{"name": "+5 Max HP"}]`.

## 4.11.0 — 2026-08-26

- The app runs commands. A fourth view beside the changelog, rule and data
  browsers: a grouped command list, a form per command, and a run view that
  shows the command line, streams the output, and reports the exit code and
  elapsed time. The three existing views are unchanged.
- Every form is generated from the parser rather than written -- 17 top-level
  commands, 20 runnable leaves, 102 arguments -- so a command added to `cli/`
  appears with no other change, carrying the same help text `--help` prints.
- Runs are real subprocesses, and the command line shown above the output is the
  argv that ran. Output arrives while the command is still going, so a
  ten-minute `update` cannot be told from a hang. `update` finishing offers the
  changelog it just wrote.
- Three commands are deliberately not offered -- `archive forget`, `release` and
  `app` -- each listed with the reason. Anything reaching `archive/` asks for the
  capture's label typed back rather than an OK button; `--force` is never a
  checkbox ticked in passing; one run happens at a time and a second is refused
  by name.
- Every run is recorded to `generated/runs.jsonl` with its command line, exit
  code, start time and duration.
- `tests/test_cli.py` had been missing `sprites` since it landed: it listed
  sixteen commands by hand and only checked that the names it knew appeared in
  order, so a registered-but-unlisted command passed. It now asserts the set of
  registered commands equals the stated tuple.

## 4.10.0 — 2026-08-26

- The changelog is now a page per repository and per logic function, written as
  `changelog.md` plus `changelog/data/` and `changelog/logic/` and served by the
  app at `/changelog/<kind>/<slug>`. 1.19 -> 1.20 is an index and 33 pages.
- Rows are named rather than keyed: `Green Mushroom Card  (A0)`, fields labelled
  and ordered by the model, rows in the game's own order rather than the
  alphabet. Models may override with `Meta.labels` and `Meta.hide`; nothing is
  hidden by default and what is hidden is counted.
- A repository or logic function that arrived or vanished whole gets its own
  page listing what it brought or took away, instead of one line on the index.
- The logic diff reads a changed fragment as a sentence with its maths under it:
  32 of 67 term changes on 1.19 -> 1.20, with the count of both printed. A
  fragment that is not one whole term keeps its raw form.
- Compiler temporaries renamed between builds are no longer reported as edits at
  all -- 75 term edits become 67 on 1.19 -> 1.20, and the eight that go are
  exactly `pb -> qb` and its kind.
- A row that reports itself changed now always says what changed. A field one
  capture has and the other has not was compared as equal, which had `AssetRepo`
  reporting 18,311 changed rows with nothing underneath.
- The 74 unnamed columns of the game's tables are asked of the developer by
  section and column with sample values, and every placeholder field must now
  declare which column it reads.

## 4.9.0 — 2026-08-26

- **Every sprite sheet on 1.20a is now cut.** The maintainer worked through all
  76 grids the audit was unsure about, and with them written down the export
  goes from 143 sheets and 407 animations to **219 sheets and 610 animations**,
  with nothing withheld and nothing unresolved.
- The detector was right about **75 of the 76**. The one it had wrong is
  `Dreadnaught Captain`, cut 5 x 6 where the sheet is 7 x 6.
- The grid report stops calling a vouched-for cut withheld. The same sheets stay
  listed -- the audit goes on measuring a hand-written grid even though it no
  longer overrules one, which is how a stale entry stays visible -- but a page of
  written animations no longer says they are not written.
**One thing the corrected grid exposed, and it is not fixed here.**
`Dreadnaught Captain`'s sheet holds **40 frames** on its 7 x 6 grid, and the
resource record claims 29, so its death animation is cut eleven frames short.
The 29 is not its own: its record is one of the two that carry a second name
where the count belongs, and 29 is the count of the sheet next to it -- `Boomy
Mine`, whose picture has exactly 29 cells drawn in. So the pair's single count
belongs to the *first* name, and the second name has no readable count at all.
Nothing else on 1.20a is affected: the only other such pair is
`MotherlodeFISH`/`slimeB`, and that sheet is blank.
- **The walking animation was starting one frame early, on every sheet.**
  `movingFrame` is the *last* frame of the idle and `deathFrame` is the *first*
  frame of the death; the split read both as starts, so the walk took a frame
  belonging to the idle.
- **89 monsters had no walking animation at all** because of it. `movingFrame`
  is 0 for them, which left the idle empty, and the code covered that by writing
  the walk out under the idle's name. 1.20a now writes **629** animations rather
  than 610, and a monster like `Chromatium Frog` has all three.
- **The death fade did not fade.** A GIF has one bit of transparency and the
  writer keeps any pixel whose alpha is not exactly zero, so lowering the alpha
  did nothing: five of the six fade frames were identical to the frame before
  them and the sixth was a hard cut. It dissolves now -- an ordered dither takes
  pixels away instead, spread evenly over the sprite and the same every run.

## 4.8.0 — 2026-08-26

- **`python -m idleonwikibot.tools.grid_check --version <v>` shows each sprite
  sheet with the grid drawn on it and lets you type the answer.** The cells past
  the last frame are drawn in a second colour -- those are the ones that have to
  be empty for the grid to be right -- the overlay redraws as you type, a grid
  that does not divide the picture is refused with the reason, and the entry is
  written into `overrides/sprite_grids.toml` for you.
- **A grid somebody wrote down is now a vouching as well as a number.** It used
  to set the grid and then be measured against the twenty-sample envelope and
  withheld anyway, so the file could not rescue the very cuts it exists for. A
  hand-written grid is no longer re-judged -- still audited, still listed, so a
  stale entry stays visible.
- A grid of `0 x 0` means nobody has looked yet. Every sheet the audit is unsure
  about ships as a blank entry, skipped when the file is read, and the report
  counts what is left. 76 on 1.20a, worst first.
- One monster may have a grid for each of its sheets. `ghost` ships two, and
  keying on the monster alone made the second entry read as a duplicate.
- `docs/sprite-grids.md` links every sheet, gives its pixel size and the other
  grids that would divide it, and ends with a gallery of all of them.

## 4.7.1 — 2026-08-26

- Board: Task A18 done at 4.7.0; executive summary re-measured.

## 4.7.0 — 2026-08-26

- The sheet a monster is drawn on can now be written down.
  `overrides/sprite_sheets.toml` binds a registration key to a file stem, and an
  entry always wins -- the same rule `sprite_grids.toml` uses, and for the same
  reason: the bindings worth writing are the ones the derived answer gets wrong.
  Two entries for one monster, or two monsters on one sheet, are refused when
  the file is read.
- **The 58 monsters decision 139 unnamed are back, and on the right pictures.**
  1.20a names **221** sheets rather than 161 and cuts **407** animations rather
  than 278, with nothing unresolved. Armadillo is `sprite-2-246`; the sheet it
  used to ship as is the Gold Champion Troll's.
- The animation scan keeps reading past the point it loses count and records how
  far the *positions* can be trusted, rather than throwing the rest away. The
  names and frame counts after that point are still the record's own -- what was
  lost is which file they belong to -- so a bound sheet gets its frame count
  looked up by name, and its GIFs with it.
- `tests/data/monster_sheets.toml` holds the 135 pairings somebody worked out by
  hand years ago, and the suite holds the route to them: **135 of 135**.
-- every named sheet's frame count must divide its own picture into a grid.

## 4.6.4 — 2026-08-26

- Added Task A19: the 80 placeholder columns go to the developer question list,
  the changelog gains wiki-style tables, and the logic diff renders prose.
- Board: Task A18 marked done at 4.6.3; its brief and prompt archived.

## 4.6.3 — 2026-08-26

- A sprite sheet is tied to its monster by position -- the kth animation in the
  game's resource table belongs to the kth sheet that ships -- and the scan that
  reads those animations used to skip a record it could not parse and keep
  counting. It cannot: a skipped record moves every later sheet along by one. On
  1.20a that put **58 of the 219 named sheets under another monster's name**,
  from `sprite-2-180` to the end. `sprite-2-239` is the Gold Champion Troll and
  was filed, animated and shipped as Armadillo.
- The scan now stops where it loses count, so a sheet past that point keeps its
  internal name instead of taking somebody else's. 1.20a names 161 sheets rather
  than 219, and **every one of them now admits a grid** -- the 21 sheets no grid
  could be found for are gone, and they were all in the region the names had
  slipped.
- The grid report separates the two kinds of missing. A sheet nobody has counted
  is a worklist; a sheet nobody can name is not, because no override will help.

## 4.6.2 — 2026-08-26

- `docs/sprite-grids.md` names the monster. Every table read `sprite-2-183.png`,
  which says nothing about what needs looking at; it now reads **Axolotl**, with
  the registration key `Pet12` beside it -- that is what an override entry is
  written against, and it survives the renames a display name goes through. The
  filename stays in a column of its own, for finding the sheet.
- The unresolved and detected tables sort by name rather than by path, and the
  printed summary names monsters too.
- Corrected a line in the report that still said the suspect GIFs are written
  either way. They have not been since they started being withheld.

## 4.6.1 — 2026-08-26

- A monster's sprite sheet and its animations are filed by one rule in one
  place, asked in order: a named group (`Rift` 5, `Miniboss` 4), then the world
  `MapDataRepo` gives (112), then `Companion` (68), then `_other` (30). Each
  sheet is written once, which matters because **94 of 219 are both a world
  monster and a companion**.
- **`CompanionRepo` is the companion roster**, and the folder is derived from it
  rather than hand-listed. Checked name by name against `idleon.wiki/wiki/Pets`:
  all 65 companions that page names are in the table, none missing. The 104 it
  holds beyond the wiki are ones that page, last updated four months ago, has
  not caught up on.
- Fixed a silent bug that cost every sprite sheet its folder: the sprite branch
  reassigned the loop variable holding the asset's **path** to the monster's
  registration key, so 219 categories were filed under `mushG` rather than under
  a picture. Nothing failed and the export still reported success.

## 4.6.0 — 2026-08-26

**Format version 1 → 2.** The shape of the exported data changed, so a comparison spanning this release reports our own models as the game's until the older capture is re-derived.

- `python -m idleonwikibot sprites` cuts the monster sprite sheets into the
  three animations the game's own markers divide them into, and writes **284
  GIFs** into `images/Enemies/Sprites/<world>/` beside the sheets themselves.
- **The game says which sheet is which monster, and nobody had asked it.**
  `resources.mbs` carries each sprite's animations, and sprite 2's animation
  names are the monsters' own registration keys. That reproduces all 135 of the
  entries the previous tool hardcoded by hand, with no mismatches -- and it is a
  sixth naming route as well: **219 sprite sheets named**, 5,035 -> 5,250
  (27.5% -> 28.7%), and the unnamed sweep's `resource` verdict drops 238 -> 19.
- **The frame grid is the one thing the game does not ship**, so it is worked
  out from the picture and the frame count, and every cut is measured against
  the envelope of the twenty cuts known to be right. **101 of 198 come out
  clean and are written; 97 do not and are not written**; 21 sheets have no
  possible grid and are cut into nothing. `docs/sprite-grids.md` ranks what is
  left and `overrides/sprite_grids.toml` always wins.
- `Pillow` is a new dependency, and the only one: `getbbox()` on an alpha
  channel does the work the previous tool used OpenCV contours for, so numpy
  and cv2 were measured as unnecessary rather than assumed to be.
- Every naming route is now guarded against the game's own placeholder words,
  not just the item route. Four sprite sheets were all called `Error` and three
  of them were silently overwriting each other.

## 4.5.0 — 2026-08-26

- The 631 "missing" sprite atlases were never missing: they are exported under
  the names the game's own resource table gives them, so `background-228-0.png`
  is `Beach.png`. `images/_index.json` now records where every one of the 17,440
  catalogued images went, or why it did not, and the export refuses to finish
  unless those reconcile **by file**. A count that reconciled by arithmetic
  while 631 files were unfindable was measuring the wrong thing.
- The repository decides the folder, and everything else goes to `_other/`.
  `images/` is **8 top-level entries, from 309**: `Item/Helmet/`,
  `Cards/Blunder Hills/`, `Enemies/`, and `_other/` for the 11,256 -- 75% -- no
  repository accounts for. Items are filed by their own `Type`, which turns
  2,119 files in one folder into 111 readable ones.
- `CardsA0.png` is the Green Mushroom card. A display name that is the id
  spelled back, or the game's own `DONTFILL`, no longer counts as a name, which
  is what let the thirteen new card bindings be reached; 273 pictures gained a
  real name and 20 became honestly unnamed.
- Three cards were published under a gemstone's name -- `Magma Geode Card`,
  `Spirit Diamond Card`, `Gem to W7 Card` -- because a hand-written table of
  three crystal ids went stale when the game added three more. A card's
  namespace now comes from `MonsterDefinitions.Type`, so the copper vein's card
  is still `Copper Ore Card` and `Crystal6` is `Crystal Cuttlefish Card`.
- The `Cards*` families are the 1x copies of `2Cards*` under a different
  spelling, so 282 second copies leave the export and stay in the catalogue.
- `docs/unnamed-images.md` ranks the 10,933 pictures with no name and says what
  each group would need. **3,409 have no family to count through at all**, and
  that is the ceiling no binding moves.

## 4.4.0 — 2026-08-26

**Format version 0 → 1.** The shape of the exported data changed, so a comparison spanning this release reports our own models as the game's until the older capture is re-derived.

- Fifteen repositories now carry the display name the game itself ships for
  their internal ids -- `babaMummy` reads `King Doot`, `TrapBoxSet1` reads
  `Cardboard Traps`. 2,455 of 2,715 rows named; the 260 that cannot be are
  listed in `docs/shipped-names.md` rather than quietly left blank.
- The resolver is scoped to a namespace, because 52 internal ids exist in both
  the monster and item tables and mean different things in each -- `Copper` is a
  mining node and `Copper_Ore`. Six of them are companions, which a single flat
  lookup would have named after gemstones.
- `CompanionRepo` keys `fm_frog` and `fm_goose` again, instead of `fm frog` and
  `fm goose`. The id was typed as display text, which strips underscores, so two
  companions were reported as unnameable when the game names them Abacus Frog
  and Bin Goosey.
- The asset-family review round no longer spends slots on families that are
  already named. Ten of its twenty were, so half a sitting's review was work the
  item route had already done; 270 families are genuinely open, from 330.
- Exported images are written into `<category>/<family>/` instead of 17,440
  files in one folder. The repository that accounts for a picture decides the
  top folder where one does -- items in `Item/`, enemies in `Enemies/`, a bound
  family under its repository's category -- and for the 76% no repository
  accounts for, the family names are clustered instead, so `aBrewBar` and
  `aBrewBox` land under `aBrew/`. `overrides/asset_groups.toml` overrides that
  wherever the names do not say enough, as with the cards. 309 top-level
  folders, none loose among them, and filenames are unchanged.
- Asset filenames that are a monster's registration key are now named:
  `Boss2A.png` is Efaunt. `AssetRepo` had four naming routes and none of them
  was the other half of the game's two id namespaces. 77 more named, 4,978 to
  5,055 -- and measured exhaustively, that is every unnamed image whose name is
  an exact key in any repository.
- The game's 2,244 `_x1` copies are no longer exported. They stay in the
  catalogue, which is what the asset diff reads to say what a patch redrew;
  leaving them out of the export just means nobody scrolls past a second copy
  of every picture. 17,440 files exported becomes 15,196.
- The game's patch notes move to `generated/exported/<version>/changelog.md`,
  beside the rest of that build's output, and `overrides/` moves inside the
  package. The repository root is down to 11 entries.
- Added Task A18: multi-hop name linking, images filed by repository with
  `_other/` for the rest, a naming sweep, and sprite GIFs.
- Recorded that 631 of 962 sprite atlases are catalogued but absent from the
  image export, while the export's own count reconciles.
- Board: Tasks 4, A10 and A11 marked done.

## 4.3.0 — 2026-08-26

- The deciphered logic reads as pseudocode in nine more ways: `X = (X + 1)` is
  `X += 1`, brackets wrapping a whole right-hand side are gone, `.length` is
  `len()`, `("" + x)` is `str(x)`, `Object.keys(x).length` is `len(x)`, `* 1`
  and `/ 1` are dropped, an `.indexOf` compared against a sentinel is `in` or
  `startswith`, and an `else:` holding nothing but an `if` is `elif`.
  380 of 1,070 rules changed; 690 came through byte-identical.
- **`DNSM` is the developer's cache, and now says so.** 2,549 sites that read
  `save.DNSM` read `cache.DNSM`, and its `hasOwnProperty` guard -- a memoisation
  check, not a property test -- reads `cache.DNSM.AtomBonCalc1 is not set`.
  Calling it `save.` claimed it was the player's own progress, which it is not.
- Engine residue is down from 276 rules to 257 of 1,070, and `has-own-property`
  is closed. Every category is printed with its count, zeros included, so a
  closed one is visibly closed rather than merely absent.
- The logic diff says how large a new function is: `RoyalG  (63 rules)` beside
  `NEW rules (10)  -- in functions that already existed`. The 73 rules that
  patch added can now be added up from what is printed.
- `logic --version` refuses to decipher a build under another build's name.
  Without `--bundle` it read whatever Steam had installed, so the morning after
  a patch it wrote the new build's rules into the old build's directory. It now
  says which bundle it read, either way.
- New: `python -m idleonwikibot.tools.logic_inputs` proposes what each rule's
  inputs are for, with evidence, into `docs/logic-inputs.md`. 1,947 inputs
  across 975 rules, all one character long; 130 index exactly one named
  container, 1,134 have nothing behind them and keep their minified names.
  Nothing is applied -- `overrides/logic_inputs.toml` is confirmed by hand.
- `logic/rewrite.py` was 729 lines and one class; it is five modules now, and
  `logic/simplify.py` gave up its statement tree, its property guards and its
  statement shorthands. Nothing in `logic/` exceeds 400 lines; the largest is
  337, from 729. None of the splits changed a character of the output.
- Fixed the dispatch template's branch step, which was losing workers their
  branch: branching is now its own step, the command is idempotent, and the
  commit step refuses to run on `main`.
- Added "read narrowly" to step 1 - the source is ~293,000 tokens and was the
  read-in nobody had measured.
- Recorded decisions 110, 111 and 115.

## 4.2.0 — 2026-08-26

- The enemy group is ported: ten repositories -- `DropTableRepo`,
  `EnemyTableRepo`, `SubTableRepo`, `BossDetailRepo`, `EnemyNavRepo`,
  `MapDataRepo`, `DungeonEnemyRepo`, `DetDropsRepo`, `MapNameRepo` and
  `MapPortalsRepo`. Coverage from 3.0 goes 65 of 160 to **75 of 160, 47%**, and
  `ItemRepo` is now **14 repositories away, from 19** -- measured through the
  whole dependency closure, which is 38 repositories including itself.
- Verified row by row against 3.0's own export: `DropTableRepo`, `SubTableRepo`,
  `DungeonEnemyRepo` and `MapPortalsRepo` are identical, and every difference in
  the other six is a 3.0 defect or a recorded decision.
- **The 26 drops the game splices in at run time are now carried**, in
  `overrides/drop_inserts.toml` with the engine's own code cited for each: 18
  obols, both boss crystals, and the two DNA gun recipes. Without them the
  exported drop tables disagree with the game by 26 rows.
- **19 boss attack damage values that 3.0 discarded are kept.** It keyed attacks
  by a hand-written name and padded the unknowns with the word `filler`, so the
  duplicates collided -- `Boss4A` published 2 of the 7 attacks the game ships.
  4.0 keeps all 122 values and names the 75 anybody has identified.
- Six monsters no longer link to a monster that does not exist. 3.0's enemy
  navigation asked for the card after the last one in a set and got the set's
  padding, so `Bandit_Bob`, `Boss6C` and four crystals had `next: "Blank"`.
- The full pipeline: **78 repositories, 29,944 rows, 29,304 keyed, 352 files, 20
  problems**, from 68 / 27,471 / 27,204 / 307 / 19. The one new problem is a
  genuine duplicate in the game's data -- `PlayerSelect` names two map slots.

## 4.1.3 — 2026-08-26

- Archived twelve done briefs and their prompts to `done/`; the live board is
  three tasks, not seventeen.
- Folded Tasks A12 and A17 into Task A11 as one brief, and compressed it.
- Compressed the decision log's fattest entries; recorded decisions 107 and 108
  on how briefs and decisions are written.
- Corrected the read-in figure quoted since 2026-08-25: it was ~9,500 tokens and
  is measured at 14,800-17,900.
- Recorded decision 109: internal ids resolve to shipped display names, a lookup
  rather than a proposal, folded into Task A10.
- Noted in Task A11 that `logic --version` reads the installed game, not the
  version named.

## 4.1.2 — 2026-08-26

- **The whole codebase moved into one package, `idleonwikibot/`, and the command
  is now `python -m idleonwikibot`.** The arguments after it did not change. The
  root went from 26 entries to 13: nine top-level Python packages became one, the
  three regenerable trees grouped under `generated/`, and `archive/` stayed a
  sibling of it rather than a child, because "delete it and run two commands" and
  "the only copy there will ever be" are what the layout exists to tell apart.
  There is still no install step -- `python -m` puts the working directory on
  `sys.path` by itself, which is the whole reason this route was chosen over
  `src/` and an editable install.
- **`cli.py`, 995 lines, is twelve modules.** Sixteen commands, each registering
  its own parser and setting its own handler, with the three repeated argument
  groups and the `error:` line stated once. Every command's `--help` is
  byte-identical to the old file's except `--exported-root`, which had one
  wording on `export` and was missing from `validate`, `update`,
  `archive capture` and `images` -- all of which read that directory.
- **Every root is derived once, in `idleonwikibot/paths.py`.** Twelve modules
  each spelled out `Path(__file__).resolve().parent.parent`, and after the move
  that expression means the package in some of them and the checkout in others.
  The difference is invisible at a call site, and a root that resolves somewhere
  plausible and wrong writes a whole export into a directory nobody looks in and
  reports success.
- **`python -m idleonwikibot logic --markdown` now works when called from Python.**
  It was detected by searching `sys.argv` for the flag, because a bare
  `--markdown` and no `--markdown` both leave the value `None`. That argv belongs
  to the process, so a programmatic call wrote nothing and returned success.
- **The repository generator was emitting imports that no longer exist.** It
  builds its import lines from string literals, so the move left it writing
  `from models.base import Model` with nothing to catch it -- not the type
  checker, which does not read strings, and not the tests, which read only the
  field lines. Every import it writes is now checked against what can actually be
  imported.
- **`docs/asset-families.md` is reproducible.** Table names went into a counter
  as a set, and tie-breaking on insertion order meant string hash randomisation
  reordered the Reads column between runs of identical code over the same bundle
  -- two runs, two different documents, which is indistinguishable from the game
  having changed. Six rows moved once; no count and no proposal was affected.
- **Every module in the package is now checked to import.** `mypy --strict`
  executes nothing, so it cannot see a circular import at all: two modules that
  import each other type check perfectly and fail the moment either is run. One
  was written during this work and only found by running the tool. Tests 553 ->
  872, 298 of them one case per module.
- **One model per file, one repository per file**, restored in the five places it
  was broken. Eight dead names removed, two over-broad `except Exception` clauses
  narrowed, and the worst functions in the tree split -- `emit` 81 lines,
  `render` 76, `render_public` 73, `capture` 67, `write_report` 66,
  `diff_assets` 64, `AssetRepo.build` 63, `classify` 60. Everything over 60 lines
  is gone bar one, which carries a written reason. 43 of 1,583 functions exceed
  40 lines, 2.7% and the lowest share yet.

> **Commands below 4.1.2 read `python -m cli ...`.** That entry point moved to
> `python -m idleonwikibot ...` when the root collapsed (decision 102). The
> entries are left as they shipped; the command to type today is the new one.

## 4.1.1 — 2026-08-26

- `release` kept only the first line of a multi-line bullet, so 4.1.0 went into
  `RELEASES.md` as a column of half-sentences. A bullet now keeps the lines that
  continue it, and a paragraph after a blank line is workings rather than release
  notes and stays in the fragment. 4.1.0's entry has been rewritten from the
  fragment it was made from.

## 4.1.0 — 2026-08-26

- **The archive keeps the game's own inputs.** Every capture now stores
  `bundles/<hash>.js.gz` and `paks/<hash>.pak`, with no flag to remember, because
  Steam overwrites `N.js` in place and an input not kept on the day is gone. On
  1.20 that is 47.9 MB; the four derived artefacts are kept alongside them at a
  further 12.3 MB, +25.7%, so a capture still records what our code produced at
  the time as well as what the game shipped.
- **The label is data.** It moved out of `archive/` into `overrides/versions.toml`,
  keyed by the bundle hash, and no archived file is named after it any more.
  `archive relabel` renames a capture by editing one line and touching no
  archived byte; `archive forget` removes one without a hand-edit, and never
  deletes an archived bundle or pak unless `--inputs` asks it to.
- **Archived images open.** Every one of the 16,646 stored blobs was a gzip
  stream saved under a `.png` name, so no preview in the app had ever rendered.
  They are unpacked on read into `cache/blobs/`, outside `archive/` and freely
  deletable, and checked by decoding the IHDR rather than by sniffing eight bytes.
- **`python -m cli images --version <n>` writes the art under readable names** --
  17,440 PNGs from 1.20's archived pak in 26 seconds, none skipped. A display
  name is not unique (352 of them cover 1,566 images, `DONTFILL` alone 278), so a
  shared one becomes `DONTFILL (Ccards27).png`; the 76.1% with no display name
  keep the game's own internal name, which is unique across all 17,440. Names are
  made unique case-insensitively -- the first run silently overwrote three
  pictures whose names differed only in case.
- **Assets carry two hashes.** `hash` covers the bytes the pak stores, `imageHash`
  the picture they decompress to, so the diff can say whether the *file* changed
  or the *picture* did. A file that was merely recompressed is reported as
  repacked rather than redrawn. On 1.19 → 1.20, 101 packed hashes moved and all
  101 were genuine redraws, so it has caught nothing yet.
- **`changelog --rederive` rebuilds both captures from their archived bundles**
  with today's code, into a cache outside `archive/`. 31 seconds for 1.20's whole
  pipeline; 0.3 seconds the second time. Every report now states whether it
  compared at-the-time or re-derived artefacts, and a comparison across differing
  format versions warns and points at the switch. A capture with no bundle cannot
  be re-derived and the tool says so rather than doing half the job.
- **`python -m cli release` assigns version numbers** from the fragments in
  `.claude/changes/`, on `main` after a merge. It refuses a dirty tree and
  refuses an empty fragment directory. Every existing capture is stamped format version 0 --
  provenance unknown.
- Per-patch blob churn measured for the first time (decision 30 asked for it at
  the second capture): 1.19 → 1.20 added **414 distinct blobs, 4.6 MB**, about ten
  times the "few hundred KB" that had been assumed.
- 552 tests, up from 510; `ruff` and `mypy --strict` clean over 310 files.

## 4.0.0 — 2026-08-26

The rewrite, as it stands at the point versioning begins. Everything below
predates this file and is recorded as one release rather than invented as many.

**Format version 0.** Every capture taken before this release is stamped `0`,
meaning *provenance unknown, re-derive before comparing across the boundary*.
That includes 1.19, whose `data.json` was re-derived by hand on 2026-08-26 but
whose `rules.json`, `assets.json` and `manifest.json` cannot be — see
`archive/1.19/PROVENANCE.md`.

The first capture stamped `1` will be the next one taken. That comparison will be
the first the tool flags as needing re-derivation, and also the first that can
actually be fixed, because 1.20's bundle and pak are archived.

### What exists

- **Extraction** from the shipped `N.js` by tree-sitter AST parsing, replacing
  3.0's regular expressions — 313 sections on build `25daf0ee63c5`.
- **68 repositories** and their pydantic models, exported as JSON, TypeScript
  interfaces and wiki lists.
- **1,070 deciphered logic rules**, simplified from the engine's own output.
- **A version archive**: `update` reads the installed build, runs the pipeline,
  files the capture and prints what changed since the last one. Six captures.
- **Four comparisons** — sections, assets, logic and data — behind one
  `Comparison` protocol.
- **A local app**: `python -m cli app` serves the changelog, a rule browser and a
  data browser with a data↔logic cross-reference.
- **18,311 catalogued assets**, 27.3% of them named, in a content-addressed
  store.
- 510 tests; `ruff` and `mypy --strict` clean.

### Known, and deliberately carried

- Archived images are gzip streams with a `.png` extension and do not open.
  Fixed while rebuilding the cache in Task A16.
- 1.19's non-data artefacts are frozen as old-code output, permanently.
- 41% of 3.0's item data is ported; the rest is tracked in
  `docs/still-to-port.md`.
