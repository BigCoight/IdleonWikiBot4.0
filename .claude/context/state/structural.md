# Structural debt

**Measured, not estimated. Re-measure before trusting it.**

## The narrative, removed 2026-08-30 (Task A44)

**Measured before:** 411 marker occurrences across 159 of 546 package files --
`decision N` 295, `Task N` 52, `2026-` 44, `the maintainer` 39 -- plus **221
references to the 3.0 fork across 138 files**, which the brief's grep did not
count and which was the larger half. `tests/` carried another 232 across 54 of
its 80 files.

**After:** four in the package and three in `tests/`, every one of them data
rather than narrative:

| Survivor | Why |
| --- | ---: |
| `checks/harness_oracle.py` x2, `checks/oracle.py` | the oracle recordings' own timestamps, which are what says how far apart the recordings and the save are |
| `saves/save_slot_report.py` | a table heading naming the four saves by their dates |
| `tests/test_port_coverage.py`, `tests/test_questions.py` x2 | literal strings inside test fixtures |

**45 references to 3.0 survive and all are live**: `validate --reference` points
at a real 3.0 export on disk, `port/` and `port_coverage` read a real 3.0 tree,
`unread_sections` measures against it deliberately, and the JSON and TypeScript
layouts mirror it so the two can be diffed.

**The sweep: 305 files, 1,582 insertions against 1,691 deletions.** Formal is the
target rather than short, so it is close to a wash -- what left was the story, not
the specification.

**The export is byte-identical across it.** 652 export files and 60 logic pages,
exported from 1.20c before the first edit and again after the last, diff empty.
That is the check that says Part One moved no behaviour.

## The suite, 2026-08-30 (Task A44)

| Run | Wall | Tests |
| --- | ---: | ---: |
| before, serial | 180s | 2,182 |
| before, `-m "not slow"` | 134s | 2,162 |
| `-n auto`, nothing else changed | 78s | 2,182 |
| **now, the default** | **41s** | **2,182** |
| **the fast loop**, `-m "not archive and not slow"` | **15s** | **2,108** |

**86 tests are the entire cost.** The other 2,096 run in 15 seconds, which is why
nothing is sampled.

`test_monster_sheets` **62.5s -> 14.5s**, every one of its 9,976 sheet checks
intact. `ImageCache()` was not the cause -- constructing one is 0.00s. The cost
was three duplicate reads: `held()` reading all 50 captures' `data.json` once per
test, a second full re-read inside one test's own loop, and 9,976 picture reads of
226 distinct pictures.

Distribution modes, three passes each on 24 cores: `load` **41/41/37s**,
`loadfile` 57/57/58s, `loadscope` 60-74s.


## The layout, since decisions 102 and 169

All the code is under `idleonwikibot/`; **the machinery is one level further
down, in `core/`** (decision 169). This file names packages without either
prefix, because the stage is what matters and the prefix is on all of them
equally -- `extract/` means `idleonwikibot/core/extract/`.

```
idleonwikibot/  models/ repos/ overrides/   <- the three a person adds to
                reports/                    <- what the tools write, for reading
                core/                       <- the machinery
                paths.py __init__.py __main__.py
   core/        app cli diff export extract harness logic naming save
                sprites store tools
generated/      sections/ exported/ cache/   -- deletable, two commands rebuild it
archive/        NOT regenerable, the only copy there will ever be
outside_data/   saves and recorded answers -- evidence we cannot produce again
tests/ docs/
```

**Measured 2026-08-29, after Task A40:**

| | Files | Lines | |
| --- | ---: | ---: | --- |
| `models/` | 206 | 7,818 | ← a person adds here |
| `repos/` | 179 | 9,205 | ← a person adds here |
| `overrides/` | — | TOML | ← a person adds here |
| `reports/` | — | markdown | generated, never hand-edited |
| **`core/`** | **157** | **38,066** | the machinery, in eleven packages |

Inside `core/`: `tools` 35/9,768, `logic` 21/6,011, `store` 19/5,440, `diff`
11/4,033, `extract` 21/3,732, `cli` 21/3,552, `app` 7/1,743, `export` 7/1,486,
`sprites` 6/853, `save` 4/836, `harness` 4/590.

**`tools/` is five subpackages** (decision 170), grouped by what each module
imports rather than by filename: `checks/` (15 modules -- the four
`against_bare*`, the `value_*` and `statement*` families, `oracle`,
`harness_oracle`, `absurdity`, `rules_against_the_game`), `assets/` (4),
`saves/` (2), `port/` (3), `reports/` (6).

**The four `against_bare*` modules are four different checks, not four
generations of one tool**, and must not be consolidated: names, then constants,
then operators, then evaluated values, each docstring naming what the one before
it cannot see.

