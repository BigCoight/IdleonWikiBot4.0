# What past workers found while building

Measurements and gotchas the finished tasks turned up. Read when you are
about to touch something one of them already learned about.

## What the workers found while building

Moved out of the decisions log on 2026-08-25 when it was split by subject. These
are measurements, not decisions, and measurements live here.

### Task 04 — splitting the runner

Not numbered: per the hazard note in `MASTER_STATE.md`, numbering in this file
is the architect's to assign. Recorded here so the reasoning is not lost.

**The resource and scene passes independently re-read the asset manifest,
rather than being handed the asset pass's already-parsed list.** The brief's
pseudocode showed `resource_pass(bundle.data, ...)` taking the raw bytes, and
that reading turned out to matter: the pre-split `_extract_assets` returned
early with only its own `SectionResult` when the manifest failed to parse,
never calling `_extract_resources` at all -- so a manifest failure produced one
failed section in `_manifest.json`, not two, silently omitting the resources
entry rather than recording it as failed. That contradicts the project's own
"recorded as failed, not skipped" pillar (`coding_style.md`), and the brief
independently names this exact coupling as "the smell" the split exists to
remove. `resource_pass` and (once Task 10's scene table landed mid-task, see
below) `scene_pass` now each call `read_manifest` themselves and report their
own failure. This changes `_manifest.json`'s contents only in the case where
the manifest cannot be parsed at all, which no captured version has ever hit --
verified byte-identical against 1.19, where the manifest parses -- and costs a
few thousand extra dict lookups against an extraction that also parses a 36 MB
bundle.

**Landed while Task 10 was in flight, and had to be redone once.** `MASTER_STATE.md`
flagged this exact seam in advance -- "04 and 10 meet at a seam" -- and it was
real: Task 10 committed a fourth pass (`_extract_scenes`, using
`extract/scenes.py` and `extract/pak.py`'s `scene_table`) to `extract/runner.py`
on `main` partway through this task, after this worker had already read the
pre-Task-10 file and wired up a first split with only three passes. Overwriting
`runner.py` with that first split would have silently deleted Task 10's work.
Caught by `git status`/`git log` before anything was committed; the split was
redone against the post-Task-10 `runner.py`, adding a fourth module,
`extract/scene_pass.py`, matching `resource_pass.py`'s shape exactly (including
the independent-manifest-read decision above, which Task 10's bolted-on
`_extract_scenes` had inherited from `_extract_resources`).

**Two of the brief's stated constraints do not hold, measured by grep.**
`ASSETS_SECTION` and `RESOURCES_SECTION` are not imported from
`extract/runner.py` by `repos/misc/asset_repo.py` -- that file defines its own
copy of `RESOURCES_SECTION` (and, since Task 10, `SCENES_SECTION`) as a bare
string literal, importing nothing from `extract`. Likewise `repos/version.py`
does not import `load_section` or `_safe_filename` -- it reads
`<version>/<section>.json` directly with its own `section()` method. The actual
constraint is narrower than stated: `store/capture.py` imports
`ASSETS_SECTION`, `RESOURCES_SECTION` and `DIGEST_LENGTH` from
`extract.runner`, and `cli.py`, `store/update.py` and the tests import
`extract_bundle`, `ExtractionReport` and `load_section` from there. All of
those keep working -- `extract/runner.py` re-exports the constants via
`__all__` -- so nothing broke, but the brief's named reason for keeping them at
that import path was not the real one.

`_safe_filename` was renamed to `safe_filename` (module `extract/sections.py`,
no leading underscore) because it is now used across a module boundary --
`extract/sections.py`'s own section pass and `extract/runner.py`'s
`load_section` -- and a leading underscore signals module-private, which it no
longer is.

### Task 03 — gathering the diffs

Not numbered: per the hazard note in `MASTER_STATE.md`, numbering in this file
is the architect's to assign. Sequencing was already settled -- Task 06 landed
first (decision 49), so this task moved the *finished* `logic/diff.py`,
canonicaliser included, into the package. Three things came up that the brief
did not anticipate; all three were resolvable by measuring the actual import
graph and the actual line counts rather than needing a preference call, so this
worker proceeded rather than blocking on them, and records the reasoning here.

**`logic/diff.py` had grown to 600 lines, not 374, because Task 06 added a
~250-line notation canonicaliser (decision 40) after the brief was written.**
The brief's own `tokens.py` -- self-contained, fiddly, worth reusing on its own
-- already argues for the split; the canonicaliser is the same shape again, at
roughly the same size, so it earns the same treatment. New module:
`diff/canonical.py` (`MINIFIED`, `normalise`, `unbracketed`, and the flip/fuse/
membership machinery decision 40 describes), 249 lines. Trimmed twice to land
under the package's 250-line cap without cutting any of the reasoning the
docstrings carry -- shorter sentences, not fewer facts.