The root holds **12** entries. The command is `python -m idleonwikibot`, with
**no install step**: `-m` puts the working directory on `sys.path` by itself.

**The move cost 627 import references and nothing else.** A missed one is an
`ImportError`, caught by mypy and 2,148 tests. **The risk was the documents** --
57 lines across 11 live files, plus six generated reports that were regenerated
rather than hand-edited. The pattern, for the next mover:

```bash
grep -rn "idleonwikibot[./](app|cli|diff|export|extract|harness|logic|save|sprites|store|tools|templates)" docs/ .claude/context/ .claude/standards/ .claude/MASTER_STATE.md README.md idleonwikibot/reports/ | grep -v "idleonwikibot[./]core[./]"
```

**`.claude/tasks/done/` and `.claude/prompts/done/` are deliberately not
rewritten.** A finished task says what a worker was told at the time; editing it
to name paths that did not exist then makes the record lie about its own date.
So that grep needs its scope, and the scope is the argument.

**Two things nothing type-checks caught the move out**, and both are worth
remembering because neither would have failed a test:

- `harness/runner.js`, reached through `PACKAGE_ROOT / "harness"`. The old
  spelling still *resolved* -- to a path that no longer existed. Now anchored on
  `__file__`, so the file travels with the module that runs it.
- `docs/adding-a-data-type.md`'s import examples had said
  `from models.base import Model` since decision 102 invalidated it. **Nothing
  runs a document.**

## The trend, not the series

| | 2026-08-23 | 2026-08-26 | 2026-08-31 (Task A48) |
| --- | ---: | ---: | ---: |
| Python files | 225 | 359 | **683 checked** |
| Functions over 40 lines *of code* | 20 of 530 (3.8%) | 43 of 1,661 (2.6%) | **60 of 2,285 (2.6%)** |
| ... counting the docstring too | — | — | 142 (6.2%) |
| Functions nested 4+ deep | — | — | **29**, and none over five |
| Files over 400 lines | — | — | **35**, from 34 |
| Root entries | — | 13 | **12** |
| Tests | — | 928 | **2,409** |

**The share of long functions is where it was in August, over a tree that has
grown four times.** Nothing here needs tearing up.

**Two of those rows are new because the old counting was wrong, and both
corrections matter more than the numbers** (decisions 215-217):

- **Length is counted in code**, docstring excluded. The old count said 142 and
  the honest one says 60; the 82 in between are functions that were documented
  rather than long. `sprites/animate.py:split` is 59 lines and **11 of code**.
- **Depth is counted with `elif` chains flattened.** Naively an `elif` is an `if`
  inside the previous `else`, so 83 functions look four-deep and 29 are.
  `app/server.py:_route` measures **13 naively and 1 in fact** and was for a
  while the tree's worst-named problem while being a flat dispatch table.
  **Nothing was changed for depth**, because there was nothing there.

The pre-Task-01 debt table was deleted rather than annotated: three of its seven
rows named modules that no longer exist, and **a table of solved problems reads
as a list of open ones.**

**Standing exclusions**, both long because the grammar is: `logic/rewrite.py` and
`extract/evaluate.py` — one method per syntax node.

**`run_update` is 84 lines and 43 of code**, having been 69 when decision 106
was written. The exception holds; the figure came out of 106, because a decision
whose measurement no longer matches is how an exception becomes a licence.

**The six kinds that account for all 60 over the cap** are in
`standards/coding_style.md` with the reason each is the clearest form. The
sixth — a document with headings, of which `store/sprites.py:write_report` was
the 162-line example — is the one kind that gets split rather than excused.

**Files over 400 went up rather than down, 34 to 35, and that is the honest
cost of the work.** A split function is longer than the one it replaces: each
part takes a signature and a docstring saying what it is for. `store/sprites.py`
went 745 → 821 and `export/images.py` 606 → 644 for exactly that reason. The one
file split as a *file* -- `simplify.py`, 1,415 -- became 265, 482 and 753, so it
also contributed one: two of the three are still over the cap, and cutting
either further would be cutting a group of passes that call each other. **The
file cap is the weakest of the three numbers here**, because a file's length
says less about whether a person can read it than a function's does.

**`tests/test_imports.py` is one parametrised case per module**, and exists
because **`mypy --strict` does not execute anything and therefore cannot see a
circular import** — Task A08 wrote one and only found it by running the tool.

## Conventions that are enforced, not just stated

**One model per file, one repository per file.** Restored 2026-08-26; five files
held two things each. A shared row reader moves to the model whose row it reads,
never into a third module, and a shared boundary constant is stated once so two
repositories cannot disagree about it.

**A module named `base.py` is skipped by the registry**, which is how an abstract
repository stays out of discovery.

## Three bugs worth not repeating

**The asset-family report was not reproducible.** `_tables_near` returned a `set`
feeding a `Counter`, and `most_common` breaks ties on insertion order — so
**string hash randomisation reordered the report between runs of identical code
over the same bundle.** Two runs produced different documents, which is
indistinguishable from the game having changed. Now sorted and verified stable.

**The sprite GIFs were not reproducible either, and it was a different cause.**
Measured 2026-08-31 on 1.20c: two runs of unmodified code produced **590 GIFs of
which 0 were byte-identical**, same sizes, first differing byte inside the global
colour table. **`PYTHONHASHSEED=0` did not fix it** -- not the string-hash class
above. `sprites/transparent_gif.py` invented the transparency colour with
**unseeded `randrange`**, and `_adjust_palette` filled every unused slot of the
256-entry table with it. The only unseeded RNG in the package.

**Fixed by Task A52, and the interesting part is the constraint nobody had
named.** A deterministic colour derived from the palette is byte-stable and
*wrong*: Pillow's writer drops a frame whose bytes match its predecessor and does
**not** give its duration to the frame it kept, so two identical frames become
one and the animation gets shorter. Measured, that collapsed **16 of 590**
animations, one from 24 frames to 17 -- all of them animations whose every frame
is the same picture, so nothing visible moved, but the loop did. The unseeded
draw had been keeping identical frames apart by accident.

So the colour is searched for on a fixed RGB lattice **from a point decided by
the frame's ordinal**. After: **590 of 590 byte-identical** across two full
exports into two roots, and over 6,768 frames every visible pixel and every alpha
value identical to the pre-change output with no frame count altered. Decision
221. The two bugs share a symptom and nothing else, which is why the first one's
fix did not catch it.

**A narrowed `except` is the point of an `except`.** `Annotate._section` caught
`Exception`: a resolver naming a section this build does not ship is not fatal
and should be swallowed, but **a section that exists and will not parse is a
different thing and was being swallowed too.** Narrowed to `SectionNotFound`;
`_steam_roots` narrowed to `(ImportError, OSError)`.

## Dead code, and why each went

Eight module-level names nothing referenced anywhere. Two are worth keeping the
reason for:

- **`models/item/item_detail.py:CRAFT_CATEGORIES`** — a frozenset nothing
  validated against, **which read as though the parser did.** The ten labels are
  now in the field's own `#:` doc, with a note that they are deliberately not a
  whitelist.
- **`extract/resources.py:names_by_asset`** — superseded by
  `AssetRepo._resource_names`, which reads the same table **and additionally
  explains the actor/sprite distinction.**

## What 168 repositories actually describe (Task A68, 1.20d, 2026-09-01)

**Every figure re-measured from a fresh export off the 1.20d capture.** The
committed `generated/exported/latest` was stale at the time -- 165 repositories,
missing `BehaviourRepo`, `GameAttributeRepo` and `MapLayoutRepo` -- so anything
measured off it undercounts by three.

`reports/repo-overlap.md` and `core.tools.reports.repo_overlap` hold the sweep.
**168 repositories, 795 pairs sharing at least one key, 584 at 90% containment
or better**, sorted:

| Kind | Pairs |
| --- | ---: |
| same identity | 6 |
| subset | 112 |
| shared input, different subject | 0 |
| coincidence | 466 |

**466 of the 584 are positions inside positions**, and that is the headline.
34 of the 168 repositories key by number, and any two of those share every key
of the shorter one. The overlap corpus is 80% noise by construction.

**The 6 identities are three families and one resolved pair:** the item trio
(`ItemRepo`/`ItemDetailRepo`/`SpecificItemRepo`, 2,461 rows, three pairs),
`EnemyRepo`/`MonsterRepo` (409), `PetRepo`/`PetStatRepo` (68), and
`MapPortalsRepo`/`MapSceneRepo` (327).

**`MapPortalsRepo`/`MapSceneRepo` is real identity wearing a numeric key**, and
the chain is three links, each with an offset sweep or the game's own code:

- `RiftStuff.eclipseSkulls` and `WorkbenchStuff.OverkillQTY` both evaluate
  `MapAFKtarget.indexOf(<monster>)` and feed the answer straight into
  `MapDetails[that][0][0]`. The game states the shared index.
- The 7 maps `MapName` calls a Town are exactly the 7 whose `MapAFKtarget` is
  `Nothing` -- 7/7 at offset 0, 0 or 1 at every offset in -3..+3.
- 64 rows of `MapMainNPC` name an NPC whose actor is compiled into the map file
  called `MapName[i]`, against 3, 2, 0 and 1 at the neighbouring offsets.

**The other four equal-length pairs are coincidence** -- `ArenaBonus`/`RiftTask`
(16), `CarryCapacity`/`OrionUpgrade` (9), `SummonUnit`/`Worship` (8),
`BellBonus`/`TaskUnlocks` (7). None shares a section; no rule in the corpus
reads a section of both; nothing outside their own length joins them.