**`write_rules`/`rules_of`/`load_rules`/`RULES_FILE` went to a new
`logic/rules.py`, not `diff/` and not `store/`.** The brief guessed they might
be archive concerns for Task 01's owner to claim. Measured by grep instead:
`store/capture.py` only ever wants the `RULES_FILE` constant, to build a path,
and `store/report.py` only wants `diff_rules`, the actual comparison. It is
`logic/markdown.py` -- squarely inside the `logic/` package, writing the
pipeline's own output -- that calls `rules_of` and `write_rules`. Leaving them
in `diff/` would have made `logic/` reach into the comparison package for its
own artefact: backwards from every other dependency in the tree, and the
opposite of what moving code into its own package is for. `logic/rules.py`
sits beside `logic/residue.py`, the other sidecar-artefact module of exactly
this shape. `diff/logic.py` imports `load_rules` from it for
`diff_logic_versions` -- one direction, `diff` depending on `logic`, matching
the existing `from logic.report import Decipherer` import the module already
had.

**The `render()` signature question the brief explicitly delegated ("decide
deliberately... say which you chose and why") was resolved by leaving every
`render()` exactly as it stood.** The brief offered two options -- move the
per-diff limits to construction time, or have the protocol carry them -- and
this worker chose neither: `cli.py`'s four standalone commands
(`sections-diff`/`assets-diff`/`logic-diff`/`data-diff`) expose `--limit`,
`--context`, `--full`, `--names-only` as genuine per-invocation CLI flags an
operator chooses at the command line, not fixed per-comparison defaults --
moving them into the constructors would only relocate the same parameter while
coupling *what changed* to *how much to print*. `Comparison.render(self) ->
str` only needs to be callable with zero arguments, which was already true of
all four (confirmed by `mypy --strict`, and now by
`tests/test_diff_package.py`, which builds a real `list[Comparison]` out of all
four and lets mypy check it structurally rather than trusting the brief's own
claim on faith).

**`store/report.py`'s `Changelog` was left as it stands, not rewritten to use
`diff.CombinedReport`.** Its own docstring already names this task as "where a
shared shape belongs, if one is wanted" -- but `Changelog` does more than loop
over comparisons: it handles a `MissingArtefact` per comparison (a capture that
never held what it needs, which must render as "not comparable", never as "no
changes"), and produces both a terminal report and a markdown page. Rewriting
that around the new minimal protocol would be a second, riskier change bundled
into a "moves, not rewrites" task, for a file `MASTER_STATE.md`'s Files column
for this task never named. `diff/__init__.py` instead gained a smaller,
genuinely new `CombinedReport` -- comparisons in, one render loop out -- as the
brief's design table asks for ("the Comparison protocol, and a combined
report"), and `store/report.py` only had its four import lines updated to the
new module paths. The acceptance criterion ("changelog renders all four
through one loop") was, on inspection, already true of `Changelog.render()`
before this task touched it -- it loops over pre-rendered `Comparison` bodies
today, which is a different (and older, private) `Comparison` dataclass from
the one this task added to `diff/__init__.py`; the coincidence of names is
noted here so nobody conflates the two.

**Found while verifying the real pipeline, not caused by this task:**
`logic-diff 1.18 1.19` now reports 278 changed rules, against the 13 quoted
everywhere else in these documents. `diff/canonical.py` is a byte-verbatim
copy of the algorithm this task moved, so nothing about *how* rules compare
changed -- only *which* rule sets are being compared. This is decision 52's
named boundary: the archive's 1.19 capture is in the post-Task-06 format,
1.18's is not, so the 260 rules whose reformat was structural rather than
notational cannot converge until both sides are re-run through the current
pipeline. 1.18's bundle is not one of the 93 fully-gone historical ones --
it survives as `idleon1.18.txt` in the 3.0 fork's `codefiles/` (decision 53) --
so re-capturing it is possible, just not done by this task. Recorded here so
whoever next runs `logic-diff` on these two versions does not re-diagnose it
as a bug in the move.

**Task 15's measurements, against build 1.19, matched the brief's own table
exactly:** 55 `save.<container>[<literal>]` containers, 52 of them not the
name of a shipped section, 1,794 call sites across those 52, and 24 ragged
indices still unidentified after filtering live against
`overrides/section_indexes.toml`. All four came out of a mechanical pass over
`exported/1.19/logic/_rules.json` and `docs/unknown-indexes.md` -- no figure
was hand-checked against the earlier hand-written document, and all four
agreeing with it independently is the actual verification that the earlier
counting was sound.

`logic/rules.py` changed shape mid-task, from another worker's concurrent
edit: `load_rules` now returns `RuleRecord` (with `.formula`, `.calls`,
`.state`, `.params`) rather than a bare string. `tools/questions.py` reads
`.formula`; `.state` -- the rewriter's own list of `save.` reads per rule --
was not used, because the version of `_rules.json` on disk at the time
predates the field (`RuleRecord.from_json` reads an old bare-string capture
with every list empty), so `.state` is currently always empty. Once a rebuilt
`_rules.json` carries it, `.state` is the more direct source for the same
analysis and worth switching to.

### Task 07 — the local app

Not numbered: another worker (Task 09, porting) was live in the tree the whole
time this ran -- see `MASTER_STATE.md`'s "Task 07 is done" for the four
decisions this produced and their reasoning; this section is measurements only.

**`RuleRecord` is the same class Task 15 found itself depending on mid-flight**
(see the entry directly above this one) -- the two tasks' concurrent edits to
`logic/rules.py` and `tools/questions.py` landed compatible with each other by
the time both were done, verified by the full suite passing (475 tests) against
the merged working tree, not by coordination between the two sessions.

### Task 25 — proposals and the suite

**The brief's `pyproject.toml` for the marker registration was wrong; pytest's
actual config lives in `pytest.ini`.** Measured: `pyproject.toml` has no
`[tool.pytest.ini_options]` table at all, so `markers = ...` would have gone
into a file pytest never reads for this project. Registered in `pytest.ini`
instead, next to `testpaths` and `pythonpath`.

**The shared bundle fixture deliberately catches a narrower set of exceptions
than every site it replaced.** Three of the five call sites caught bare
`except Exception`; `test_logic_markdown.py`'s already carried the reason not
to, in a comment: a bare `except Exception` around `Decipherer("1.19")` once
read a real signature error as "game not installed" and the test caught
nothing for a while. Narrowing the shared fixture to
`(GameNotFound, FileNotFoundError, OSError)` applies that lesson to all eight
tests the fixture now gates, not just the one that already knew it -- a
genuine bug in `Decipherer` fails the session loudly instead of being silently
skipped everywhere at once.

**Verified against the real 1.19 bundle, not only fixtures.** Re-ran
`logic --version 1.19 --markdown` after the schema change: 997 rules written,
264 still residue-flagged (matching the count already on record), 740 of them
with at least one call recorded and 691 with at least one state read -- the
first time either number has existed anywhere, since `_rules.json` previously
kept only the rendered text. `logic-diff 1.18 1.19` re-run afterward still
reports the same 278 changed / 3 added / 540 unchanged split as before the
change, confirming `diff.logic.diff_rules` (untouched) does not see the schema
change at all -- only the two call sites that read `.formula` out of it do.

**The data↔logic cross-reference (question 2) hits 34 of 61 repositories on
the real archive**, checked both ways it can fire: a resolver call
(`overrides/logic_ids.toml`) and a direct `Section[42]` read. Sample: `Cards/
CardRepo` links to `Stuff2.CardsCollected` and `Stuff2.UniqueCardsInGame`.

**The archive's own 1.18 and 1.19 both predate `RuleRecord`** -- captured
before this task ran, so `rules.json` on disk for both is still the flat
`function.rule -> str` shape. `RuleRecord.from_json` reads it back as a
body-only record rather than raising, and `rule_browser_context.detailed`
reports `False` so the page can say so, rather than showing empty Uses/Reads
fields with no explanation. Re-capturing either would show the new fields; this
task did not do that capture, deliberately -- the existing "re-capture 1.19"
item was already waiting on Task 09's first porting batch landing, and this
task ran while it was still in flight.

**`jinja2` was declared in `requirements.txt` ("Wiki output") but imported
nowhere in the tree before this task** -- grepped to confirm before asking.
Decisions 31 and 42's "no new dependency" reasoning assumed an existing usage
to match voice against; there was not one, so `templates/app/*.html` is the
first jinja2 usage in the codebase, not a continuation of an existing pattern.


## Task 09's second batch: the item repositories, 2026-08-26

**Seven repositories ported.** Coverage 58/160 (36%) -> **65/160 (41%)**.
`CardDropChanceRepo`, `FishingToolkitRepo`, `RecipeRepo`, `StampDescriptionRepo`,
`StorageOrderRepo`, `TrapBoxRepo`, then `SpecificItemRepo` on top of them, with
20 item models under `models/item/specific/`.

Export, before and after: **61 repositories, 24,261 rows, 23,998 keyed, 253
files, 12 problems** -> **68 repositories, 27,471 rows, 27,204 keyed, 307 files,
19 problems**. Tests 475 -> **510**. `ruff` and `mypy --strict` clean over
**303** files.

The 7 new problems are all deliberate and none is a bad value: 2 genuine
duplicate recipe names in the game's own data (`EquipmentRings36`,
`EquipmentPendant35`), and 5 lines counting the 41 items whose `typeGen` no
model claims (decision 79).

### Verified against 3.0 row by row

Three of the six leaves come out **byte-identical** to 3.0's published export:
`StampDescriptionRepo` (3 books), `FishingToolkitRepo` (30 keys),
`TrapBoxRepo` (7 sets). `StorageOrderRepo` matches at 90 keys.
`RecipeRepo` matches 3.0's 410 keys with 4 differences, every one explained.
`SpecificItemRepo` covers all 2,400 of 3.0's keys and adds 39.

Every remaining difference is intended, and each is a 3.0 defect or a
deliberate decision:

| Field | Rows | Why |
| --- | ---: | --- |
| `miscUp2` | 744 | 3.0's guard had its `not` on the wrong operand (decision 82) |
| `lvReqToCraft` | 140 | 110 obols 3.0 zeroed; 30 dungeon items where 3.0's `Integer` returned -1 and 4.0 records `null` |
| `lvReqToEquip` | 110 | the same obols |
| `dropChance` | 80 | decision 84 |
| `miscUp1` | 26 | 1 is the same `not` bug, 25 are keychain rendering |
| `stampData.i10` | 1 | `StampB10` carries `"\t1"`; 3.0's `Integer` could not read it and recorded **-1** |
| `cardData.effect` | 1 | `CardsG14` keeps its `{` placeholder, which 3.0 dropped |
| `sellPrice` | 1 | `MaxCapBagF12` is 6e34; 3.0 printed scientific notation, which decision 20 removes |

### Four bugs found in already-ported 4.0 code

Found by republishing values these repositories produce, and all four fixed:

1. **`Monster.name` was `TitleText`**, which damaged **34 of the 398 names**:
   `TV` -> `Tv`, `IdleOn 4th Anniversary` -> `Idleon`, `RIP Tide` -> `Rip
   Tide`, and every chest's `Chest(W1)` -> `Chest(w1)`. `TitleText`'s own
   docstring says it is for short category labels and never for prose. Now
   `DisplayText`. Changes `MonsterRepo.json` and `CardRepo.json`.
2. **Statue effects lost their capital to their marker.** `capwords`
   capitalises the first *character*, so `@base_damage` came out `@base Damage`
   on all 32 statues. Fixing `TitleText` globally was measured and rejected: it
   would turn `4th Anniversary` into `4Th Anniversary` in **324** other
   exported strings. Handled in `models/item/statue.py` instead.
3. **`repos/overrides.py` is not repository code** and models now have to
   import it. `models/item/specific/tables.py` is the single seam holding that
   import, so the day `overrides.py` moves out of `repos/` is a one-line
   change. Nothing else under `models/` imports from `repos/`.
4. **A subclass of a positional model inherits no columns.**
   `Model.__pydantic_init_subclass__` pops each `column()` marker off the
   shared `FieldInfo`, so the parent consumes them and the subclass gets
   `columns == {}`. Nothing in the tree relies on it -- the item models are all
   built from named values -- so it is recorded rather than fixed.

### Measurements the port rested on

- The item definitions hold **2,441 items** in three block shapes: 1,180 with
  `common`+`equip`, 1,225 with `common`+`consumable`, 36 with `common` alone.
  No item carries both.
- **53 distinct `typeGen`s**; 3.0's chain dispatched **44**. The 9 it missed are
  41 items: `aError` 23, `aRecipe` 7, `aTalentBook` 5, `NothingERROR` 5,
  `dExpOrb` 1 -- exactly the gap between 2,441 and 3.0's 2,400 published rows.
- The `consumable` block is really two shapes. Only the **222** items the engine
  registered through `Consumable` carry `Effect`/`Trigger`/`Amount`/`Cooldown`;
  the other 1,003 are quest items with the eight description lines and nothing
  else. Modelled as `DescriptionBlock` and `ConsumableBlock`, chosen by the keys
  present rather than by `registeredBy`, because `bCraft` items are registered
  both ways.
- **996 of 1,180** equipment items have `UQ2val == 0` and `UQ2txt == "0"`, which
  is what made 3.0's `miscUp2` bug visible on 744 published rows.
- All 110 obols carry `lvReqToCraft` 1, `lvReqToEquip` 1, `Upgrade_Slots_Left`
  0. 3.0 published 0 for the first two, so two of those three zeroes were
  invented.
- `MonsterRepo` has an entry named **`Copper`** -- a mining node -- as well as
  the item `Copper`. Card naming has to ask the item table first or `CardsC1`
  becomes "Copper Card" instead of "Copper Ore Card". 3.0 got this right and it
  is easy to get wrong.
- `PlayerCapacities` has **three** groups, not two: inventory bags, storage
  chests, and a material-bag capacity ladder of 16- and 17-column rows that has
  nothing to do with ordering. 3.0 read the first two by index and never said
  why.

### `ItemRepo` is further off than the brief said

The brief put it at ten dependencies. Through the closure it is about **30
repositories**: `SourceRepo` brings 16 of its own, and `DetDropsRepo` brings
`DropTableRepo`, `EnemyTableRepo` and `SubTableRepo`, which pull in the whole
enemy group. Decision 78 defers it on that measurement.

### Patch day, 2026-08-26 — the first real test of the four diffs

Build `1251d9b28be3` (23860451) → `25daf0ee63c5` (24933264). The diffs had never
seen a live patch before; they were built and tuned against archived versions.

**They work.** 25 new sections, 0 removed, **0 newly failing**, 23 changed size,
all small and coherent — a raid system (`fetchPlayerRaid`, `getRaidLineupList`,
`getRaidRewards`), plus `ArmoryUpg`, `BuffChanger`, `OrbletMarket`,
`RoyalResources`. Assets: 375 new, 0 removed, **153 redrawn**. Blobs 16,232 →
16,646.

Three things the patch exposed:

1. **The data diff was contaminated by in-flight work.** It reported
   `CardRepo: +1 ~272` — 272 cards with `category: null -> Blunder Hills`. That
   was Task 09's uncommitted model change, not the game. The standing rule caught
   it: *when a comparison reports implausibly much changing, suspect the
   comparison.* 272 of 273 cards changing in one patch is not plausible.
   **Never capture while a port is in flight.**

2. **The logic diff under-reports.** 73 rules were added; the report said 10.
   Measured: 63 belong to the new `RoyalG` function and are folded into
   `NEW functions (1)`, which is right, but the function's rule count is never
   printed so the numbers cannot be reconciled. Task 17.

3. **`tests/test_residue.py`'s corpus was never pinned.** It said "measured
   against the 1.19 bundle" and asserted `len(rules) == 997`. But
   `Decipherer(version)` uses its argument only to select annotation overrides —
   the source is `load_bundle()`, the *installed* game. So it always measured
   whatever Steam had, and the patch failed the build for no fault of the code,
   blocking every worker's step 5. The assertions are now a floor and a
   proportion; pinning it properly needs an archived bundle to decipher, which is
   Task 16.


## Task 24 — what the save-slot writes measured, 2026-08-27

Not numbered: per the hazard note in `MASTER_STATE.md`, numbering in this file is
the architect's to assign. The decisions are in `decisions/identification.md`
under "Task 24's decisions".

**The brief's headline figures were reproduced exactly, from a different pass.**
949 distinct written slots, and 22 writes inside a named dispatch branch -- the
same 22 the brief attributes to the rules corpus, arrived at here by intersecting
AST write sites with `logic.dispatch.logic_functions`. That the two agree is the
check that the counting is sound, not a coincidence worth restating.

**Named dispatch branches are useless here, and that is worth knowing before
anyone tries.** 1,070 branches carry **22** of the 8,077 writes, over **9** slots
-- `ArbitraryCode.AddChatMessage` alone holds 17. The strongest naming route this
codebase has for shipped tables (`tools/index_atlas.py`, decision 21) reaches
almost nothing here, because the game's rules read and its event handlers write.
The evidence that does work is the enclosing `_event_*` / `_customEvent_*` /
`_customBlock_*` name, which is a different mechanism entirely.

**A first pass with a regular expression under-counted the strongest evidence by
five and a half times.** Looking for `.h.<Name>` in the captured right-hand side
found 35 slots reading something named; climbing the access path on the tree finds
**192**. The regex missed every write whose value is wrapped
(`asNumber(getGameAttribute("X").h.Y[3])`) and every one where the name is the
container rather than a member. Recorded because the text-slice version *looked*
like it was working.

**Walking the value for names collects four times more noise than signal.** A
plain walk over the right-hand side returns `engine`, `getGameAttribute`,
`asNumber` and `round` alongside the one name that means something. Only the
member chain hanging off a `getGameAttribute` call is evidence, which is what
`extract/writes._reached_from` climbs.

**`idleon-efficiency` reads 156 `data.get` keys and only 69 of them are save
keys.** The other 87 are its own domain-model names (`players`, `alchemy`,
`cards`), stored in the same map. The brief's "160 save keys" counted both, and
the mapping deliverable it proposed to derive from that project would have
inherited the confusion. The game's own serialiser answers it instead: **199
`addSaveEntry*` calls, 175 entries, 174 keys**.

**Only five of their keys carry legible numeric-index bindings at any scale**:
`OptLacc` (109 transcribed), `Holes` (16), `Divinity` (5), `Spelunk` (3), `Rift`
(2). The rest are read whole and iterated, so there is no index to name. That is
the real size of the atlas, against the brief's crude estimate of 170 across 28
keys.

**Their richest source is comments, not field names.** `data/domain/world-4/tome.tsx`
carries around thirty slots as a `switch` whose cases are commented in prose --
"Fastest time to kill Efaunt", "Largest Oak Log sample" -- with the index passed
to a method that names nothing. A field-assignment harvester would have missed all
of them, which is one reason reading it by hand was the right call.

**Reading by hand also caught a contradiction inside their own atlas.**
`OptLacc[230]` is read as a podium count feeding a diminishing-returns curve
*and* as `thirdBattleUnlocked = (value == 1)`, seven lines apart in
`data/domain/world-2/killroy.tsx`. Both cannot be the slot's meaning. It is left
out rather than bound to either.

**Three slots are named twice over, independently.** `OptLacc[369]`: that project
reads it as `emperor.emperorKills` in one file and as "Current w6 boss kills" in
another, and the game writes it in `_customEvent_EmperorDed`. `OptLacc[262]` and
`[279]` are each named twice within their own code. These are the strongest
results this task produced and they are still proposals.

**The export did not move, measured rather than judged.** `repo/`, `list/` and
`ts/` for capture 1.20a are byte-identical exported with the old code and the new
-- 150 repositories, 652 files, 32 problems either side. Nothing downstream reads
`_savekeys`, and no save-slot name is confirmed, so no formula changed either.
`format: false`.

## Task 35 — what four real saves and the game's own answers measured, 2026-08-29

Not numbered: numbering in this file is the architect's to assign. The decisions
are in `decisions/identification.md` under "Task 35's decisions".

**The build a save belongs to is stated by both of them, and nobody had looked.**
The game reads its version from the server (decision 27), so nothing in a bundle
says which build it is -- but `_event_PLAY` refuses to start unless the server
agrees, and it names the numbers it will accept: `136 == GameVERSION || 137 ==
GameVERSION`. The save keeps the server's whole variable table, `GameVERSION`
among it. Scanned across all 49 archived builds, the accepted numbers rise
**strictly with the hand-assigned labels**, 1.00 accepting 111 and 1.20b
accepting 136. That is an independent check on 49 labels that could not
otherwise be verified at all.

**The pairing the brief called unproven is proven.** `latest.json` was served
`GameVERSION` 136, which exactly three archived builds accept, and those three
**differ from each other in 2 of 1,070 rules**. Both are named
(`RoyalG.MarbleDrop`, `Thingies.Filterslots`) and excluded from the oracle
comparison rather than compared quietly.

**A save dates itself and two of the four filenames are wrong.**
`TimeAway.GlobalTime` gives 2025-08-30, 2025-10-26, 2026-01-11 and 2026-08-25;
the file called `live-game-2025-08-23.json` was taken a week after its name. No
code reads a filename for anything.

**The game's own serialiser explains 775 of the newest save's 797 keys.** Of the
22 it does not: 11 are `CharSAVED_n`, which the game writes as a bare `5` with no
attribute behind it, so the extractor recorded no entry; the other 11 --
`servervars`, `playerNames`, `companions`, `CSver`, `ServerGems` and six `bun_*`
-- appear **nowhere in the bundle**. Those eleven are written by the server, and
that is the file-level form of the same fact that makes 848 slots unnameable
from code.

**Which build's key table is used barely matters, and that was measured rather
than assumed.** Loading the oldest save with build 1.00's table and with 1.20b's
places the *same* 711 keys identically. A newer table places more keys and never
different ones, so all four saves are read with the newest.

**742 of the 848 read-never-written slots have a real value.** 100 of the rest
are scratch state the game never saves (`DummyList`, `MonsterHP`, `Player`); 5
are past the end of this account's own lists, which is content one player has not
reached rather than a slot that does not exist.

**148 refutations, and no names.** 138 slots the write-inference calls flags hold
something other than 0 or 1 in the newest save -- `save.OptionsListAccount[106]`
reads 30, 33, 35, 45 across the four -- and 10 it calls counters hold text.
Nothing in a save named anything, which is the rule working rather than the
method failing.

**The length correlation is 78 coincidences and 6 candidates.** 96 save slots
hold a list; 78 are the same size as some shipped section; six share a word with
one. Against the shipped side, `docs/unknown-indexes.md` fills 3 rows of 46.

**`docs/unknown-indexes.md` was 12 rows stale.** The committed copy held 34
entries and regenerating gives 46 at 1.19 *and* at 1.20b, so the extra twelve are
not a change in the game. They are the `read by X, which reads several slots
here` rows, which the file has been able to produce since Task 29.

### Running the rules, and what the save was actually worth

**865 of 1,070 rules now run on both sides and every one agrees**, from 668. The
brief's estimate of 183 extra was met almost exactly: 193 statement rules run
where none did.

**Every disagreement the statement checker reported was its own defect**, found
and fixed, and each is now a test. The five that mattered:

- `return a, b, c` runs `a` and `b`. Converting it as an expression drops every
  assignment before the last comma, and 61 of 148 runnable rules "disagreed"
  over a cache the page had filled in and the bundle side never had.
- `s = (x = 0)` is worth 0, not a re-read of `x`. Returning the target made the
  two names alias, so a loop counter and the total it was accumulating shared one
  slot and the rule came out short.
- `e = getGameAttribute("DNSM"), e.h.X = 5` is the page's `cache.DNSM.X = 5` and
  needs the local to name the container; `e.h.X = t` is a copy and must not.
- `Object.prototype.hasOwnProperty.call(e.h, "X")` is the page's `X is set`.
- `Math.pow(-8, 0.37)` is NaN and `Math.floor(Infinity)` is Infinity. Python
  returns a complex and raises; following Python made 20 real rules unrunnable,
  and the comparison is against the game rather than against Python.

**The save does not buy the coverage the brief expected, and the brief's reason
was wrong.** It says a random environment cannot run a loop because "a made-up
length walks slots that do not exist". Measured: 868 rules run with a small drawn
`len()` and **865** with the real save. A bound only has to be *small* to
terminate, not real; the real lists occasionally spend the statement budget
instead. What a real save is for is the values being real, which is the
absurdity sweep's business and the oracle's, not this comparison's.

### The game's own answers

**87 of the recorded answers agree with our rules; 2 disagree, and both rest on
save state.** The recordings run 2026-08-24 08:02 to 2026-08-25 05:39 and the
save is 2026-08-25 00:32, so an answer about this account's progress can differ
by 16 hours of play without either side being wrong. The report says, per
disagreement, whether it read the save at all -- which is the difference between
"our rule is wrong" and "the account moved".

**94 more ran only by inventing a read**, and are counted rather than reported.
An answer resting on a number this checker made up is not a check.

**The 129 unmatched values are not functions we name differently, which the brief
said to establish before assuming.** They are `_customBlock_` functions taking
their arguments straight, with no string key to dispatch on, so `logic.dispatch`
never sees them. Measured: **the bundle defines 236 `_customBlock_` functions and
our corpus covers 57.** 180 are untouched, and that is a larger ceiling than the
205 rules the value check still cannot run.

**The absurdity sweep finds almost nothing, which is the result.** 1,661 runs
judged over the real save, 3,014 thrown away for having invented a read, and
**2** answers a game value could not be -- both `GamingStatType.FertilizerUpgCosts`
at 10^84, where the game's own cost curve may genuinely go.

**Two tools were reading the wrong save, and it was the sort of wrong that looks
right.** `sorted(saves.glob("*.json"))[-1]` puts `latest.json` *first* and
`live-game-2026-01-11.json` last, so "the newest save" was the second-oldest --
still a real save, with real numbers, seven months stale. Both now sort on
`TimeAway.GlobalTime`, which is also why no code in this task reads a filename
for anything.

## Task 38 — the game's own code, run without the game, 2026-08-29

**`N.js` loads outside a browser.** 24 MB, evaluated by Node in **under 300 ms**
with permissive stubs for the DOM, no error. It registers one entry point on
`lime.$scripts` and defers everything; calling that entry point defines every
rule function, still with no error and no canvas, audio, or network.

**237 rule functions, on seven objects.** `v` 46, `k` 42, `m` 41, `p` 40, `q` 33,
`x` 33, `Xe` 2 -- names the compiler reassigns every build, so they are
discovered rather than written down. **The deciphered corpus covers 57 of them.**

**The debug tool the brief rested on assumes a modded client.**
`__idleon_cheats__` occurs **zero** times in the shipped bundle. Confirmed live
before it was measured: the game was launched with `--remote-debugging-port`,
CDP answered, the page was reachable, and `window.frames[0].__idleon_cheats__`
was undefined. The whole bundle assigns to `window` fourteen times, every one of
them `requestAnimationFrame` or Howler audio.

**A closure cannot be read from inside the page**, which is why the CDP route
needed the debugger and why the offline route needs a splice. Both were built;
the offline one won.

### What the validation against a live client's answers found

Four defects, each of which looked like the game disagreeing with us:

- **One engine holder was set instead of all seven.** Each module has its own
  alias for the same Stencyl class, and 308 of 353 calls threw
  `Cannot read properties of undefined (reading 'getGameAttribute')`.
- **Attributes the save holds in pieces were dropped.** `Cards` is four keys and
  `EquipmentMap` two; taking only the fragment that *is* the whole attribute
  left them invented, and the rules reading them computed from an empty map and
  disagreed for no reason.
- **Three recorded files each hold a `global_bonus_1`.** Keyed by the bare name,
  one file's answer was matched to another file's call. The names are now
  qualified by their file.
- **34 large numbers were recorded wrapped** as
  `{"type": "large_number", "value": "2.76e+30"}` -- the recording tool's
  packaging, not the game's answer, and every one of them read as a difference.

### Where it stands, and what it cannot do

| Of 353 recorded calls | |
| --- | ---: |
| **Reproduce a live client's answer exactly** | **130** |
| Threw | 105 |
| Read a cache the game fills during its load sequence | 50 |
| Needed a read nothing can supply | 26 |
| Differ | 42 |

**A difference here is never about one of our rules**, because no rule of ours
takes part. It says the environment given to the harness is not the environment
the client had -- and two causes are established: the recordings run 2026-08-24
to 08-25 against a save taken 2026-08-25 00:32, so up to sixteen hours of play
separates them; and the environment may still be missing something.

**Warming the caches with the game's own rules is worth 8 agreements.** Running
the batch twice and discarding the first pass lets a memoising rule fill the
cache from the save with its own code: agreements 122 -> 130, cold-cache answers
59 -> 50. Nothing writes a cache but the game.

**What the harness cannot reach, and why.** `DNSM.CompanionBon` is written
inside a scene `init` handler. That is the game's load sequence, needing actors
and a scene nothing here can credibly stub, so `Companions` answers 0 -- which is
what the game answers on a cold cache, and is a real answer to a different
question. The bonuses that multiply by it come out **exactly three times small**,
which is how the cause was found. The four attributes nothing can supply are
`PixelHelperActor` (live actor state), `SkillLevels`, `ItemDefinitionsGET` and
`Number2Letter`.

**A red herring worth recording so nobody chases it twice.** The game exited
twice during the live experiments, once with the debugger attached and once with
nothing attached. Windows logged no Application Error either time -- only
`RADAR_PRE_LEAK_64`, its memory-*growth* diagnostic, on a machine with 36 GB
free. The second exit was the maintainer closing it, and the first was never
explained. Neither was the debugging port.

## Task 39 — our rules against the game's own functions, 2026-08-29

The question this project had never been able to ask. Every check before it put
two of *our* readings of the bundle against each other, so a mistake shared by
both was invisible to all of them. This puts our deciphered rule on one side and
the game's own compiled function on the other, over one real save.

`python -m idleonwikibot.tools.rules_against_the_game`, at 1.20b:

| Of 4,964 questions put to both sides | |
| --- | ---: |
| **Agree** | **1,527** |
| **Differ** | **14**, across 5 rules |
| The game's own code threw | 2,225 |
| The game read a cache it fills at load | 536 |
| Our answer needed an invented read | 460 |
| The game needed a read nothing can supply | 128 |
| Our evaluator could not run it | 67 |
| The game has no function of that name | 7 |

**337 distinct rules compared at least once.** The five that disagree --
`FarmingStuffs.MarketCostType`, `FishingToolkit.POW` and `.SPEED`,
`Holes.LampWishCost`, `Holes2.Cost_FountainUPG`, `PetStuff.TotalTrekkingREQ` --
are the first candidate defects in the corpus that anything has ever been able to
point at, and are for a person to read rather than for a tool to decide.

**Two real fidelity defects were found on the way, both ours and both in the
evaluator rather than in a rule.**

- **`asNumber` belongs in the arithmetic, not in the read.** The game spells
  most of its table entries as strings, and coercing at the point of reading
  looked equivalent. It is not: it turned `"1"` into `1.0` *before* a
  comparison, so `"1" == CustomLists.HolesBuildings[...][4]` went false where
  the game's went true, and `Holes.BuildCost` returned **50 where the game
  returned 6**.
- **`==` is JavaScript's, not Python's.** `"1" == 1` is true in the compiled
  game and false in Python. Fixing the first defect surfaced 67 differences that
  were all `10` against `"10"`.

Neither changed the page-against-bundle check: **865 of 1,070 rules, still zero
disagreements**, before and after.

**Two artefacts of the comparison itself, found and removed.** Warming the
harness's caches while our evaluator answers a cache read with 0 made
`FishingToolkit.POW` differ 10 against 0 with nothing wrong on either side, so
both sides now run cold. And within one batch an earlier call filled a cache that
a later one then read warm, so the same rule answered differently depending on
what had been asked before it; the caches are reset per call.

## Task 37 — the rest of the statement language, 2026-08-29

**865 of 1,070 rules run on both sides -> 973, and 0 disagreed at any point.**
That is the headline and it is also the disappointment: no defect fell out of
the 108 rules this opened up. Every measurement is in `state/logic.md`; what
belongs here is what the work found that the brief did not expect.

**The brief's largest group was two groups.** It counted 41 rules whose loop is
"not over a range" and called them a rendering job. Ten of them are counted
loops the page had already put in the right shape and then annotated -- Task
29's `# walks save.Grimoire[0..len(…) - 1]` -- and the annotation stopped the
header ending in the colon the reader finds it by. A checker fix, worth 10. Of
the 31 that really are uncounted, rendering them `while cond:` unlocked **6**;
the other 25 carry an assignment or a comma effect inside the condition and are
unreadable in any spelling. The brief's "fix `logic/` and the checker follows
for free" was right about the shape and wrong about the size.

**The bundle's `e++` was worth 1 rule, not 11.** Rendering a bare counter step
as `e += 1` let the page be read for 11 more rules, and all 11 then stopped on
the *bundle* side at `(e = getGameAttribute("DNSM")).h.X = []` followed by
pushes. The two halves of the object-constructing group are further apart than
they look: 12 rules stop on the page at `new StringMap()` and 20 stop on the
bundle at the assignment-as-receiver, and they are almost disjoint.

**Deciding a convention too early cost 21 rules, and it was only visible
because the count went down.** `hasOwnProperty(x, k)` is `x.k is set` when `x`
is the developer's cache and `k in x` otherwise, and the obvious reading of
that -- "probe if rooted at cache, membership otherwise" -- took 972 rules to
951. The compiler parks a container in a bare local more often than it names it,
and only the statement runner's alias table can say what a local holds; at
conversion time the honest answer is "not known", and the right rule is
"membership only where the root is *provable*". A count that falls is the
cheapest possible way to learn that, and it is an argument for measuring each
convention on its own rather than in a batch.

**The dumb class scan misfires exactly once, and says so.** `value_bundle`
reads the bundle's `X.__name__ = "..."` registrations itself rather than
importing the page's resolver, and without the page's per-site scope walk it
resolves `Breeding.crystalmob_DropMulti`'s own input `t` to the class `Easing`.
One rule of 1,070, reported as spelled differently on each side rather than
quietly agreed about. That is the shape a second implementation is supposed to
fail in.

**32 rules still name different reads on the two sides, and 17 of them look
like the two sides reading genuinely different slots.** They are listed in
`state/logic.md` and they are the most valuable thing left in this corpus: the
read-spelling check is what stops them being reported as disagreements, so a
real defect would be sitting in exactly this group. `Stuff2.CardsCollected` is
the shape to expect -- the compiler reuses one letter as a loop counter and then
as a string key within the same iteration, and the page inlines the string while
the bundle side keeps the letter. Reading them by hand is a task of its own.