**Screening for a same-length table that names the slots is worse than useless
here**, and this is decision 24 measured inside one report: the screen offers
`AdvancedOptions` (the options menu) for the arena's 16 and `PowerSuffixes` (the
`K`/`M`/`B` number suffixes) for the bell's 7, and offers *nothing* for the one
pair that is real, because `MapName`'s 327 slots hold only 167 names and 160
copies of the padding `z`.

**Shared input is measured and is nearly worthless.** 12 of the 172 sections
declared by name are read by more than one repository; **11 of the 12 are read
by repositories with not one key in common.** The exception is `ClassNames`,
where `GameClassRepo` and `TalentTreeRepo` share 28 keys -- a subset, not a
merge.

**The talent family is five repositories reading four different sections**, and
`category = "Talents"` is an output folder rather than a source: four are
written there and `LegendTalentRepo` is written under `Worlds/7`.

| repo | rows | reads |
| --- | ---: | --- |
| `TalentRepo` | 680 | `TalentIconNames`, `TalentDescriptions` |
| `ActiveTalentRepo` | 93 | `scripts.CustomMaps` |
| `LegendTalentRepo` | 40 | `LegendTalents` |
| `TalentTreeRepo` | 33 | `ClassNames`, `TalentOrder` |
| `TalentEnhancementRepo` | 11 | `TalentEnhDisp` |

The only pair sharing any key is `TalentEnhancementRepo` inside `TalentRepo`, at
**11 rows** -- and those are real, because `TalentEnhDisp` is shipped as a
mapping keyed by the talent's own id rather than as a list to be numbered. A
subject in common, not an array. `ActiveTalentRepo` reads
**`scripts.CustomMaps`**, not `AFKactivity`/`AFKrange`/`AFKtype`: those three are
field names inside it.

**The item trio disagrees with itself, which no join can paper over.**
`ItemDetailRepo` and `SpecificItemRepo` differ on `displayName` in **280 rows**
and on `Type` in **128**, and in both the specific side is the better answer:
all 280 are cards, where the common block publishes the game's `DONTFILL` and
the specific one resolves the real card name; the 128 are narrower types
(`Combat Stamp` against `Stamp`). So merging the trio is not a mechanical join
-- it has to state which side wins per field.

**Who consumes what, measured against `../idleon-efficiency-main/data/domain`:**
161 vendored `data/*.ts` files, 117 sharing a name with one of our repositories,
**64 of those imported by the fork's own code.** Of the merge candidates the
fork imports `ItemRepo`, `ItemDetailRepo`, `EnemyRepo` and `PetStatRepo`;
it vendors but never imports `SpecificItemRepo`, `PetRepo` and `MapPortalsRepo`;
and it holds no file at all for `MonsterRepo`, `MapSceneRepo` or
`TalentEnhancementRepo`.

**`EnemyRepo` already contains `MonsterRepo` whole**, as its `details` field, so
`MonsterRepo.json` is 199 KB of duplicate. **`core/wiki/item.py` already joins
`ItemRepo` to `SpecificItemRepo` by hand** to write item pages.

### The key sweep was incomplete, and the maintainer caught it

**Everything above this line was measured by comparing key sets, and a key
comparison cannot see a family keyed two ways.** The talent finding above -- five
repositories sharing eleven rows -- is what that method produces, and it is
wrong about the subject even though every number in it is right.

**Re-measured on identities**, meaning each row's key plus its `internal_name`,
`display_name`, `name` or `pet_id`, with numeric values refused for the same
reason keys are:

- **`ActiveTalentRepo` and `TalentRepo` share 92 of 93 subjects and not one
  key.** The talent list keys by position, the attack moves by the move's name.
  Every one of the 92 matches exactly one talent; the 93rd, `FROM_DOWNTOWN`,
  matches none and is why `ActiveTalentRepo` still writes a file.
- **`FeatherRepo` = `OrionUpgradeRepo` + `PoppyUpgradeRepo`**, exactly and in
  order: Feather rows 0-8 are Orion's nine and 9-28 are Poppy's twenty, values
  identical, column names differing. All three read `Owlz`. The key sweep filed
  this as *shared input, different subject*.
- **`VialRepo`'s 86 vials are already `BubbleRepo` rows**, under the cauldron
  `Vials`, and `VialRepo.item` equals the bubble's first requirement in 86 of 86.
  Also filed as shared input.
- `TalentTreeRepo` lands **428 references** in `TalentRepo` and is per class, not
  per talent. `LegendTalentRepo` shares **0 of 40** names with the talent table.

**The lesson is the one this file already records twice, in a new place: the
measurement decides the answer, so measure the thing you mean.** "Do these two
share keys" and "are these two about the same things" are different questions,
and the first was asked because it was the cheap one.

**The name sweep has its own failure mode and it is loud rather than quiet.**
`AssetRepo` shares a name with 28 other repositories, because a picture is named
after the thing it depicts. A shared name is a weaker claim than a shared key --
a repository can name a thing it merely refers to -- so the report keeps the two
sweeps in separate sections rather than adding their counts.

**Numbers must be refused in the name sweep too.** The first attempt included
`id` fields and produced 74 findings, most of them positions wearing a new
costume -- `ArenaBonusRepo` "matching" `MapNameRepo` because both have an `id` 0
through 15. Refusing numeric values takes it to 33.

### The rule the merges follow (1.20d, 2026-09-02)

**A parent is added and nothing is ever taken away.** The maintainer's call,
after this task had spent five commits retiring files: every table a parent joins
stays published exactly as it was, because a reader holding one key wants that
table and a consumer importing it by name has to keep working. Task A68's first
pass removed seven exported files; all seven are back.

**170 repositories**, from 168. Two parents added -- `MapRepo`, joining the four
map tables under the map's own name, and `TalentDetailRepo`, which is the old
`TalentRepo` renamed so the parent could take the good name. **No exported file
was removed.**

**Five surviving files changed.** Four gained fields only: `BubbleRepo`
(`chance`), `PetRepo` (`displayName`, `world`), `OrionUpgradeRepo` and
`PoppyUpgradeRepo` (`bonus`). The fifth is `TalentRepo`,
whose `description` and `bonus` moved inside its new `detail` block --
byte-identical to the old file, still published under `TalentDetailRepo`.

**`Repository.exported` and the `[retired]` table were built and then removed.**
Under this rule no exported file ever disappears, so the switch can never have a
user and its test would assert an empty set for ever. Worth recording because
the machinery was sound and the need for it was invented.

**The item trio stays three files, on the maintainer's call.** A parent was
built and withdrawn. What the exercise measured is worth keeping, because it is
the cost of embedding a polymorphic row anywhere:

- **Pydantic serialises a field to its declared type.** A stamp embedded as a
  `BaseItem` publishes five fields and drops its bonus, its id and its whole
  stamp block -- silently, with the row count still right. `SerializeAsAny`
  fixes it, 2,461 of 2,461 exact.
- **Annotating the union of all twenty instead is worse**, and this was measured
  rather than reasoned: smart matching validated **151 of 2,461 rows as the
  wrong member**, stamps arriving as descriptions, which loses the same fields
  *and* mislabels the row.
- **The TypeScript type follows neither way.** The interface says
  `BaseItemModel`, so a consumer typed against it cannot reach `stampData` even
  when the JSON has it. Making a *field* carry the union means teaching
  `ts_export` what `row_models` already does per repository.

**Fourteen repositories are already embedded whole in a field of another**, and
the report now has a kind for it. `RecipeRepo` is `ItemRepo.recipe`, `CardRepo`
is `SpecificItemRepo.cardData`, four sit inside `EnemyRepo`, and so on. Neither
a key nor a name comparison can see this shape; both call it a `subset`, which
reads as *cross-reference, do not join* when the truth is the opposite -- the
join is done and the parent is already there. Naming it moved **10 pairs** out
of `subset`, `same identity` and `coincidence`.

**What still matters about an embedded pair is what the carrier does not
reach.** 6 of the 14 are complete. The rest are not, and the count is what says
whether the carried repository still has to be published on its own:
`TalentRepo` carries 92 of `ActiveTalentRepo`'s 93, and the 93rd is the whole
reason that file exists. Counted over the **ordered** view, which is what a
repository publishes in full -- so these totals differ from the keyed counts
elsewhere in the report, and the report says so rather than leaving a reader to
find `MapDataRepo` at 327 in one table and 116 in another.

## Where every item comes from (Task A71, 1.20d, 2026-09-02)

**Fifty repositories name an item id and half of them are not saying where it
comes from.** The verdicts live in `overrides/names/item_routes.toml`; the live
figures are regenerated into `reports/item-routes.md`.

| Verdict | Repositories | The biggest |
| --- | ---: | --- |
| `Source` | 14 | `EnemyTableRepo` 693, `CodeGrantRepo` 294 |
| `SourceAndUse` | 4 | `RecipeRepo` 701, `NpcRepo` 406 |
| `Use` | 7 | `BubbleRepo` 146, `VialRepo` 86 |
| `Mention` | 25 | `AssetRepo` 2,415, `SlabItemSortRepo` 1,927 |

**Coverage, before and after the mining:**

| | before | after |
| --- | ---: | ---: |
| `SourceRepo` rows / entries | 1,684 / 2,771 | **1,971 / 6,781** |
| `UsesRepo` rows / entries | 608 / 1,625 | **613 / 1,810** |
| `DetDropsRepo` rows / entries | 826 / 5,835 | 826 / 5,835 |
| items with no source | 732 | **574** |
| items genuinely unaccounted | 673 | **527** |
| items with no recorded use | 1,853 | **1,848** |
| `SourceKind` values emitted | 10 of 13 | **15 of 16** |

**The 158 that gained a source, by the route that found them:** `CodeGrantRepo`
123, `FishPoolRepo` 22, `RefineryCostRepo` 9, `WeeklyShopRepo` 5,
`TaskShopDescRepo` 2. Twenty-eight of the 158 are sourced *only* by a run-time
family choice and carry `runtime`. **Nothing lost a source.**

**The `Drop` route was reading half the drops.** `SourceRepo` read a monster's
own list and never the shared tables, which reached `DetDropsRepo` alone -- 98
items the project already knew a monster drops carried no `Drop` source, and
that difference is the whole of the 828-versus-732 gap between the two ways of
counting an item as sourced. `Drop` entries 1,043 -> 4,416.

**The code search, on the 1.20d bundle.** Every call name in the bundle -- 3,592
distinct, 403,347 calls -- shortlisted on anything reading like giving,
dropping, rewarding or unlocking:

| Call | Calls | Literal first argument | Items | New sources |
| --- | ---: | ---: | ---: | ---: |
| `_customBlock_DropSomething` | 328 | 227 | 113 | 50 |
| `_customBlock_GiveItem` | 195 | 171 | 87 | 45 |
| `addNewItem` | 36 | 36 | 36 | **0 -- a registry** |
| `_customBlock_givReward` | 24 | 23 | 23 | 0 |
| `_customBlock_UnlockHint` | 61 | 0 | 0 | 0 |
| `_customBlock_giveEXP` | 41 | 0 | 0 | 0 |
| `_customBlock_GenerateMonsterDrops` | 33 | 0 | 0 | 0 |
| `_customBlock_DropOdds` | 9 | 0 | 0 | 0 |
| `_customBlock_AddChest` | 3 | 0 | 0 | 0 |
| `requestLoot` | 2 | 2 | 0 | 0 |
| `addNewQuest` | 1,017 | -- | 226 unaccounted named | 0 -- they are quest *costs* |
| `addNewMonster` | 411 | -- | 31 | 0 -- resource-node ids |

Two shapes found and not mined: `InventoryOrder[i] = "<item>"` (9) and
`EquipmentOrder[i][j] = "<item>"` (3), which put an item straight into a slot.

**Computed arguments refused: 101 of 328 `DropSomething` and 24 of 195
`GiveItem`.** Thirteen families were recovered from a literal head and one --
`EquipmentNametag` -- refused, because its numbering skips 6, 38, 39 and 40.

## What improves a stat (Task A73, 1.20d, 2026-09-03)

**Re-measured, and four of the brief's figures did not hold.**

| | brief | measured |
| --- | ---: | ---: |
| repositories carrying a bonus or description field | 88 of 168 | **103 of 176** |
| non-empty strings in them | 6,519 | **14,488** |
| strings carrying a substitution marker | ~2,600 | **5,341** |
| field names those live in | 8 | **42** |
| distinct `bonusKey` values | 260 | **260** |
| repositories carrying `bonusKey` | 2 | **3** |
| description-only repositories | 38 | **52** |

The gap is one measuring error and one real find. Counting `{` alone finds 4,710
strings and misses `PetUpgradeRepo.boostEffect` entirely -- twelve bonuses
written with `}`. The game's marker alphabet is `{ } $ ^ ~ [ ]`, with `@` a line
break and `&` one in `AchievementRepo`.

### The unit is the field, not the repository

**155 (repository, field) pairs across 103 repositories**, in
`overrides/names/bonus_fields.toml`: 107 `Effect`, 16 `Flavour`, 12 `Label`,
8 `Mixed`, 7 `Requirement`, 4 `Reward`, 1 `Continuation`. Shapes: 134 prose,
8 stat, 7 none, 6 key.

`SpecificItemRepo` is why the pair is the unit. It writes `effect` at four
paths: `cardData.effect` is a sentence, `stampData.effect` is a machine key,
`statueData.effect` is a statistic's name, and `goldenFoodData.effect` is a
sentence marked with `[`.

**The guard earns its place immediately.** The first sweep reported **16 fields
nobody had classified**, including `StarSignRepo.bonuses[]` (136 statements,
where the wiki's own *Pet Damage* star sign lives), `ArtifactRepo`'s five tier
bonuses (205), and `SpecificItemRepo.misc1`/`misc2` (804) -- the equipment's own
extra stat lines. A census over the exported JSON by field name had missed every
one.

### The game's vocabulary is five vocabularies

| Field | Distinct keys |
| --- | ---: |
| `BubbleRepo.bonusKey` | 214 |
| `StampBonusIndexRepo.bonus` | 105 |
| `PostOfficeUpgradesRepo.bonuses[].bonusKey` | 72 |
| `MealRepo.bonusKey` | 48 |
| `DungeonItemRepo.bonus` | 45 |
| **union** | **472** |

**Eleven of the 472 appear in more than one of the five.** They are five local
vocabularies, so a key is strong evidence about the rows of its own field and
says nothing about anybody else's.

Two traps in them. **A key is not always a name**: 60 of the 72 post-office keys
are slot ids (`12a`, `13b`), and `BubbleRepo` writes `0` and `1` on its two empty
rows. **One bonus has several keys**: the meals write `Mcook` and `zMealFarm` for
the same "Meal Cooking Spd", and `zCropEvo` and `zCropEvoSumm` for one "Crop Evo
Chance".

### Coverage, on 1.20d

**10,151 statements of an effect**; 33 bonuses; **1,793 rows placed** (108 by the
game's own key, 1,685 by a hand-written phrase); **150 proposed and not exported**;
**4,787 statements no bonus reaches**. 73 of the 103 repositories contribute at
least one row.

Largest: AFK Gains 224, Drop Rate 211, Total Damage 174, Class EXP 122, Defence
117, Accuracy 99. Residue is concentrated in `SpecificItemRepo` (741),
`BubbleRepo` (312), `TalentRepo` (282) and `CompanionRepo` (270) -- systems whose
bonuses are mostly one-of-a-kind sentences rather than a stat with a number.

**232 rows appear twice** because the export publishes them twice: `CardRepo` and
`SpecificItemRepo.cardData` share 122, `TalentRepo` and `TalentDetailRepo` 109,
`FeatherRepo` and `PoppyUpgradeRepo` 1. Counted rather than resolved.

### The wiki, both directions

`Template:Skillingbonus/Breeding`, read 2026-09-03, transcribed into
`overrides/tables/wiki_bonus_tabs.toml`.

**Pet Damage: the tab lists 5; we reach 4 and hold 5 it does not.** Electrolyte,
Croissant and Wedding Cake come off `bonusKey = PetDmg`; Power Bowower off the
phrase `Mob DMG`. **Curviture of the Paw is missed and the reason is exact**: its
own text is `{x Higher Mob Power`, and the wiki reached it through an inference
about the game's arithmetic -- Mob Power raises Pet Damage -- that no reading of
the text supports. The five it does not list are Arena Spirit (talent 370),
Pet Punchies, Blooming Axe, Lilac Purple and Arcade Bonus 30, all of which say
Mob Damage in so many words.

**Shiny Chance/Speed: the tab lists 13; we reach 12 and hold 3 it does not.** The
missing one is its Summoning row, `x Shiny EXP`, which appears in **no exported
repository at all**. Two of the twelve are proposals rather than rows -- the lamp
and the gem shop write their bonuses inside a field that also holds other things.

**`Shiny` is two different things and a text search cannot tell them apart.**
Trapping has **Shiny Critters** and Breeding has **Shiny Mobs**; matching on the
bare word puts twenty-odd Trapping rows on a Breeding page and the page looks
more complete for it. The phrases are `shiny mob`, `shiny pet` and `shiny breed`,
and Shiny Critter Chance is a bonus of its own.

## Where an item comes from (Task A80, 1.20d, 2026-09-04)

Measured against the main checkout's `generated/sections`, since a worktree holds
almost none of it. Every figure the brief carried held exactly: 1,971 items,
6,775 sources, 5,749 empty names, 6,500 empty pages, 481 identical duplicates,
467 `scripts.` references.

**The "further 963" was not further.** 963 is the total of extras over
`(kind, reference)` groups and 481 of them are the identical ones. The
genuinely-differing remainder is 482.

### Before and after, by origin

| origin | before | after | nameless before | nameless after | how the rest are named |
| --- | ---: | ---: | ---: | ---: | --- |
| `DropTableRepo` | 3,333 | 3,113 | 3,333 | 62 | Monster 3,051 |
| `EnemyTableRepo` | 1,043 | 1,012 | 1,043 | 13 | Monster 999 |
| `NpcRepo` | 596 | 593 | 0 | 0 | Row 593 |
| `CodeGrantRepo` | 571 | 369 | 571 | 135 | Handler 218, Scene 16, Unnamed 135 |
| `RecipeRepo` | 412 | 410 | 412 | 410 | Kind 410 |
| `custom_sources.toml` | 305 | 305 | 0 | 0 | Written 305 |
| `VendorRepo` | 149 | 149 | 149 | 0 | Map 149 |
| `GemShopRepo` | 125 | 110 | 0 | 0 | Row 110 |
| `PostOfficeRepo` | 88 | 88 | 88 | 0 | Row 88 |
| `TaskShopDescRepo` | 42 | 42 | 42 | 0 | World 42 |
| `FishPoolRepo` | 40 | 28 | 40 | 28 | -- |
| `SkullShopRepo` | 20 | 10 | 20 | 10 | Kind 10 |
| `FlurboShopRepo` | 19 | 15 | 19 | 15 | Kind 15 |
| `AnvilRepo` | 14 | 14 | 14 | 14 | Kind 14 |
| `WeeklyShopRepo` | 9 | 9 | 9 | 0 | Row 9 |
| `RefineryCostRepo` | 9 | 9 | 9 | 9 | Kind 9 |

6,775 -> 6,276 sources. Named 4,050 Monster, 800 Row, 305 Written, 218 Handler,
149 Map, 42 World, 16 Scene. Nameless 5,749 -> 696, of which **458 never needed a
name** (`Kind`) and **238 are gaps** (`Unnamed`).

Naming a handler *raises* the source count by 43 against the un-named build:
several `Code` rows on one item collapsed into each other while they all said
nothing, and say different things once read.

### The handlers, and what a `Code` source says now

`CodeGrantRepo` records 65 distinct handlers over 467 grant rows. **34 are
named** -- 18 written by hand in `overrides/names/code_grants.toml`, 16 derived,
because `scripts.SceneEvents_<n>` numbers a map and the scene and map tables
spell that out. The 319 `Code` sources read:

| rows | what it says |
| ---: | --- |
| 85 | *nothing -- an unnamed handler* |
| 54 | Killing a monster |
| 53 | The weekly boss's shop |
| 51 | Dungeons |
| 21 | A chat command |
| 16 | one of 16 named maps, from the scene tables |
| 12 | The gem shop |
| 8 | The alchemy shop |
| 8 | Trapping |
| 7 | Starting a quest |
| 3 | Spelunking |
| 1 | The caverns |

**82 of the 104 items whose only source is code now carry a name.** That was the
measure of the harm: for the other 153 items with a code source, the row sits
beside a drop or a quest and a reader was never stuck.

**The resource id is the identity and the name is the evidence.** Across 1.10 to
1.20d, 543 of the 683 resource ids in both keep their name and **not one is
renamed**: the 140 that move go from blank or a compiler stub (`T`, `Y`, `2a`) to
a real name, which is the developer naming something that was never named. So the
override keys on the number and carries the name to check against, the way
`randolist.toml` carries a sample.

`ActorEvents_623._event_2` was the largest single unknown at 49 rows of statues.
Its body calls `_customEvent_weeklyStuffs` and moves `_UIinventory14`, so it is
the weekly boss's panel -- and the 49 statues are the `Statues` family row that
`WeeklyShopRepo` records and cannot expand into members. Read on the installed
bundle `84cff975ded2`.

### What is still unnamed, and what each is waiting on

- **85 rows, 31 handlers -- code nobody has read.** `PixelHelperz10.init` gives
  Cash and a Common RNG Item; `ActorEvents_510._event_EZAccessClick` gives three
  dungeon keys and a colosseum ticket from inside the auto-loot menu; twelve
  cosmetics arrive from `Design_23_23_EveryScene._event_MultiplayerCheck` and
  nothing says what buys them. Waiting on somebody reading the handler.
- **75 rows, 5 ids -- drop tables with no monster.** `GrasslandsBoss` 46,
  `Boss6` 19, `GiantMobzz69` 8, `BirchTree2` 1, `BirchTree3` 1. Waiting on
  something in the shipped data that names a table rather than a monster; there
  is nothing today.
- **50 rows, 24 ids -- purchasable bundles**, `bun_a` to `bun_z`. Waiting on a
  table of bundle names. `AssetRepo` holds `bun_r.png` and calls it `Unnamed`
  too, and `CompanionBundleRepo` is a different namespace (`bon_s`).
- **28 rows, 5 ids -- fishing pools.** `FishSmall`, `FishMed`, `FishBig`,
  `FishEquinox`, `MotherlodeFISH`. Waiting on anything that names a pool.

### The five machine vocabularies this touched

`MonsterRepo` names 4,050 of the 4,125 drop references. `w7b9` is **Ancientfish**
and `cropfallEvent1` is **Bort The Cornhusk**; a monster registration key is not
a mystery, it was simply never looked up.

### `SourceRepo` against `DetDropsRepo`

Every drop row `SourceRepo` holds that survives `DetDropsRepo`'s filter is
already in `DetDropsRepo`, which holds 1,663 more because it does not restrict
itself to item drops. The overlap is deliberate: `DetDropsRepo` is what the
wiki's `detdrops` table renders and carries `DropRoute`; `SourceRepo` is the
whole answer to *where does this come from* across thirteen routes. The 129 rows
they disagree about are `ignored_enemies`, applied there and not here.
