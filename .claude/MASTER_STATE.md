# MASTER STATE — IdleonWikiBot 4.0

Control hub. Read this, then `standards/`, then `context/`, before dispatching
anything.

**A worker touching game data reads [`context/game/systems.md`](context/game/systems.md)
first.** It says what each of the game's systems is, **what it is not**, and
which repositories hold it. It exists because two systems sharing a word is the
one mistake nothing here catches: an agent asked to merge repositories proposed
joining companions and breeding, which are different systems in different worlds
that the wiki itself carries a hatnote to separate.

## Executive summary

IdleonWikiBot 4.0 extracts Legends of Idleon's game data from the shipped
JavaScript bundle and publishes it to idleon.info and a wiki. It is a complete
rewrite of 3.0 — same data, new architecture, AST-based rather than regex-based.

**Build state: working and clean.** Re-measured 2026-08-31 after Task 52: **165 repositories**, **41,919 rows**, **2,375 tests** all passing in **35 seconds**, `ruff` clean and `mypy --strict` clean over **683 source files**. Rows are counted the way `archive/<hash>/data.json` counts them -- the keyed export -- but off a fresh `export --version 1.20c`, because 1.20c's capture predates Task 47's 15 repositories and holds the earlier 150 and 41,354. The test count grows by one per capture because `test_export.py` parametrises over archived labels.

**Running the tests.** Bare `pytest` is everything, across every core, and it is the merge gate. While iterating: `pytest tests/test_<what you touched>.py -n0` for one file, or `pytest -m "not archive and not slow"` for 2,350 of the 2,375 in ~15 seconds. Nothing is deselected by default.

**51 captures**, 1.00 to **1.20d**, every one with its bundle and its pak. The archive was destroyed on 2026-08-28 and Task 32 recovered more than was lost by asking Steam for old manifests. It is tracked in git (decision 140) -- **358 files** -- with the paks in LFS. Every capture's manifest now records the directory it was extracted into under `extracted_as` rather than a field called `version` that held a hash 46 times out of 51 (decision 218), and **51 of 51 resolve to a label through `versions.toml`**.

Counters, re-measured on 1.20c: porting **130 of 159 (82%)**; **tables the game ships that nothing reads 136 of 310**, from 149; asset families **36 of 305**, with **4 answered outright** and awaiting confirmation; save-slot atlas **227 entries across 22 of the reference's 23 literal-index keys**, from 143 across 5; the page-against-bundle value check **973 of 1,070 rules, 0 disagreements** (Task 37 took it from 865).

**Everything the game does not name now carries a verdict** (Task 50; re-measured after Task 52 on 1.20c): **4,103 rows** across save slots, section indexes, slot spans, rule inputs, asset families, dispatch functions and unread tables — **179 confirmed, 2,004 proposed, 0 rejected, 1,920 reached by no route at all**, and the last of those is the ceiling rather than a silence. Confidence is derived from which independent routes agree: **0.9 x 132, 0.7 x 175, 0.4 x 14, 0.2 x 1,675**. `python -m idleonwikibot naming --report`.

On 1.20c: **314 sections**, **18,390 assets** (5,258 named), **1,069 rules** across 57 logic functions, **32 export problems** (the same 32 as 1.20b, list-identical, and the same 32 after Task 47's 15 new repositories), **`_customBlock_` 57 of 237 covered**, images **17,517 catalogued / 14,988 written** into 8 top-level folders, sprites **216 of 219 sheets cut, 590 GIFs, 3 unresolved** -- the three unresolved are *not* new, 1.20b measures the same.

**The game's own code now runs offline** (Task 38). `harness/` evaluates `N.js` in Node over a real save -- **237 rule functions**, against the 57 the deciphered corpus covers -- and reproduces **130 of 353** answers recorded from a live client exactly. Task 39 then put our deciphered rules against those functions: **1,527 agree and 14 differ**, across 337 rules, which is the first real test the corpus has ever had.

**Four real cloud saves are committed** under `outside_data/`, months apart, with 431 of the game's own recorded answers beside them. Task 35 turned on them and is done.

**The archive was destroyed and is now larger than it ever was.** A junction into it was followed by `git worktree remove --force`; seven captures went. Task 32 then recovered **49 builds from Steam**, every one with its bundle *and* its pak — 2.8 GB on disk, tracked in git (decision 140). 1.19, which could never have come back any other way, is among them.

The "4,683 rows" this line used to carry does not reconcile with anything the
export prints: `python -m idleonwikibot export --version 1.19` now reports **27,471 rows
across the 68 repositories**, 17,936 of which are `AssetRepo` and 2,441
`SpecificItemRepo`. The old figure predates several repositories and its
definition is not recorded, so it is dropped rather than adjusted -- guessing
which subset it meant would be inventing a number.

**This job is three things the maintainer asked for in one message:**

1. Restructure and refactor for readability — split long functions and modules.
2. A way to store the split JSONs per version, so one command fetches the latest
   build and compares it to the last.
3. Possibly a small GUI.

**The finding that reordered those priorities:** the four comparison commands
worked, but three of their four inputs were gitignored, and Steam overwrites the
game bundle in place. Old builds cannot be re-fetched, so every patch that landed
before the archive existed permanently destroyed the ability to compare against
it. Task 01 went first, ahead of the refactor, and is **done**: `python -m idleonwikibot
update --label <n>` now reads the installed build, runs the pipeline, files the
capture, and prints what changed since the last one.

**The finding that shrinks the refactor:** only 20 of 530 functions exceed 40
lines. This codebase does not need a sweeping restructure. Four specific places do.

## Active task board

| # | Task | Prompt | Model | Effort | Blocked | Files |
| --- | --- | --- | --- | --- | --- | --- |
| 01 | [Version archive + `update`/`changelog`](tasks/done/01-version-archive.md) | [dispatch](prompts/done/01-version-archive.md) | **Opus** | L | ✅ **done** | `store/`, `archive/`, `cli.py`, `export/diff.py`, `export/run.py` |
| 02 | [Split `cli.py` into a package](tasks/done/02-cli-package.md) | [dispatch](prompts/done/02-cli-package.md) | ~~Sonnet~~ | ~~M~~ | ✅ **done inside 08**, 2026-08-26 (absorbed, decision 94) | `cli.py` → `cli/`, `pyproject.toml` |
| 03 | [Gather the four diffs into `diff/`](tasks/done/03-diff-package.md) | [dispatch](prompts/done/03-diff-package.md) | Sonnet | M | ✅ **done** | `diff/` (new: `__init__.py`, `sections.py`, `assets.py`, `logic.py`, `data.py`, `tokens.py`, `canonical.py`), `logic/rules.py` (new), plus import updates in `cli.py`, `store/report.py`, `store/capture.py`, `logic/markdown.py` |
| 04 | [Split `extract/runner.py`](tasks/done/04-runner-split.md) | [dispatch](prompts/done/04-runner-split.md) | Sonnet | M | ✅ **done** | `extract/runner.py`, `extract/sections.py`, `extract/report.py`, `extract/assets_pass.py`, `extract/resource_pass.py`, `extract/scene_pass.py` (all new except `runner.py`) |
| 05 | [The changelog document](tasks/done/05-gui.md) | [dispatch](prompts/done/05-changelog-page.md) | Sonnet | M | ✅ **done** (absorbed by 01) | `docs/changelog/`, a jinja2 template |
| 06 | [Simplify the logic output](tasks/done/06-logic-simplification.md) | [dispatch](prompts/done/06-logic-simplification.md) | **Opus** | L | ✅ **done** | `logic/rewrite.py`, `logic/simplify.py` (new), `logic/residue.py` (new), `logic/diff.py`, `logic/report.py`, `logic/markdown.py`, `cli.py` |
| 07 | [The local app](tasks/done/07-local-app.md) | [dispatch](prompts/done/07-local-app.md) | Sonnet | L | ✅ **done** | `app/` (new), `core/app/templates/` (new), `cli.py`, `store/archive.py`, `diff/assets.py`, `logic/rules.py`, `logic/markdown.py`, `diff/logic.py`, `store/report.py`, `pyproject.toml` |
| 08 | [Split `cli.py`, collapse the root, clean the codebase](tasks/done/08-codebase-cleanup.md) | [dispatch](prompts/done/08-codebase-cleanup.md) | **Opus** | L | ✅ **done** 2026-08-26 (absorbed 02) | `idleonwikibot/` (everything moved), `cli/` (new, 12 modules), `paths.py` (new), `core/tools/assets/asset_family_report.py` (new), five doubled-up model/repo files split, `tests/test_cli.py` `test_paths.py` `test_imports.py` `test_asset_families.py` (new) |
| 09 | [The coverage loops](tasks/09-port-gap.md) | [dispatch](prompts/09-port-gap.md) | **Opus** | L | ⏸️ **blocked on the developer** — 130/159 ported; **24 of the 29 outstanding read a ragged index nobody has named**, and the logic cannot name them. Its unblocked halves moved to 47 | `repos/`, `models/`, `overrides/` |
| 47 | [Three loops that are not blocked](tasks/done/47-three-loops-that-are-not-blocked.md) | [dispatch](prompts/done/47-three-loops-that-are-not-blocked.md) | **Opus** | L | ✅ **one round of each, and none of them finishes** — unread tables **149 → 136** (13 sections, 15 repositories, 576 rows); save atlas **143 → 227** entries across **5 → 22** containers, agreement 144/227; families **36/305** with **4 answered outright** for the maintainer to confirm, ChestB held back at 10 files for 6 rows; `questions-for-the-developer.md` regenerated against 1.20c | `repos/`, `models/`, `overrides/`, `reports/` |
| 48 | [Readable by a person](tasks/done/48-readable-by-a-person.md) | [dispatch](prompts/done/48-readable-by-a-person.md) | **Opus** | L | ✅ **the export is byte-identical and the depth problem was not real** — 1.20c exported from `main` and from this branch: **771 files, byte for byte identical**. `_route`, named as nested twelve deep and unholdable, is a flat `elif` dispatch table and measures **13 naively, 1 in fact**; across the tree **83 look 4+ deep and 29 are**, none over five, 23 of them short `repos/` methods. **Nothing was changed for depth.** Length recounted in *code*: **71 → 60 over 40** (142 counting docstrings, and the 82 in between are documented rather than long). Seven modules split, each proved separately — `write_report` 162 → 8 sections (identical over all 16 branch combinations), `_call` (403,691 call expressions, 0 differ), five `naming/subjects` collectors (955-line report identical), `export_images` (14,989 files identical), `against_bare_values.main`, `store/new.gather`, and `simplify.py` 1,415 → three modules. `Pictures` takes three signatures from 10/10/8 to 3/7/5. **Files over 400 went 34 → 35** — splitting adds docstrings, and that is reported rather than hidden. `coding_style.md` re-measured throughout; decisions 215-217. Found in passing: **sprite GIFs are not reproducible** — 590 of 590 differ between two runs of unmodified code | `core/`, `standards/coding_style.md` |
| 49 | [Make the logic output easier to read](tasks/done/49-colour-the-pseudocode.md) | [dispatch](prompts/done/49-colour-the-pseudocode.md) | **Opus** | L | ✅ **one classifier, three renderers, and a read named where it is one value** — colour on every surface from one `Kind` per token, **94.4% of identifier tokens named** over 13,744 lines; the changelog keeps all three marks with every `style` stripped; **591 of 609 table reads become links** to a section view (10 sections have 2–3 repositories, 158 reads, so a repository is never the destination); hoists **23 → 62**, repeated units **200 → 160**, characters spent **30,714 → 23,265**, 43 of 1,069 rules changed, `against_bare` still **0 missing** of each kind | `core/logic/highlight.py`, `core/logic/simplify.py`, `core/diff/`, `core/app/` |
| 50 | [Everything named, and a way to judge it](tasks/done/50-everything-named.md) | [dispatch](prompts/done/50-everything-named.md) | **Opus** | L | ✅ **the default is inverted and decision 22 has not moved** — **4,095 rows carry a verdict** across seven subjects: **176 confirmed** (all of them before this ran), **1,996 proposed**, **1,923 nothing reaches**, each with the routes it tried. Confidence derived from which *independent* routes agree, four bands with worked examples; the write inference corroborates and never names. `overrides/` is five folders, `save_indexes` 22 files and `section_indexes` 28. Review view orders by (corpus reads + 1) × (1 − confidence); **no bulk accept exists as a shape of request**; reject is one click and survives regeneration. Rule browser gains the 57-function dropdown. `logic --markdown` unchanged: 59 of 60 files byte-identical, the 60th an index README naming a moved file | `overrides/`, `core/naming/` (new), `core/app/`, `core/cli/naming.py` |
| 51 | [A rendering that is wrong](tasks/done/51-a-rendering-that-is-wrong.md) | [dispatch](prompts/done/51-a-rendering-that-is-wrong.md) | **Opus** | L | ✅ **98 of 1,069 rules are checked by nothing** — the first time that number is known; `against_bare` reaches all 1,069 and is a drop check, the value check cannot run 102, the game comparison reaches 334, and a rule in neither of the last two has no check at all. New `distortion` check (moving loop bound, self-assignment): **0 of each over 1,069 now, 6 before**. Thirteen rendering defects fixed — six loops the game does not run, six containers compared to a number, `save.PlayerDATABASE = 0`, a dropped map key, a wrapped span comment, twelve counters promised as `index` and then reassigned. A repeated **value** is named now, not only a repeated read: **21 rules, 5,061 characters**. `new/` answers every group including with "none"; the changelog stops previewing 11 non-pictures as images and names the scene instead; click-to-zoom on both halves. **63 of 1,069 rules render differently**, 9,063 characters shorter, `against_bare` still **0 missing** of each kind | `core/logic/`, `core/tools/checks/distortion.py`, `core/store/new.py`, `core/app/` |
| 52 | [What we say about a build is true](tasks/done/52-what-we-say-about-a-build-is-true.md) | [dispatch](prompts/done/52-what-we-say-about-a-build-is-true.md) | **Opus** | L | ✅ **done, five phases** — **the archive says which build it holds.** 46 of 51 manifests held the directory's short hash in a field called `version`; the field was never a version at all but **the name of the output directory**, so it is renamed `extracted_as` across all 51 (one line each, no value changed) and the label lives only in `versions.toml`. **51 of 51 resolve; 0 report a hash as a version; `1.20b` resolves.** **The changelog stops blaming the game for our rendering:** `format_version` tracks exported *shape*, so a pure renderer change ships `format: false` and the 247-against-20 distortion was invisible — `renderer_version` is declared beside it and a changelog spanning one now re-derives both sides itself rather than printing a number nobody should carry forward. **590 of 590 GIFs byte-identical** across two full exports, from 0 — and the constraint that decided the fix was not in the brief: a palette-derived colour makes two identical frames identical, and Pillow drops the duplicate **without giving back its duration**, which silently shortened 16 of 590 animations. Per-frame offset instead; **6,768 frames RGBA-identical to the pre-change output, 0 frame counts changed.** **All 7 slot spans have a verdict** — 3 confirmed by two independent routes each (FarmUpg[20..99] Exotic Market levels, Divinity[12..23] the god each character is linked to, Dream[2..15] Equinox upgrade levels), 1 proposed, **3 unreachable and in the developer question list**; no name traces to a `*Repo.ts`. **The README is a front door**, not a tour — every number re-derived, every block pasted from a run, `docs/commands.md` linked rather than restated, so a new flag cannot make it wrong. Decisions 218–222 | `archive/` (51), `core/store/`, `core/diff/sections.py`, `core/sprites/transparent_gif.py`, `repos/overrides.py`, `README.md` |
| 53 | [A GIF that is the same twice](tasks/done/53-a-gif-that-is-the-same-twice.md) | [dispatch](prompts/done/53-a-gif-that-is-the-same-twice.md) | ~~Opus~~ | ~~S~~ | ➡️ **absorbed by 52** (decision 94) — the cause is found and recorded there: `sprites/transparent_gif.py:98` calls unseeded `randrange` | `core/sprites/transparent_gif.py` |
| 54 | [The cache knows what rendered it](tasks/done/54-the-cache-knows-what-rendered-it.md) | [dispatch](prompts/done/54-the-cache-knows-what-rendered-it.md) | **Sonnet** | S | ✅ **done** — **the cache is keyed on the code as well as the bundle.** The entry was already stamped with both counters and nothing read them back; the stamp is now written beside the artefacts as `rederived-by.json` and read at the hit test, after the pipeline, so a run that dies part way leaves nothing to serve. The brief's own pair had been rebuilt before this started — `changelog 1.20c 1.20d` gave 1 and 0 warm and cold — so the defect was re-measured on `changelog 1.20b 1.20c`, whose entry predated 4.50.0: **31 of 165 repositories and 109 changed rules served from the cache, 16 and 20 after rebuilding it**, and 20 is the number decision 220 calls true for that pair. A pre-bump entry is now **rejected in the run and says which counter moved**, while the other side of the same pair is still served — a warm `changelog 1.20c 1.20d` is **3.2 s**, unchanged at 1 and 0. **An unstamped entry is stale** (maintainer's call), so the three entries on disk cost one rebuild each, once. `format` and `renderer` both measured false: all four artefacts byte-identical across old code and new. Decision 223 | `core/store/rederive.py`, `tests/test_archive_inputs.py` |
| 55 | [Every way the game reaches a slot](tasks/done/55-every-way-the-game-reaches-a-slot.md) | [dispatch](prompts/done/55-every-way-the-game-reaches-a-slot.md) | **Opus** | L | ✅ **done, three phases** — **`save.TowerInfo[9..17]` is Pulse Mage through Voidinator**, sourced from the bundle, and question 6 of the developer list went from three runs to two with nothing else in that report moving. **Phase 3** is a new evidence class: the game reads a save slot and a shipped row **at the same index in one expression**, which says the container is indexed by that table's rows. **28 alignments over 390 sites**; loosened to "nearby, any index" it reaches 51 and among them `save.Research[1]` against `Research[1]`, decision 76's own failure. **653 slots named across 14 containers**, 630 at 0.9 — corroborated by four real saves, **26 of 28 consistent and 13 exact** (AchieveReg 420/420, MapBon 327/327). **Phase 2**: loops and locals take the reach from **38,961 of 49,536 subscripts (78.7%) to 40,100 (81.0%)**, and every refusal is counted by reason. Two of the brief's three access paths are much smaller than their site counts — `gameAttributes.h.X` is 14,206 sites and **reaches no slot at all** (every one assigns the whole container), the aliased path is 9,268 bindings and **196 resolving uses**. **"Read and never written" was three answers under one number**: of 849, **119 are written after all, 539 are written at some other index, and only 191 are the server's**. The slot-span subject went 7 → 207. **Phase 1**: the brief's 963-proposal gap is nameless rows — 191 of the 1,191 save-slot proposals carry a name and all 191 were already recorded — but 106 rule inputs and 4 asset families had nowhere to live and now do. `naming --write-proposals` appends, never edits, never decides. Decisions 224–237 | `core/extract/indexes.py`, `core/extract/paired.py`, `core/naming/persist.py`, `core/naming/subjects/aligned.py`, `core/naming/`, `overrides/names/` |
| 56 | [What every run of slots is for](tasks/done/56-what-every-run-of-slots-is-for.md) | [dispatch](prompts/done/56-what-every-run-of-slots-is-for.md) | **Opus** | L | ✅ **done, three phases -- and the honest result is a number that did not move.** **910 of 2,862 save-slot rows have no route before this task and 910 after**, because nothing it adds reaches an individually spelled slot. Of the **204 runs** the loops walk, **3 carry a name and a person typed every one, 124 have evidence and nothing to call it, and 77 have no evidence of any kind**. **Phase 1** is a new evidence class: the game reads a slot and calls one of its own blocks at that index in one expression -- `save.TowerInfo[66 + i]` against `WorkbenchStuff("TowerBuildReq", i, 0)` -- **117 comparisons over 739 sites across 35 containers**, naming nothing. Its false-positive test is arithmetic and is **counted every run rather than asserted**: 869 sites reach it, **113 refused across 20 route pairs, 19 refused outright -- 13.0% of sites, 14.3% of pairs**, and all nineteen read as indexed by something else. Loosened the route runs 133, 535, 596, 1,689 and finally 2,667 pairs over 35,843 sites. **Phase 2**: of the **53** containers with runs, **38 tile from slot 0 and 14 of those end exactly where a real save's list ends**; the 15 with a gap carry its reason, `Divinity[0..11]` spelled twelve times at a literal index against `CogOrder[109..227]` reached by nothing. **The stripe is a population of one** -- of the 25 aligned containers only 7 have runs and only `TowerInfo` is striped, three blocks of 27 against a 27-row table, so the brief's "prove it generalises" is answered **no**. **Phase 3**: `reports/save-spans.md`, a dossier for **all 204 runs**, ceiling first, every clause a quote and the 77 with nothing saying so. Question 7 of the developer list asks what each stretch holds one per row, with `TowerInfo[27..53]` on it. Slot spans are storable and **no code writes one**. `renderer` measured: 60 files byte-identical. Decisions 238-244 | `core/extract/compared.py`, `core/extract/blocks.py` (new), `core/extract/indexes.py`, `core/naming/subjects/spans.py`, `core/naming/store.py`, `core/naming/verdicts.py`, `core/tools/saves/save_spans.py`, `core/tools/reports/questions.py`, `reports/` |
| 57 | [The app is worth reading](tasks/done/57-the-app-is-worth-reading.md) | [dispatch](prompts/done/57-the-app-is-worth-reading.md) | **Opus** | L | ✅ **done, six phases** — **absorbed 58 and 59** (decision 94). **Phase 1**: the three `.mbs` links 404'd, and the sentence was wrong a second way nobody had noticed — *"there is no parser for it"* is **false for two of the three** (`extract.resources`, `extract.scenes`), and the `reports/` documents it would have pointed at are single-capture naming worklists that **cannot say what moved between two builds**. Each table now names the section it decodes into and the sections comparison above reports it: `_scenes` 160 → 161, `_resources` 691 either side, **no `_behaviors` at all**. `scene-3.mbs` reads *"Still 1,324 bytes, so the size did not move"*. **Phase 2**: four pickers were on `archive.entries()` — capture order — with the two newest builds at the bottom under `1.00`; one `picker_versions`, and **a test that walks the syntax tree of `core/app/` and refuses a fifth**. **Phase 3**: the index renders from `result` and `body` is untouched — **`changelog 1.20b 1.20d` byte-identical**, 16 of 165 before and after. Two columns, folding entities, nested field headings, category tabs with no framework. Nested depth **measured before it was chosen**: over 6,570 changed fields of four adjacent pairs, **6,532 are scalars and exactly 2 reach three containers**, both `EnemyRepo.drops`, so `VALUE_DEPTH = 3`. A file's name heads its entry at 1280/900/700/375 and **no page scrolls sideways — every page did before, by 156px, at 375**. **Phase 4**: the extract is drawn by the rule browser's own classifier, server-side; the three colour systems are settled by being **three languages** — a mark carries no text colour, so a green `cache.` read cannot be an added line; a **17-row key generated from `Kind`** that raises on an undescribed member. **Phase 5**: `core/diff/pictures.py` and `/diff/<old>/<new>.png` — **23 pairs compared, 2 refused**; `sprite-32-0.png` is **134 of 253,500 pixels**, which no side-by-side shows. Both sides plated first, and **the max channel not the luminance** — `convert("L")` was dropping **2,955 real pixels on `WheelPrizes.png` alone**. The resized pair says it cannot be aligned. **Phase 6**: `docs/app.md`, linked from the README, **route table checked against the server in both directions by a test**; `overrides/README.md`'s `WRITTEN BY CODE` table corrected — it said three, and **69 of 93 say yes** | `core/app/`, `templates/`, `core/diff/changelog.py`, `core/diff/pictures.py` (new), `docs/app.md` |
| 58 | [The app explains itself](tasks/done/58-the-app-explains-itself.md) | [dispatch](prompts/done/58-the-app-explains-itself.md) | ~~Opus~~ | ~~M~~ | ➡️ **absorbed by 57** (decision 94) — it is 57's phase 6, written last so it documents what exists rather than what is about to change | `docs/app.md` |
| 59 | [The changelog is a document, not a transcript](tasks/done/59-the-changelog-is-a-document-not-a-transcript.md) | [dispatch](prompts/done/59-the-changelog-is-a-document-not-a-transcript.md) | ~~Opus~~ | ~~L~~ | ➡️ **absorbed by 57** (decision 94) — it is 57's phase 3, and splitting it meant two tasks resolving each other in one template | `core/app/views.py`, `templates/changelog.html` |
| 60 | [What the .mbs files hold](tasks/done/60-what-the-mbs-files-hold.md) | [dispatch](prompts/done/60-what-the-mbs-files-hold.md) | **Opus** | L | ✅ **done, three phases -- and the format was never a puzzle. The engine that reads `.mbs` is compiled into the bundle beside the files and declares every type it can read, field by field.** So the reader takes the declarations with tree-sitter and computes each field's address the way the engine does: **nothing in it is an offset anybody measured**, and **165 of 165 packed `.mbs` files decode**. Two hand-found constants are now derived and both agree -- the declared `MbsActorInstance` is **49 bytes**, the stride the scoping found by scanning for `1.0f`, and `MbsActorType.sprite` is declared **at address 61**, which is `resources.py`'s `SPRITE_ID_AT`. The `0xAF9290C0` `scenes.py` calls a magic number is the **hash of the type set and the bundle states it**, so a build that changes its types now fails loudly. **Phase 1**: `_maps.json`, all **161 map files**, each one's own name agreeing with the scene table **161 of 161**, **688 of 688 actors resolved to a sprite**, 496 regions, 530 layers, 0 problems. **All four of the brief's unknowns are answered**: depth is `MbsLayer.order`; the unaccounted byte of the 49 is `customized`; there are no 64-byte region records at all (`MbsRegion` is 28 plus a shape object); and **which picture an instance shows is not in the map file** -- **688 of 688 instances carry no per-instance settings and none is customised**. **Phase 4** found where it is instead: the map's own compiled behaviour, by instance -- `c.getActor(7).setAnimation("Furnace")`, joined on the `aid` the file states. **330 of 688 are named**, 15 twice because the call is conditional; another **310 are `StaticBG` and `Backgrounds`, whose sprites have one animation each**; **48 `Scenery` have nothing**. It lands in `_maps.json` as `animationFromCode`, named for its source, and calls are attributed **by which scene's prototype they sit inside** -- `ActorEvents_*` calls `getActor` too, and by-proximity puts one map's furniture on another's. **Seven of 337 names do not fit the actor they arrive on** and neither is drawn; the test pins the size rather than demanding zero. **The ground is named the same way**: the scene states a number and the `Backgrounds` actor turns it into `Plat13.png` -- **156 of 161 maps name exactly one**, drawn where that actor stands, and the five that name none are drawn without one. `reports/maps.md` draws **the seven towns**, one per world, on their own ground, each labelled and captioned. Also **`_gameattributes`**, the 254 declared attributes with what each starts as, the field called `startingLength` because the game grows them. **Phase 2**: the NPCs get their art, **121 GIFs written, 27 of them one picture, none unresolved**, into `images/Npc/Sprites/`. The claim is the resource table's own word -- it calls actor type 83 `NPCs` and names each animation after the NPC it draws, and **120 of the 121 are exactly an `NpcRepo` internal name** -- not the count, which decision 24 refuses. **The filename carries the animation's id, not its position**: the seven absent ids (14, 24, 31, 37, 38, 72, 125) are absent from the shipped files too, and the declared ids are the file numbers for **61 of 63 sprites**. No grid is searched for; an animation states its own. **Phase 3 is a negative result**: `behaviors.mbs` is **248 scripts, 5,029 settings, 766 distinct names, 2,740 events, 268 blocks**, and its attribute ids are per script, so **6 of the 766 share a name with one of the 122 indexed containers and not one of them names a slot**. The brief's *"45 of the 250"* is **not reproduced** -- it counts the word appearing among the strings, which the dispatch itself ruled out. `reports/behaviours.md` writes it up; **nothing enters the naming pipeline, not even as a proposal**. What did turn up is `game.mbs`: **all 122 of the 122 indexed containers are declared there**, the universe corroborated from outside the JavaScript, and **its lengths are starting values not extents** -- `MonsterRespawnTime` is declared 12 long and the bundle indexes slot 468. Question 8 of the developer list asks which picture each thing on a map shows: **372 things, five kinds, 121 pictures for the NPCs**. **Found in passing and not fixed:** the two readers of `resources.mbs` disagree -- names agree on **551 of 691** and differ on **all 63 sprites** (sprite 2 is `mushG`, not `Monster`), and the scan finds **675 animations where the declarations hold 855**. Both kept on the maintainer's call; the new artefacts use the declared one. **Found while verifying and fixed**: a test in `test_cli.py` cleared three named override caches while its temporary tree was still patched in, leaking one invented row into every later test in that worker -- three unrelated `test_save_slots.py` failures that only appear when the two files shard together. **Phase 6 makes it data a patch report reads**: three repositories -- `MapLayoutRepo` (161 maps), `BehaviourRepo` (248 scripts), `GameAttributeRepo` (254 attributes) -- so the comparison goes **165 to 168 repositories** with nothing in `core/diff/` touched, because `diff_data` walks the registry and a repository is discovered by walking the package. **Phase 7 makes it legible**: a map's layers, actors and regions are keyed by their own names, so 1.20a to 1.20d reads `Actors -> NPCs 18 -> X: 273 -> 254` rather than `Actors [14] -> X` -- all three measured unique within every map first, a repeat reported rather than dropped, and a behaviour's events left a list because four handlers called `Created` on one script is ordinary. That patch **added `uAquaB9`, Ancient Fissure**, and the report now says what stands on it and what it is painted on. `renderer` measured **false** (60 logic files byte-identical); `format` is **true**, and the re-derivation cache proved why rather than assumed it -- gated on the two counters, it served entries predating the repositories and reported **no map changes at all** while printing that it had re-derived | `core/extract/mbs_types.py`, `core/extract/mbs.py`, `core/extract/mbs_resources.py`, `core/extract/maps.py`, `core/extract/behaviours.py`, `core/extract/mbs_pass.py` (all new), `core/extract/runner.py`, `core/store/npcs.py` (new), `core/sprites/animate.py`, `core/cli/sprites.py`, `core/tools/scenes/` (new), `core/tools/reports/behaviours.py` (new), `core/tools/reports/questions.py`, `reports/` |
| 61 | [The resource table, read properly](tasks/done/61-the-resource-table-read-properly.md) | [dispatch](prompts/done/61-the-resource-table-read-properly.md) | **Opus** | M | ✅ **done -- and the export was shipping two monsters under each other's names.** `sprite-2-214` is a pirate captain in a skull hat and went out as **Boomy Mine**; `sprite-2-215` is a spiky mine and went out as **Dreadnaught Captain**; `sprite-54-43` is a smelter and went out as `BossDoor3`. Task 60's figures reproduce exactly -- **551 of 691 names agree, 63 of 63 sprites differ, 675 animations against 855**, positions vouched for 534, ids equal file numbers on 61 of 63 -- and the diagnosis under them was half the story. **The 140 disagreements are not just sprites**: 63 sprites, 40 custom blocks, 14 fonts, 14 music, 8 actor types, 1 background, and the old reader was mostly **reading each record's own id back as its name** -- `' '`, `'!'`, `'$'`, incrementing with the id. **`aligned` protected nothing.** Each animation records the size of the sheet it is drawn on, and that size is the shipped PNG's own size for **855 of 855**; the same check against the ordinal's 534 vouched-for sheets gives **459 agree and 75 contradicted by the picture**. The second breaker of an ordinal was never known: **a record may list its animations out of id order**, which no amount of careful counting can see. So the id is read, `aligned` is gone, and the size check is a test in its place. **Three independent confirmations**: the declared ids reproduce **57 of the 60** hand-worked `sprite_sheets.toml` bindings, **all 35** hand-measured frame counts, and **all 76** hand-counted grids -- and the 3 bindings they contradict are exactly the entries whose own note says the picture could not be measured. `sprite_sheets.toml` is emptied (an entry always wins, so keeping the 3 would put the swap back) and one `sprite_grids.toml` entry moves to the monster it was always measured on. **One reader, one pass**: `extract/resources.py` and `resource_pass.py` retired, `mbs_pass` writes `_resources.json`, and **all 51 archived captures decode through the declarations** with record counts agreeing on every one. **The sheet route is asked before the resource route** -- without it, correcting actor 1's blank name to `Monster` renames all 238 of sprite 2's files and the sprite export finds nothing to cut. **416 export rows change, none added or removed** (159 names, 334 frame counts, 19 routes); named 5,258 → 5,275. Found and not fixed: **the game does ship the sprite grid** -- `across` and `down`, reproducing all 76 hand-counted grids -- which `sprites/grid.py` said was "absent at every offset"; the claim is corrected, the detector is not retired. `format` measured **true** (exactly one section file differs, `_resources.json`); `renderer` **false** (no section the logic reads changed). Tests 2,923 → 2,924 | `core/extract/mbs_resources.py`, `core/extract/mbs_pass.py`, `core/extract/runner.py`, `repos/misc/asset_repo.py`, `repos/overrides.py`, `core/store/sprites.py`, `core/sprites/grid.py`, `overrides/sprites/` |
| 63 | [Where an actor stands](tasks/63-where-an-actor-stands.md) | [dispatch](prompts/63-where-an-actor-stands.md) | **Opus** | ? | ⏸️ **waiting on measurements** (maintainer, 2026-09-01). The placement rule is known and written down; what is missing is the maintainer's screenshots of the remaining towns. **The brief and prompt are committed** — this row said for days that they were not, which was wrong and made the task look unreviewable | `core/tools/scenes/map_picture.py` |
| 64 | TypeScript against 3.0 | — | ~~Opus~~ | ~~?~~ | ➡️ **absorbed by 65** (decision 94) — it built the right tool and pointed it at `../IdleonWikiBot3.0`, **202 models, eighteen months stale**, and the report never records which checkout it read. Its work is **committed on `task-64-typescript-against-3-0`** (`d4836dd`, 2026-09-01) — the tool, its six passing tests, the README row and the wrong report — so 65 carries it forward rather than redoing it. Not merged to main | `core/tools/port/ts_changelog.py` |
| 65 | [The export a consumer can still read](tasks/done/65-the-export-a-consumer-can-still-read.md) | [dispatch](prompts/done/65-the-export-a-consumer-can-still-read.md) | **Opus** | L | ✅ **done** (absorbs 64) — **the baseline was a third tree, not either of the two the brief named**: the consumer vendors its own copy of 3.0's output, 257 models and 161 repositories dated 2026-08-27, a strict superset of `IdleonWikiBot3.0-master` by exactly `FountainCurrencyRepo` and `FountainUpgradeRepo`. Measured against it the brief's headline reproduces exactly — **117 shared, 51 only ours, 44 only theirs** — and the report now **stamps which tree it read and when that tree was written**, which 64's did not and is why a wrong report read as a right one. The comparison is **by value**: rows joined by the key each side declares them with (we key `ItemRepo` by number and the fork by item name, and 15 repositories differ that way), columns matched by what they hold, and **19 matches on fewer than four distinct values counted and refused** rather than published — `bronzeNode → x7` is one of them. **Six values were simply wrong.** `BuildingRepo.bonus` was an empty string in 27 of 27 rows because the split marker is written with spaces and the column arrives with the game's underscores. **`SushiUPG` and `MineheadUPG` were read at the wrong columns** — the game's own rules say column 1 is the max level, so 33 of 45 sushi upgrades published a max level of 1, and a cost multiplier was not carried at all. **`CompanionDB` rows are twelve wide and eight were read**, losing every companion's second bonus. `baseShinyRate` is a fraction. A float is written as an integer only below 2^53 — `2.5e43` was published as 44 digits, **27 of them binary noise**. **`NjEQ` is six models rather than one**, and the `ItemStat` rule names four columns the fork left as `xN`. **Display text carries both forms**: still a string, with the game's own text beside it, and a `GameText` class crossing into TypeScript that derives one from the other — **101 differences settle outright**, and the cost is strict equality, which appears **17 times** in the consumer's own code. **The brief was wrong about the two ‘different source field’ strings**: `SigilRepo` is `string.capwords` and `UpgradeVaultRepo`'s `製` is a marker the fork reads `hasTooltip` from. **`baseShinyRate` is the only unit change** — every changed and renamed numeric field was scanned for a constant ratio, nested leaves included. **Three more fork defects found**: `LabBonusRepo` has `bonusOn` and `bonusOff` swapped on all 18 rows, and `BribeRepo` publishes `-1` for six amounts and rounds a cost by seven digits. **All 94 changed and 91 uncounterparted fields are declared with a reason** in `overrides/names/export_differences.toml`, and the guard fails both ways — on a difference nobody declared and on a declaration nothing measures. The 44 repositories are accounted for: 11 under another name, 1 dropped, 32 unmatched here, of which **6 are already emitted** and show up only because the fork's exported file carries its class name where its source file carries a different stem. **12 of the 15 `xN` columns kept their neutral names**: no rule in the deciphered logic reads `ColosseumInfo` at all. `format` measured **true** — **312 of 336 export files byte-identical, 24 differ, no row count moved**, keys move in 6 repositories; `renderer` measured **false**, 60 logic files identical | `core/tools/port/` (4 modules), `core/export/ts_export.py`, `models/types.py`, `models/world6/ninja_item.py`, `models/world7/sushi.py`, `models/misc/companion.py`, `overrides/names/export_differences.toml` |
| 66 | [The wiki gets its pages back](tasks/done/66-the-wiki-gets-its-pages-back.md) | [dispatch](prompts/done/66-the-wiki-gets-its-pages-back.md) | **Opus** | L | ✅ **done, three phases -- and the first finding is that the reference is a museum rather than a snapshot.** 3.0's `exported/repo/` JSON is **1.19 exactly** (all 2,400 of its items are in our 1.19, none missing; 1.18c misses five), but its `wikitext/` is older and **not one age**: NpcRepo's pages match **1.04 or earlier** and EnemyRepo's stats fit a **pre-1.00** capture on 196 of 290 monsters against 146 for every numbered build. The head cache states its own vintage, Steam build **208**. **The exporter that wrote them is gone** -- `exportWikiMult` exists only inside a commented-out block in `main.py` -- and the surviving `writeWiki` methods **do not reproduce 3.0's own pages**, so matching 3.0 means matching the files. The brief's 2,669 is **2,657**. **Phase 1**: a new `core/wiki/` package writes template calls from the models, and `wiki` / `wiki-diff` write and score them. **Nine of eleven repositories emit, 3,032 pages, and 1,391 of 2,481 shared pages are identical byte for byte** -- 1,184 of 2,043 items, 176 of 286 monsters, 27 of 41 drop tables. **NpcRepo's byte-identical count is 0 and cannot be otherwise**: 3.0's reader split the game's rows on commas, quotes and semicolons and lost all three from every line it stored -- **1,192 lines across 92 of 95 pages** -- and its own NPC pages hold **no semicolon and no double quote at all** against 1,898 apostrophes, which is how the set was measured. **61 of 95 agree** once that is set aside. Four classes belong to the reference and are named by the tool: punctuation it lost, **99 values its `str.strip("$$NEWLINE$$")` truncated**, prose a person typed, and the word `Unknown` it wrote where it had no value. The **1,610 that are simply different are the game**, checked by hand: Djonnut's quest rewritten, Desert Davey's gate 35 → 50, Green Mushroom 15 → 32 HP, `Pet Egg` → `Mob Egg`, and `noquest` a scraped count wrong for 23 of 94. **Three scraped caches lifted** into `overrides/tables/wiki_pages.toml` -- NPC prose, item prose, equipment sets -- because the game says none of it and it survives nowhere else; **absent and empty are different answers** and the page writes them differently. **Two repositories do not emit and both are missing data, not code**: `VendorRepo` needs a shop's price and `TalentTreeRepo` needs four columns of `TalentDescriptions` that `TalentRepo` does not read. **Phase 2**: the two-column `GenericFlex` changelog, one file per repository under its category, as a second renderer over the pages the app already builds; a row the patch *removed* has nowhere to go in a two-column form and keeps the left column under its own heading rather than vanishing. `{{patchnote}}` takes **old then new** on the maintainer's call -- nothing measurable settles it. **Phase 3**: an uploader that **prints its plan and stops**; writing needs `--upload`. **Three things say a page is ours and only one decides**: a marker comment on the page (the refusal), a category (so the wiki can list them), and a manifest beside the export (**a record, never permission** -- a page somebody has since rewritten is still in it). No credential in the repository, none printed; reading needs no account so the dry run never authenticates. Four API calls over `urllib` rather than a dependency that can edit a public wiki. **Found and fixed in passing**: `npc_heads.toml` keyed one row by the wiki's page title, so that NPC's hand-written location, star sign and maiden name never reached it and were re-rolled every run (27 → 26 undeclared). **Nothing has been uploaded.** | `core/wiki/` (new), `core/cli/wiki.py` (new), `overrides/tables/wiki_pages.toml` (new), `overrides/tables/npc_heads.toml`, `repos/overrides.py`, `models/npc/npc.py`, `docs/commands.md` |
| 68 | [One thing, one row](tasks/done/68-one-thing-one-row.md) | [dispatch](prompts/done/68-one-thing-one-row.md) | **Opus** | L | ✅ **done -- and the method was corrected twice, both times by the maintainer.** `reports/repo-overlap.md` sweeps every pair of repositories and sorts each overlap into four kinds. Every figure in the brief reproduced exactly off a fresh 1.20d export; the committed `exported/latest` was **stale at 165 of 168**. **500 of 620 pairs are positions inside positions**: a repository keyed by a bare number shares every key of any shorter one, so most of the corpus means nothing by construction. The four pairs with identical numeric keys are named as coincidences -- and the screen that would have 'found' them offers the game's **options menu** for the arena's 16 rows and its **`K`/`M`/`B` number suffixes** for the bell's 7, while offering nothing for the one pair that is real. **`MapPortalsRepo`/`MapSceneRepo` is real identity wearing a numeric key**, on three links none of which is a size argument: the game's own code reads `MapAFKtarget.indexOf(<monster>)` straight into `MapDetails[that]`; the **7** maps `MapName` calls a Town are exactly the 7 with no AFK monster; and **64** rows of `MapMainNPC` name an NPC whose actor is compiled into the map file `MapName` gives -- each at offset zero and no other. **First correction: comparing keys is not comparing subjects.** The maintainer said the talents shared data, the key sweep said eleven rows, and the sweep was asking the wrong question -- **92 of the 93 attack moves are a talent while sharing not one key**. Re-swept on identities, which also found `FeatherRepo` = `OrionUpgradeRepo` + `PoppyUpgradeRepo` row for row and all 86 vials already inside `BubbleRepo`. **Second correction: a parent is added and nothing is removed.** The first pass retired seven exported files and deleted two more; all nine are back, and `Repository.exported` and the `[retired]` accounting went with them. **Two parents.** `MapRepo` joins the four map tables under the map's own internal name -- 165 keyed rows, 327 ordered. `TalentRepo` becomes the join of the talent table, the attack moves and the enhancements, with the old one renamed `TalentDetailRepo`, **byte-identical in what it exports**. **The item trio keeps three files on the maintainer's call**, a parent having been built and withdrawn: they hold three different sets of fields and `ItemDetailRepo`/`SpecificItemRepo` **disagree in 408 places**, so each now cross-references the others. That exercise measured what embedding a polymorphic row costs anywhere: pydantic serialises a field to its declared type and silently drops a stamp's whole block, `SerializeAsAny` fixes it, and the union of all twenty is **worse** -- it validated **151 of 2,461 rows as the wrong member**. **Eleven repositories are already embedded whole in another's field**, a shape the four kinds cannot express and call a `subset`. Recorded, not acted on. `format` measured **true** -- **no file removed**, 2 added, 5 changed, of which 4 gain fields only and the fifth is the talent rename; `renderer` **false**. **2,750 tests** pass, from 2,716. | `core/tools/reports/repo_overlap.py` (new), `repos/misc/map_repo.py` (new), `models/misc/map.py` (new), `repos/talent/` (rename + parent), `overrides/names/repo_identity.toml` (new), `overrides/names/port_map.toml`, `repos/world2/bubble_repo.py`, `repos/world4/pet_repo.py`, `models/world7/owl_upgrade.py` |
| 69 | [What RANDOlist holds](tasks/done/69-what-randolist-holds.md) | [dispatch](prompts/done/69-what-randolist-holds.md) | **Opus** | M | ✅ **done -- and the brief's premise was wrong in the project's favour. `RANDOlist` has two name stores and the brief named the smaller one.** `overrides/tables/randolist.toml` already names **91 of the 115 rows**, hand-written, each carrying a `sample` of the contents it was named for and verified on every load; re-checked on 1.20d, **90 match their sample, 1 is volatile, 0 fail**. So the section-index file's 24 reader-names are not "the naming", and the real gap is **24 rows, every one at index 81 or later**. Of 32 content names worked out from the rows before that file was found, **28 duplicated a name already there** -- writing them would have given one row two spellings in two files. **The trap is worth keeping**: rows 68-72 are 15/11/13/13/13 map ids, each **100% of one world with no contradiction**, and "the World 1 map list" is wrong -- they are `killroy_rooms_w1..w5`, a subset (15 of Blunder Hills' 23 maps). Row 66 is the same trap: 12 classes, `FILLER`, 18 skills, and the game ships **29** classes, so it is `class_not_out`. **Corroborating against another table checks the membership, not the claim.** **Then swept the region nobody had swept.** The 91 were never a sweep: rows 0-80 are named **81 of 81**, and past 80 the only named rows were the **10** some repository reads by name. Nothing was appended -- every unnamed row is **byte-identical between 1.19 and 1.20d**, and only 2 of the 115 changed at all -- so the tail was untouched rather than hard, which is why re-deriving names in 0-80 duplicated **26 of 28** and the tail yielded. Added **9** names: `killroy_rooms_w6` (14/14 Spirited Valley), `ninja_knowledge_desc`, `ninja_upgrade_bonus_desc`, and a family of six -- `signature_item_bosses` plus the five item lists that align with it, **confirmed by the game's own display names at five of five positions** (Meteor to Meteorhead, iceknight to Ice Guard Helmet, frogGR to the Grumpy Obol of the Grandfrogger). The same route **refused** rows 104 and 112: every value is a monster, but 104 is 78 of the death note's 99 and 112 is 132 of 409, so membership names the universe and not the row. **`RandoListo2` is named for the first time** -- the game ships two of these sections and only one had been looked at; it had 3 names, all a reader's. It now has its own store, its own repository (`RandoListo2Repo`, the same class with a different section and file, so the sample check guards both) and **10 of 15 rows named**, both families included: the ten garden imports and one cavern's 24 upgrades. Only **1** of its rows is read by any rule. **RANDOlist 100 of 115 named, RandoListo2 10 of 15**; 20 unnamed across both, reported rather than cleared. New question 9 of the developer list, **the one question that prints its entries' values**, for entries no route reaches -- nothing reads them, nothing names them, and they hold only numbers: **68 across 8 ragged sections**, `RANDOlist` 6. Bounded on purpose -- unread and unnamed ragged entries number **1,482**, and an unnamed self-describing one is unfinished work here rather than a question. The finder reads **both** stores; reading only the section-index files calls **31 already-answered `RANDOlist` entries nameless**. `format` measured **true** (three exported keys gained); `renderer` measured **false** (the render path reads only `names/section_indexes/`, untouched). Tests 2,714 → 2,725 | `core/tools/reports/questions.py`, `overrides/tables/randolist.toml`, `overrides/tables/randolisto2.toml` (new), `repos/misc/rando_listo2_repo.py` (new), `repos/misc/rando_list_repo.py`, `reports/questions-for-the-developer.md` |
| 70 | [The wiki's own prose comes first](tasks/done/70-the-wikis-own-prose-comes-first.md) | [dispatch](prompts/done/70-the-wikis-own-prose-comes-first.md) | **Opus** | L | ✅ **done -- and the prose we held is 55% wrong.** Of **261** values where either side carries a paragraph, **143 differ**; 1,002 differences over 843 of the **2,005** pages read, and **674** of the 2,991 pages this project writes do not exist on the wiki at all. Read in **49 requests** of 50 titles, one at a time, cached per page; nothing logged in and nothing edited, proved by a syntax-tree test and an opener that refuses a POST. The live prose goes in its own file, `overrides/tables/wiki_prose.toml` -- `wiki_pages.toml` keeps the 3.0 cache, because **reporting drift needs both sides to still exist** and its own header promises nothing writes it. `prose.py` takes every note from the live file and **falls back to nothing** -- the only prose the old cache can still supply is 16 notes the wiki has since deleted. **Enemy prose is carried for the first time**: 138 rows, 16 with a paragraph; 3.0's `EnemyNoteRepo` 37 are 21 paragraphs, of which **6 unchanged, 6 rewritten, 1 removed** and 23 sit on pages with no `{{InfoEnemy}}`. The 289 pages with no infobox were checked rather than assumed -- `{{Boss}}`, `{{InfoDungeonEnemy}}` and `{{SkillNode}}` have **no `notes` parameter at all** and all 156 `{{InfoStamp}}` / `{{Fishingaccessory}}` ones are blank, so reading them gains **nothing**. Found in passing: **41 of `wiki_pages.toml`'s quest names had lost their first letter** to `str.strip("$$NEWLINE$$")` and the header said none had -- it was checked against the paragraphs, never the `name` keys -- so **11 notes reached no page at all**; repaired from the live pages, 5 left that neither the game nor the wiki still has. Every value is read back before the file is kept, and **290 of 290 were then found in their own page byte for byte** | `core/wiki/parse.py`, `scrape.py`, `prose_drift.py`, `prose_file.py` (new), `core/cli/wiki_prose.py` (new), `core/wiki/client.py`, `prose.py`, `enemy.py`, `overrides/tables/wiki_prose.toml` (new), `wiki_pages.toml` |
| 74 | [The branches nobody extracted](tasks/done/74-the-branches-nobody-extracted.md) | [dispatch](prompts/done/74-the-branches-nobody-extracted.md) | **Opus** | L | ✅ **done -- the corpus was exactly the direct children, 1,069 of 1,069, and is now 1,497.** The brief's diagnosis was the smaller half: chained `else if` accounts for **60**, and the cause it never found -- **a minified ternary chain, `"A" == e ? ... : "B" == e ? ...`** -- accounts for **429** of the 506. **The "98 plain `if`" second cause does not exist**: direct `if` branches were extracted at 1,069 of 1,069, and those 98 names were never branches of a dispatch function. The 313 was itself wrong -- it counted names string-compared to any identifier anywhere, the same call-site error the brief had already caught twice; the true figure is **1,575 branches, 506 missing**. `branches_of` now walks the whole body for an `if` or a ternary and **settles each enclosing guard against the key** rather than listing safe guard shapes, so `-1 != e.indexOf("Prowess")` and `"FISTICUFF" == e || "SPEAR" == e` discharge like a chain link does; **78 branches are refused and named with their guard**, never approximated. **`ActionBlock` 1 -> 22**, all four `Kill*` and `MakeOutpost_RG` in and rendering. **`ArbitraryCode` is 31, not 70** -- 37 of the 68 literals it is called with it never tests. **`Holes2`'s gaps are 0 called-but-not-held (was 24) and 27 held-but-not-called**; the brief's 17 was the overlap, not a gap. **All 1,069 carried-over rules are byte-identical**, 428 added, none lost. Task 51's checked-by-nothing **98 of 1,069 -> 521 of 1,497**, of which **419 is the new rules** and nothing that was checked stopped being. `against_bare` 1 finding, `distortion` 3, all four on newly extracted rules | `logic/dispatch.py`, `logic/report.py`, `cli/logic.py`, `tests/test_logic.py` |
| 75 | [A stale capture says so](tasks/done/75-a-stale-capture-says-so.md) | [dispatch](prompts/done/75-a-stale-capture-says-so.md) | **Opus** | S | ✅ **done -- `main` is green, and two of the three faults in the brief were somewhere else.** **The 46 `test_export.py` failures were never about `_resources`.** Every one is `CompanionRepo built empty and recorded no problem saying why`, of a repository that recorded **49** problems saying exactly why: a pre-1.20 `CompanionDB` row has 7 columns where `Companion` needs 12. The test measured how far the warning list moved across a `load`, and **73's `BonusRepo` sweeps the loader and builds all 177 repositories first**, so by then the count stands still -- a property of the game's rows deciding whether the suite is green. It now asks whether a recorded problem **names one of that repository's own sections**; every repository that builds empty anywhere in the archive does. **`formatVersion` cannot tell a stale section from a current one** and would have called five captures current: it is stamped when a capture is *taken*, and all five stamped `11` held the older `_resources`, having been captured hours before 61's extractor landed. **No capture on disk had the new shape**, so the 8 `test_asset_repo` failures were not about which capture the fixture picked. So the reader asks for the field it needs: a row without `type` or an animation without `id` **raises `StaleSection`**, naming the capture, the section and the one command that brings that capture current -- and **61's typecode fallback is deleted**, which was itself the compatibility reader that produced `'f'` for `Scenery2` and `'k'` for `GrassMaps`. A refusal is the loudest form of saying why, so the export sweep treats it as one rather than skipping the capture and taking the other 176 repositories with it. Also found: **`conftest._newest_first` sorted `1.20d` below `1.19b`** -- it dated captures from the transcribed manifest list and the five newest record no manifest -- so the fixture handed every test a capture five builds old; it takes `Archive.in_build_order()` now. **Verified against `main`'s 51 captures copied into the worktree, not the worktree's own empty tree**, which is the blind spot that produced this task and is now written into decision 190. **3,026 passed, 2 skipped, 0 failed** with the 46 stale captures present and untouched; one capture re-extracted by the command the refusal names makes its 20 tests pass and the other 45 stay stale. `format` measured **false** -- re-extracting reproduces **319 of 320** section files byte-identically and the one that differs is 61's `_resources.json`; `renderer` **false**. Export on a readable capture: **0 rows added, removed or changed**. Tests 3,026 → 3,028 | `repos/misc/asset_repo.py`, `core/extract/errors.py`, `tests/test_export.py`, `tests/conftest.py` |
| 76 | [The changelog nobody counted](tasks/done/76-the-changelog-nobody-counted.md) | [dispatch](prompts/done/76-the-changelog-nobody-counted.md) | **Opus** | L | ✅ **done -- the reference cannot be reproduced, and measuring why found a bigger fault than the one the brief named.** **58 of 3.0's 72 changelog pages are empty shells**; its upload gate sits after the file write, so it wrote 72 and would have uploaded **14**. Dating each of those 14 against all 51 captures: the `after` state is in **every** build we hold and the `before` state in **none** -- `wolfA` health 20000→30000 pins it to the unlabelled pre-1.00 capture -- so **we do not hold the left-hand build of any of them** and the honest count reproduced is **0**, a fact about the archive rather than the renderer. The grouping cannot be ported either: `SpecificItem`'s `sortKey` is **gone from the surviving 3.0 tree**, the same hole as `exportWikiMult`. Found on the way and worth more than the brief: **46 of 51 captures are format 3 and 5 are format 12**, and `wiki-changes` compared them as recorded, so on 1.19b→1.20 **9,243 of 29,895 field lines were our own models moving** and **29 whole pages were repositories that never changed**; it re-derives across a format boundary now. Maintainer, 2026-09-04: *"We need to be comparing like for like."* Also fixed, all measured on that patch: **57 ellipses gone**, **every JSON blob gone**, markdown out of page notes, and the app's changelog **byte-identical** over 76 files. `Meta.kind` groups changed rows by the sort of thing they are and returns all nine of the reference's item headings from our `type` field. Which repositories publish is now a hand-kept list -- **11 of 177 excluded**, `ItemRepo` first, whose **1,726 of 1,740 field lines belong to a repository that publishes its own page**. `wiki.settle` counts the class `wiki-diff` refuses: of 1,606 unclassified lines **440 are proven the game's and 1,166 never moved in 51 builds**, against 66's reading of "the game, in every case looked at". **Nothing published.** Not done: the reference's `{{ItemDisplay}}` (132 uses) and `{{patchnote/item}}` (59) are recorded, not adopted; the hub page is generated by nobody and stays that way; and `reports/repo-overlap.md` is **stale by 7 repositories**, none of them judged | `core/wiki/settle.py` (new), `core/wiki/changes.py`, `core/diff/changelog.py`, `core/diff/presentation.py`, `core/cli/wiki.py`, `models/base.py`, `overrides/layout/changelog_pages.toml` (new) |
| 77 | A test names its build | *(asked for directly, no brief)* | **Opus** | S | ✅ **done -- a fresh worktree runs green and says what it did not check.** Swept the suite for tests whose colour is decided by game data. **170 tests across 8 files asked the archive for whatever capture was newest**, which makes every assertion a claim about an unknown corpus -- and that fixture sorted `1.20d` *below* `1.19b` for want of a manifest, so those 170 were checking a build five older than the one they named. Another **13 across 4 files named `1.20a` or `1.20d` and failed** when it was absent, which is the whole of the "worktrees lack generated data" folklore: not a property of worktrees, seven lines. Maintainer's rule, 2026-09-04: *"tests are fine if they pin a specific version, but any version is a no. these tests should skip if that version isn't on disk."* So **every test names its build outright** and `conftest.extracted(label)` / `exported(label)` **skip** where it is not here -- which answers decision 168 in full, since 168's harm was that a lost capture *failed* thirty tests, not that they named it. **168 is superseded.** Every skipped build is named at the end of the run with its count and the command, read off the skip reports because `-n auto` puts every test in a worker. Found on the way: **`unread_sections.sections_read()` expanded a repository's declared prefix against `1.20a` whichever build it was asked about**, so a report on any other build compared one build's prefixes with another's tables and called the difference unread; and `extracted_sections` returned an **empty set** for a build that was not extracted, which reads into *tables read of total* as an extractor that wrote nothing. Both fixed. Measured against `main`'s 51 captures: all present **3,026 passed, 2 skipped** (unchanged); `1.20a` withheld **0 failed**, 10 skipped and named; `generated/` gone entirely **0 failed**, 2,898 passed, 80 skipped, two builds named -- from 13 failures. Not done: `test_world6.py` pins 6 row counts and 7 balance values of the game's own tables; measured across 7 builds 1.12-1.20d **not one has ever moved**, and the row counts are how a dropped row is caught, so they stand | `tests/conftest.py`, 12 test files, `core/tools/reports/unread_sections.py` |
| 78 | [One tree per kind of page](tasks/done/78-one-tree-per-kind-of-page.md) | [dispatch](prompts/done/78-one-tree-per-kind-of-page.md) | **Sonnet** | S | ✅ **done -- paths moved and nothing else, proved page by page.** The wikitext export is `wikitext/repo/` and `wikitext/changes/`; `_omitted.json` and `_uploaded.json` are records rather than pages and stay at the top. **The underscore rule is deleted**: it could only say what a directory was *not*, and a repository whose class name began with `_` would have stopped publishing with nothing reporting it. `wiki.trees` holds the `wikitext` name, the `Tree` enum and `title_of`, and **the tree decides the title** -- an entity page is its own, a changelog page is `Changelog/<version>/<Name>` -- so the uploader is handed `Tree.REPO` rather than reading a name. **`logic/` is not created and `Tree` has no `LOGIC` member**: a directory that always exists and is always empty claims something writes it. Verified against the **main checkout's** sections via `--sections-root`, against a copy of the export kept beforehand: **2,898 entity pages** compared by *(repository, published title, text)* and **19 changelog pages** by *(filed path, published title, text)* -- none added, none missing, none whose text moved; the reference comparison unchanged to the line at 2,505 shared / 407 identical / 393 new / 107 missing; the JSON export **782 files identical**. Two of the brief's counts did not survive re-measurement: **nine repository directories, not ten** (the tenth was `_omitted.json`, a file), and **`"wikitext"` was a path literal in four files and seven places, not thirteen modules** -- the rest were prose. Not done: `.claude/changes/76-...md` is a pending fragment that still says `_changes/`, and it is not mine to edit | `core/wiki/trees.py` (new), `core/wiki/export.py`, `core/cli/wiki.py`, `tests/test_wiki_trees.py` (new) |
| 79 | [The changelog reads like a debug dump](tasks/done/79-the-changelog-reads-like-a-debug-dump.md) | [dispatch](prompts/done/79-the-changelog-reads-like-a-debug-dump.md) | **Opus** | M | ✅ **done -- and two of the brief's three faults were already fixed.** The maintainer's sandbox page predates commit `6ade7db`: re-rendered today a container line carries **no value** -- `{{patchnote/bold|Sources [1]|1}}` with its fields beneath -- and **no page in either pair holds an ellipsis**, so task 76's guarantee stands untouched. The engine symbols in `Reference` were fixed at the source by task 80 and still appear only because **the changelog compares archived artefacts**: the format is now 13 and every capture is stamped 12, so they clear on the next capture rather than needing anything here. **Fault 2 was the whole of the work.** `Meta.hide` shipped declared, wired into all four renderers and empty; the finding the brief did not carry is that **it only ever reached top-level fields** -- `Source.origin` lives inside `Sources[n]`, which `_fields_of` opened as a raw dict with no style at all. On the maintainer's own framing -- *"Meta.hide should only act on one repos model. If that model contains another model, it uses that ones meta.hide"* -- **the declaration belongs to the model that owns the field** and binds wherever that model is held, so `ItemSources` does not and must not restate `Source`'s list. `RowStyle` gained the style of whatever each field holds, read off the annotation so a model in a list, in an optional or declared directly all reach the same place. **A hidden field is still counted at any depth** -- the tally accumulates as the lines are built, shared by every level of one row, because counting again afterwards means writing the rule for what prints twice. Hidden, each with its reason: `Source.origin` and `named_by` (provenance -- `origin` exists so a wrong source is traced to the route that wrote it), `Source.runtime`, and `Asset.path`/`preload`/`named_by`/`family`/`index`. **`AssetRepo` gets no wiki page at all**, on the maintainer's call, and that needed a *second* reason in `changelog_pages.toml` whose header until now took only one: the page is **not about the game**. It fails the existing test -- nothing else catalogues the packed files -- but a wiki reader did not come for byte lengths and a preload flag, and what a patch does to the art is section four's subject, answered better by matching on content. 3,014 of one patch's 9,268 field lines. **Nothing the game left at nothing takes a line on a row that arrived or vanished whole**: null, empty string, empty container, false **and zero** all report an absence rather than a fact -- a new nametag was eight lines of `strength: 0` before its two real bonuses. A field that really moved to zero is a comparison (`50 → 0` is the news of a nerf) and goes down another path untouched. **`names_from` was the wrong lever for the item pictures**: it answers two questions at once and overwrites `display_name` from the shipped table, which would replace the 280 names `SpecificItemRepo` is the answer for. Split: `keys_are` states the namespace alone, `key_namespace()` answers however it was said, and `SpecificItemRepo`/`ItemDetailRepo`/`ItemSetRepo` declare it -- measured as the only published pages 100% keyed by item names that did not. **20 repositories draw their rows as items now**, and the export is byte-identical either way. **Rows are drawn as the thing they name** -- `{{ItemDisplay}}` and `{{MonsterDisplay}}`, chosen by the namespace a repository declares its keys are in. **`Template:MonsterDisplay` does not exist yet and the maintainer is adding it**; measured first, of 384 monsters **185 have an `Idle.gif`, 123 a `Walking.gif` and 275 a page**, so no convention reaches half and a raw `[[File:…]]` from here would red-link two rows in three while inventing a presentation the wiki does not own. Separately: our own `{{InfoEnemy}}` asserts `|image=<name> Walking.gif` on **every** enemy page, so 68% of those infoboxes name a file that is not there. **Rows that name items are drawn as items**: `{{ItemDisplay|Lucky Candle}}` on the heading of the 17 repositories whose own `names_from` says so. Measured first rather than assumed: **7 of 11 item rows have a `File:<name>.png` on the wiki and 0 of 4 monster rows do**, and no `MonsterDisplay` template exists -- so nothing is drawn on a monster, on a row with no display name, or on a collapse sentence. The four items with no picture render a red link **deliberately**: the page announcing an item nobody has drawn is where an editor should be told, and asking the wiki at render time puts a network call in the page-writing path on a wiki this application has twice taken down. **A one-sided row also stops repeating its own headings**: every renderer names the row above its fields, so the `Display name` line beneath said the same words twice -- the container-line fault one level up. Left out and **not counted**, because it is shown rather than hidden. On the maintainer's call the **key and the kind go too** -- three of a helmet's twelve lines were `Fudd Hat`, `EquipmentHats141` and the `Premium Helmet` its own table is headed with. Cost measured: **3 of 601 rows** on 1.19→1.20 now look alike, all three a chat ring the game shipped as `Bronze Div Ring` at 1.20 and renamed Silver and Gold by 1.20d, with an empty `misc1` -- so the id really was all that separated them, which is the game's doing. **A new row's empty side is blank rather than struck through** (`{{patchnote|Sell price| |1|1}}`): the template crosses out whatever it is given, so `--` read as `==` on every line of every new row. **`typeGen` is hidden** -- `aHelmetMTX` picks which of the twenty item models gets built and says nothing `Type` has not. A *renamed* row is untouched -- that is the news, and it goes down the comparison path. Checked that no row is left with a heading and nothing under it. **`ELEMENT_LIMIT` is gone.** It wrote four elements of a list and a sentence counting the rest; the maintainer's rule is that a changelog hides nothing undeclared, and the measurement made it indefensible anyway -- **a remainder of one costs the line it saves**, and the withheld element is the *last*, so eleven of the twelve notes on 1.19→1.20 were withholding a companion's **five-star `chances`**. Its own reasoning was about bulk appends and was sound about those; it applied to every list regardless. **This is not `Meta.hide`'s opposite**: a hidden field is declared on the model that owns it, with its reason beside it and its count on the page, and a cap is none of those. **A list a row *has* is one numbered value; a list that *changed* stays an index at a time.** The two were answered the same way: a row arriving with `chances` took six rows labelled `[0]`–`[4]`, which labels five numbers by their array position. Now one line -- `1) 0.28 · 2) 0.35 · 3) 0.45 · 4) 0.57 · 5) 0.85` -- numbered because the position is what an element *means* (those are a companion's five star tiers), from one because `[0]` is an index, and dotted because `0.28, 0.35` reads for a moment as one number halved. Lists of **objects** still open into an entry per element. **A field nothing declares is still given its words** -- `levelReqToCraft` reads `Level req to craft`. The cause was not what the brief or I first assumed: `SpecificItemRepo` **builds one of twenty models by `typeGen`** and `model_class()` is the base, which declares 5 fields of the 18 a helmet has, so most of an item row was never going to be labelled. Sentence case, matching the declared labels beside it, because title case would file `displayName` and `display_name` under two labels for one field; `x1` and `i2` stay raw, since they admit nobody knows the column and a prettified name would hide the admission. The count reaches the terminal, the markdown and the app, and **not the wiki page**: a reader told “3 more field(s)” has been handed this project's bookkeeping and can do nothing with it, which is the distinction `_row` already drew about the internal name. **Every number is written positionally** -- `1e-07` is a once-in-ten-million drop chance and a reader shown that is shown the notation Python printed; `core.wiki.values.number` already existed for the wiki's drop tables and names the changelog's reason as its second, so the differ reaches across for it rather than carrying a second copy. **No page carries JSON at any depth.** A row's fields were opened once and no further, so a container inside one -- a map's `layers`, an enemy's `drops` -- reached a page as `{“id”: 0, …}`: **33 lines on 3 pages**, and where the last unformatted `1e-07` was hiding, since nothing formats a number inside a dump. Opened wherever found now; a list of scalars is the one thing left closed, because it is already on the line, numbered. **A monster's sprite geometry and an enemy's navigation are hidden** -- which face the sheet uses, how far it is nudged, which frame it walks and dies on; a patch note saying a rat's death frame moved 21→22 is this project reading an animation table out loud. `navigation` is a property of the page order, not the monster. `Drop.render` also used `:g` and printed `3e-07`. **Then swept every page rather than the ones complained about**: all 42, censused field by field with a sample of each -- **4,826 field lines over 290 (page, field) pairs** -- because a field's name does not say whether a reader can use it. Three kinds now go, each entry carrying its reason: **what the engine needs** (sprite geometry, an attribute's container kind, a compiled handler and its block, scene ids, `typeGen`), **what we wrote** (`BonusRepo`'s Confidence/Route/Repository/Path/Key, `UsesRepo`'s provenance, `DetDropsRepo.Route`), and **where a thing sits in a menu** (`CompanionRepo.Order` alone is 172 lines). Two more pages go unpublished on `AssetRepo`'s second reason -- **`BehaviourRepo`** (Stencyl's behaviour table) and **`MapLayoutRepo`** (how a map is *drawn*: opacity, blend mode, sprite ids). **The 760 lines of unnamed columns stay** -- `x1`-`x5`, `D`, `K`, `S` are the biggest group and are real game data nobody has named, already chased by the developer-questions report; burying them is the opposite of what that report is for. Re-rendering afterwards found one more fault nothing would have reasoned out: **a container whose every field is hidden opened into nothing and fell back to printing its own JSON**, the very thing opening exists to remove. Dropped now, at both levels. **A changed row with nothing left to show is not listed** -- hiding a field left **14 rows of 598** headed and empty (11 tome interface positions, Sovereign Emperor's navigation, one portal's scene id from both sides), which is a heading saying something happened and refusing to say what; a row that *arrived* keeps its heading, since that it exists is the news. **A card is a card everywhere** -- `Source.item_name` refuses a placeholder and asks the card's own row, which also fixes the NPC quest rewards that were publishing `DONTFILL` already. **Odds that say nothing are not written**: a coin's chance is `0` because coins are not rolled and `(0)` reads as *never drops*; a `1` only adds a decimal point to an assumption. **A card is named by the card** -- **all 278 are `DONTFILL` in the item table** and `{{ItemDisplay|DONTFILL}}` was reaching pages; the name is on the card's own row, `CardsZ27` → `Z27` → `Verminous Card`, and 271 of 273 have a page with 252 an image. **A placeholder is not a name in a heading either** -- `name_of` already refused a name that was the key spelled back and now refuses `placeholder_names()`, which identified 278 things while looking like one. **Money is drawn as money** -- `{{Coindisplay|69}} (0)`, the wiki's own inline coin template, which the quest pages already use; `{{DropTable/coin}}` is *not* it, since it expands to a whole table row and cannot sit in a `{{patchnote}}` cell. It exposed a flaw in what a line carried: a subject was a **name and a namespace**, and money has neither -- the template takes the **amount**. A subject now says three things (what is said, which run may be replaced, what to hand the drawing); for an item all three agree, for a coin the run is `69x Coins` and the argument is `69`. **An internal name is never written** -- an address rather than a fact, and where it is nested the same object carries the name a reader knows. **Nothing repeats the heading at any depth**, dropped by *value* because at that depth nothing declares which field the heading came from. **`Meta.first_only`** joins the presentation keys, declared by a monster's `damages`: the game writes the attack as a list of two, all 409 have exactly two and **the second is `1` on 398**, and the wiki's own infobox has always read the first and ignored the rest. **Measured, both pairs, at-the-time for 1.20b→1.20c and re-derived for 1.19b→1.20**: field lines 1,040 → **346** and 9,268 → **3,777**; pages 1,437 → **691** lines and 10,932 → **4,927** across 40 pages, with **0 JSON blobs, 0 exponents, 0 ellipses and 0 capped lists** on either. with the *Items* page 222 → **178** and *Companion* 2,762 → **2,411** even after uncapping. Collapse lines survive intact, `1533 rows changed only in Order` included; the only ones lost are `AssetRepo`'s `Size` collapses, which went with its page. `format` measured **false** -- 1.20d exported by this branch and by `main` into separate trees, **783 files, every one byte-identical** -- and two tests hold it: `core/export/` imports nothing from `core.diff`, checked by walking every module's syntax tree, and every field any model hides is still in that model's exported schema. `renderer` **false**. Tests **3,101 → 3,139 collected, 38 added**; the worktree collects 3,076 because `test_export.py` parametrises over exported builds it does not hold (64 → 14), which is missing data and not a regression | `core/diff/presentation.py`, `core/diff/changelog.py`, `core/wiki/changes.py`, `models/item/source.py`, `models/misc/asset.py`, `overrides/layout/changelog_pages.toml`, `tests/test_changelog_hiding.py` (new) |
| 80 | [The sources repo says w7b9](tasks/done/80-the-sources-repo-says-w7b9.md) | [dispatch](prompts/done/80-the-sources-repo-says-w7b9.md) | **Opus** | L | ✅ **done -- and `w7b9` is `Ancientfish`, which the game says outright.** Every figure the brief carried reproduced exactly on 1.20d: 1,971 items, 6,775 sources, **5,749 empty names (84%)**, 6,500 empty pages (95%), 481 identical duplicates, 467 `scripts.` references. **The "further 963" was not further** -- 963 is the total of extras over `(kind, reference)` groups and 481 of them are the identical ones, so the genuinely-differing remainder is **482**. **The nameless split is the deliverable**: `SourceNamedBy` now sits on every source in the register `AssetKind.NamedBy` set, so the two kinds of empty `name` can be told apart -- **458 never needed one** (`Kind`: the anvil is the anvil, and "Recipe: Copper Bar" on the Copper Bar page says the item back at a reader who is already there) and **238 are gaps** (`Unnamed`). Nameless **5,749 -> 696**. **`MonsterRepo` names 4,050 of the 4,125 drop rows** and nobody had ever asked it; a monster registration key is not a mystery. **The 75 that remain are five drop *tables* the game defines no monster for** -- `GrasslandsBoss` 46, `Boss6` 19, `GiantMobzz69` 8, `BirchTree2`/`3` 1 each -- and they are **kept, not deleted**: `GrasslandsBoss` is a near-copy of `wolfA` and `Boss6` of `Boss6A` at *different chances* (`CardsZ2` 0.045 against 0.04), so naming them after the boss they resemble asserts an identity the data denies, and a boss really does drop those items. **`ignored_enemies` is deliberately not applied here**: it answers *which monsters does a player farm*, which is `DetDropsRepo`'s question, and Grandfrogger, Snakenhotep, the Summer Spirit, Bandit Bob and the two forges are answers to *where does this item come from* whatever the first says -- **129 rows the two repositories disagree about, all named**. **No exported source quotes the engine, and most of them now say something instead.** The 467 `Code` references were 65 distinct handlers; `CodeGrantRepo` still records each against the same item so the trace survives one hop away in the repository that is *about* code grants. **The tempting fix is a trap**: `scripts.ActorEvents_124` numbers a Stencyl resource and 87 of the 89 resolve mechanically, but to `StatManager2` (91 rows), `PixelHelperz14` (57), `PixelHelper8` (49) -- the developer's scaffolding, which printed is the original fault one layer along and worse than a blank. So the resolved name is *evidence* and the shown name is a person's reading: **`overrides/names/code_grants.toml`, 18 handlers, two agreeing signals required** out of the event's name, the items granted, and the body read from the bundle. **16 more resolve outright** -- `scripts.SceneEvents_<n>` numbers a *map*, which the scene and map tables name between them. **34 of 65 handlers named, 31 left alone**, and 234 of the 319 `Code` rows now read `Code: Killing a monster` (54), `Code: The weekly boss's shop` (53), `Code: Dungeons` (51), `Code: A chat command` (21), `Code: Trapping` (8). **82 of the 104 items whose only source is code now carry a name**, which was the measure of the harm. The largest unknown was `ActorEvents_623._event_2`, 49 rows of statues: its body calls `_customEvent_weeklyStuffs` on `_UIinventory14`, so it is the weekly panel -- and those 49 are the `Statues` family row `WeeklyShopRepo` records and cannot expand. **The id is the key and the name is the evidence**: across 1.10 to 1.20d, 543 of the 683 resource ids in both keep their name and **not one is renamed** (the 140 that move go from blank or a stub `T`/`Y`/`2a` to a real name), so the override keys on the number and carries the name to check on every build, the way `randolist.toml` carries a sample; a mismatch is reported and the entry dropped. `_customEvent_OwlStuffz` has only its event name and stays unnamed, because a plausible reading of a symbol is still a reading of a symbol. A bundle id is not a handler -- `bun_r` is the game's own name for something it sells, so 50 rows over 24 ids are kept and admitted. **`page` is written by hand and never derived**, on the maintainer's call: the wiki writes an ordinary monster as `[[Crystal Carrot]]` and a skilling node as `[[Mining#Drops|Mining Copper]]`, so a derivation is right most of the time and publishes red links the rest, invisibly. 275 of 6,233 filled is the correct answer here. **The 481 identical duplicates are gone and the cause is measured, not guessed**: the game's own tables repeat rows -- `SubTableRepo` names a monster twice under one table 30 times, `EnemyTableRepo` lists an identical drop 28 times, `CodeGrantRepo` holds 174 identical grants -- and one `SubTableRepo` repeat costs one source per item in the table it reaches, which is why 30 upstream produced 220. Collapsed at the join and never upstream, because each of those repositories is faithfully reporting a table that really does repeat itself. **All 482 differing pairs were classified before anything was touched and none is one fact counted twice**: 242 are one monster reaching one item through two shared tables at two rates, 158 are two quests from one NPC, 16 are a monster's own list and a shared table it also rolls onto. **A vendor names the map it stands on** (`MapRepo`, 149) and **a task shop names its world** (42) -- the alignment is evidenced by the game's own text, one line of every shop reading "All <world> Mobs respawn", and pinned by a test rather than assumed. 6,775 -> **6,276** sources (naming a handler *raises* the count by 43: several `Code` rows on one item collapsed into each other while they all said nothing, and say different things once read); `origin` survives on every one, with a parametrised test per route. `format` measured **true** -- six files differ plus one new `ts/enum/sourceNamedByEnum.ts`, and inside `ItemRepo.json` the only differing paths are under `/sources`; `renderer` **false** (the wiki's item renderer reads `DetDropsRepo`). Tests **2,935 -> 2,970 passing** (78 -> 81 skipped), **36 added** | `models/item/source.py`, `models/enums/source_named_by.py` (new), `repos/item/source_repo.py`, `overrides/names/code_grants.toml` (new), `repos/overrides.py`, `tests/test_source_repo.py` (new) |
| 81 | [A test that survives its own project](tasks/done/81-a-test-that-survives-its-own-project.md) | [dispatch](prompts/done/81-a-test-that-survives-its-own-project.md) | **Opus** | M | — **READY, and it unblocks `main`.** `test_export_differences` has gone red four times and never because the export was wrong — each time because this project renamed its own fields. **Naming an unnamed column costs two red complaints** (`gone x5` and `changed x5 no longer differs`), and naming unnamed columns is decision 22, the main activity. 185 hand-written entries, 52 of them cross-references; 6 of the 9 commits that touched the file are Task 68 alone. Also: `GemShopRepo` is 109 rows against the fork's 125, so `section` reads as 125 disagreements when it is **one misalignment**. **The guard must not get weaker** — a field that keeps its name and changes meaning must still go red | `tests/test_export_differences.py`, `core/tools/port/ts_values.py`, `overrides/names/export_differences.toml` |
| 82 | [Release writes its message to a file](tasks/done/82-release-writes-its-message-to-a-file.md) | [dispatch](prompts/done/82-release-writes-its-message-to-a-file.md) | **Sonnet** | S | ✅ **done -- and the crash was the smaller half.** Reproduced first: a 733-line fragment through the real command, `FileNotFoundError: [WinError 206]`, and the tree it leaves photographed -- `pyproject.toml` bumped, `RELEASES.md` rewritten, the fragment deleted, **all three staged by the `git add -A` that runs first**, and HEAD unmoved. A second run stops, but by accident, on the dirty-tree check, whose advice is *"Commit or stash first"* -- **stashing there throws the release away**. **The limit is measured, not quoted**: a single `-m` argument gives out at **32,743 characters**, and 4.61.0's entry is **42,774** in `RELEASES.md` and **83,468 bytes** as a message, so it was a third past the limit on its own; the commit the architect made by hand carries 546 bytes, so the real body was never recorded. The message goes in on **stdin**, and `-F -` records the **same bytes** as `-m subject -m body` -- both run under git's default `whitespace` cleanup -- compared byte for byte by a check that stays. Encoded **UTF-8 explicitly** rather than left to `text=True`: this machine's locale is UTF-8 so it would have passed here and failed on a `cp1252` one, which has no character for the arrows release bullets carry. **A release now applies all of itself or none of it** -- every file is read before the first is written, and any failure from there to the commit puts all three back **byte for byte** (bytes, not text: a text round trip rewrites the line endings) and clears the index, so a failed release leaves a tree the same command can simply be run on again. **Undoing is safe because git moves the ref last**, measured over every way the commit can be refused -- message too long, no committer identity, a `pre-commit` hook saying no, a held `index.lock`, signing with no key -- **HEAD moves in none of them**. The one case outside that table is a run killed after the ref moves, so the rollback compares HEAD with what it was and **reports rather than restores**; and a restore that cannot finish says which half happened, since a held lock stops `git reset` while the files go back fine. The rejected alternative is leaving the files written and naming them: the tree still carries a number nobody agreed to. **Nothing is mocked** -- the five checks drive a real repository, the refusal is a real `pre-commit` hook, and each was shown to fail without the fix: put back on argv the long one dies with the original `WinError 206`, and with the restore stubbed out both rollback checks fail on *"The working tree is not clean"*. `RELEASES.md` untouched. `format` and `renderer` **false** -- no model, no exported artefact. Tests **3,096 -> 3,101 passing**, 81 skipped, **5 added**; `ruff` and `mypy --strict` clean over 818 files | `core/store/release.py`, `tests/test_archive_inputs.py`, `.claude/context/decisions/foundations.md` |
| 83 | [A curve and its arguments are one thing](tasks/done/83-a-curve-and-its-arguments-are-one-thing.md) | [dispatch](prompts/done/83-a-curve-and-its-arguments-are-one-thing.md) | **Opus** | M | ✅ **done**, 2026-09-06 — **Group A's six converted, 326 rows**, every count identical before and after: `SpecificItemRepo` 128, `ArcadeBonusRepo` 72, `PostOfficeUpgradesRepo` 72, `ChapterRepo` 20, `GuildBonusRepo` 18, `DungeonPassiveRepo` 16. `held()` gathers several columns into one nested field, beside `column()`. **`formula.Bonus` is gone** and `Scaling` has its four methods. **`Meta.leaf` not declared**: the rendered line is byte-identical either way, because `is_leaf()` is called by nothing — 27 declarations across 26 models are in that position. **Group C untouched**, proven by 170 of 177 exported files byte-identical. Group B's two are question 10 of the developer list, swept from the models rather than listed. | `models/common/scaling.py`, `models/base.py`, `models/formula.py`, six models, three repos, `reports/questions.py` |
| 86 | [A name is evidence, or it is a position](tasks/done/86-a-name-is-evidence-or-it-is-a-position.md) | [dispatch](prompts/done/86-a-name-is-evidence-or-it-is-a-position.md) | **Opus** | L | ✅ **done on `task-86-a-name-is-evidence` (worktree `../wt-86`, off `f27c0a6`), unmerged.** **196 confirmed -> 618, and 0 rejected -> 3** -- the queue's first rejections. **The 0.9 band was overstating itself:** it is documented as *two independent routes agree* and **762 of its 763 rows had exactly one route that produced a name**; the band now says what happened, in `verdicts.BAND_MEANING` because the report and the review page had a copy each and had drifted. **Confirmed 383 paired-index slots** across `AchieveReg` 268, `BribeStatus` 41, `StatueLevels` 32, `PrayersUnlocked` 19, `AnvilPA` 14, `ShrineInfo` 9 -- every one where a real save is **exactly** as long as the table, not merely long enough -- and **39 transcribed slots** where the game's own word for the function or rule the slot lives in shares a word with the name (`_customEvent_EmperorDed` / *Emperor kills*, `Bubbastuff.SpareCoins_Multi` / *Spare coins*), which is the agreement 0.9 claims and almost never had. **Three names at 0.9 were wrong and unspottable:** `save.StampLevelMAX[0]` was *+{ Base Damage* -- a real string from the right table at the right index, on a slot holding a whole stamp book. `named_rows` now refuses a ragged table (a table of groups has no name column) and a slot somebody has ruled on stays in the verdict table whether or not a route still reaches it, or the decision vanishes with the fix. **`Meta.leaf` removed**, key and accessor and all 27 declarations: **15 of the 27 have a `render()` that drops a field** (`Source` six), so it could not be wired up as declared, and `SAID` already does the half that works. **The stamp's thirteen columns are all accounted for from `_customBlock_StampCostss`** -- `i7` and `i9` are the *base* of a power and were called `..._exponent`; `i10` indexes `save.Lv0` and `i12` is a pixel offset. **New census** `reports/named-columns.md`: **458 names on positional columns, 64 with evidence**. Question 3 re-measured **175 columns across 47 tables** (not 187/51) and **33 of them hold one value in every row**, which the developer answers in a word. **3200 passed, 1 skipped** (3183 at branch point); ruff and mypy clean over 819 files. `format: true` (six exported stamp keys), `renderer: true` (**37 of 1,497 rules** changed text). **Decisions written unnumbered** -- `wt-88` was live. **Not done, and reported:** the 244 slack-corroborated and 94 uncorroborated transcriptions stay `proposed`; the 1,888 rows at 0.2 are untouched | `naming`, `models/base.py`, `stamp_item.py`
| 87 | A run reports the tree it wrote | — | ~~—~~ | ~~—~~ | ➡️ **absorbed by 100** (decision 94) — the same guarantee from another direction; brief kept at `tasks/done/87-a-run-reports-the-tree-it-wrote.md` and its measurements carried across |  |
| 88 | [Asked for a comparison, you get a real one](tasks/done/88-asked-for-a-comparison-you-get-a-real-one.md) | [dispatch](prompts/done/88-asked-for-a-comparison-you-get-a-real-one.md) | **Opus** | M | ✅ **the document that printed the remedy now applies it** — `changelog`, `update` and the app join `wiki-changes`; **`--rederive` inverts to `--at-the-time`**, and `--rebuild` comes with it. Whether a capture is behind is now one rule on **both** counters, asked of what this code writes: the three surfaces had asked three different questions and the app none. **Measured: one re-derivation 144.2 s** (extract 108.1, export 11.9, decipher 24.1) and 124 MB; a pair ~288 s; the same pair cached **0.003 s**, and a second consecutive `changelog 1.20d 1.21` **4.0 s** with both sides saying they read the cache. **The app builds the comparison you opened**, with the reason and a live bar, through its own runner rather than the pipeline — so it holds the one-run lock and is in the run log — and both the index and each repository page say which question their numbers answer. **A superseded entry is removed by the rule that found it**, file by file, reported: two rebuilds each `removed 1,186 files, 126.7 MB`; a link under an entry stops the removal. New `archive rederived [--prune]`; the cache holds **9 entries at 1,008.8 MB, 7 of them (755.1 MB) unservable**, and the maintainer's call is to leave that backlog. `format: false` and `renderer: false` measured against main's own cache entry — `data.json` byte-identical over 24.5 MB. **Found: 1 rule of 1,497 is not reproducible** (`DungAction.SwitchActivated`), three runs of one code giving two outputs; and 1.21's label row is uncommitted, so no fresh checkout can name it | `core/store/rederive.py`, `core/store/rederived_cache.py` (new), `core/cli/changelog.py`, `core/cli/wiki.py`, `core/cli/archive.py`, `core/store/update.py`, `core/app/` |
| 89 | The tables nobody has opened since 2023 | — | ~~—~~ | ~~—~~ | ➡️ **absorbed by 113** — merged to cut context loading; brief kept at `tasks/done/` and read in full by the merged task |  |
| 90 | [Two gates before the wiki work](tasks/done/90-two-gates-before-the-wiki-work.md) | [dispatch](prompts/done/90-two-gates-before-the-wiki-work.md) | **Opus** | M | ✅ **done -- and gate one turned out to be smaller than the brief thought.** `plan_page` already had `create_only`, used for the changelog hub, so create-once existed and only the marker and the way in were missing. **`only_data` is untouched**: the presentation pages come from the repo's `wiki/` folder rather than from a build, so they never enter the path it guards, and its reasoning is kept whole rather than loosened -- which is what trap 1 asked for. **How much of a page the project claims is one question, not two**: `Ownership` names *owned* (marked, rewritten every run), *created* (marked, written once) and *handed over* (unmarked, written once, then somebody's), and the marker follows from it; the fourth combination is a page claimed without saying so and no caller can ask for it. **`wiki-pages`** creates a subject's modules and templates, reports and leaves alone anything already there, and `--overwrite` -- the maintainer's amendment, *"we need an overwrite flag, since sometimes we need to iterate the pages"* -- rewrites one anyway, off by default and printing the diff of what it would replace. **The bound on that is the namespace, not the marker**: a handed-over page carries none, so nothing on the page could stop an `--overwrite`; `handover.py` refuses any title outside `Template:`, `Module:` and `Data:`, checked against the real folder. **`wiki-edit-once`** edits one article once, writing no marker and recording no ownership -- one `--page` and one `--file`, no list possible, and it refuses a page the bot owns, a page that is not there, and a file that would blank one. **`--adopt` is byte-identical** and no article is adopted. `wiki/_pages.json` names each file's page because the filename does not invert -- `_` is a colon in `Template_TomeStore`, a slash in `Template_TomeTable_row` and a space in `Data_Talent_notes` -- with a test holding folder and manifest in step both ways. **Two faults the real run found that a fixture would not**: `read_many` refuses more than 50 titles rather than truncating and the folder holds 55; and `core.diff.presentation` already existed, so the new module is `handover.py`. **Measured against the live wiki, reading only: 33 of the 55 pages are already there and 22 are not** -- the NPC, quest and dialogue set built in task 70 and never pasted, now one command away. `credentials_home()` says it returns a file. **Nothing was uploaded.** Tests **3,183 -> 3,204 collected, 21 added**, 3,123 passing, 81 skipped; `ruff` and `mypy --strict` clean over 821 files | `core/wiki/upload.py`, `core/wiki/handover.py` (new), `core/cli/wiki_pages.py` (new), `core/cli/wiki_edit_once.py` (new), `wiki/_pages.json` (new), `tests/test_wiki_upload.py` |
| 91 | [Half a test names its build](tasks/done/91-half-a-test-names-its-build.md) | [dispatch](prompts/done/91-half-a-test-names-its-build.md) | **Sonnet** | S | ✅ **one name, in one place, and the suite has no second instance** — both halves read a module-level `BUILD`; the sheet comes out of that capture's archived bundle and pak and the rows out of `sections/<BUILD>`, each skipping for its own reason and the rows half through the same `NOT_EXTRACTED` wording that puts the build in the run's closing summary. **The assertion is untouched** — `questDisp` is still the one allowed unmatched name, and an invented `Nobody_Home` on the sheet still goes red. **The sweep: 37 tests depend on this checkout's own data, 35 name a build and do not follow, 1 parametrises over every capture and names each in its test id** (`test_export.py`'s registry check, deliberate, marked `archive`), **and 1 did both** — this one. Measured over all four pairings: 1.21's sheet has 122 animations against 1.20d's 121, and 1.21's dialogue 123 rows against 1.20d's 122; **both same-build pairings pass either way round**, which is what says the fix is *the halves agree* rather than *1.21*. **The other mixed pairing passes and should not** — with the pin ahead of the sheet a dropped NPC goes unreported, so only one of the two ways to disagree was ever loud. 3,169 passed / 80 skipped, 3,249 collected before and after | `tests/test_npcs.py` |
| 92 | [A run owns its output directory](tasks/done/92-a-run-owns-its-output-directory.md) | *(found and fixed on a branch, no brief)* | **Opus** | S | ✅ **done — eleven stale pages were one command from being published as 1.21's news.** The changes tree is named for the newer build alone, and `run_wiki_changes` only ever wrote, so an at-the-time run's 24 pages outlived the re-derived run's 13. The eleven left over were `Bubble` (all 232), `Card` (all 273), `Item` (400), `Talent Tree` and seven more — **precisely the repositories 79 and 83 converted**, this project's own model work wearing the game's clothes. `changes.empty(root)` now clears first and says what it took; an at-the-time tree is **refused** at upload, and a tree recording no mode is still published, because not knowing is not knowing it is wrong | `core/wiki/changes.py`, `core/cli/wiki.py` |
| 93 | [The developer answered](tasks/done/93-the-developer-answered.md) | [dispatch](prompts/done/93-the-developer-answered.md) | **Opus** | M | ✅ **done, merged.** **Question 3 falls from 171 columns across 47 tables to 103 across 33** -- 68 answered, of which 66 are the document and 2 are task 98's. **Re-measured: 171/47, not the brief's 173/46 nor the committed report's 175** (a merged task named four `SpelunkRocks` columns without regenerating). The document answers **66, not 75**: `Titans` is 8 not 12 (the *I don't remember* comment spans exactly 5-8), `SpelunkRocks` 1 not 5, and `Owlz` is 7 wide against six names so column 6 is not covered. **Question 10 falls from 68 rows to 11** -- `ButtonTasks` folds into `Scaling` and `models/formula.py` gains `exponent`, `linear` and `step` from the author's own formulas, two of which turn out to be `bigBase` and `intervalAdd` under other names. **`TieredUpgrade` split four ways**: the author calls column 3 `Cost TYPE` in `ArcaneUpg` and `ArmoryUpg`, `Filler` in `UpgradeVault`, and does not cover `GrimoireUpg`, so one field could not be right about all four; `model_class` is overridden or the sweep attributes the Grimoire's three unanswered columns to every table. **`Research[32]` and `[43]` were reader-names the author contradicts** -- `UpgCost` and `ArmoryUpgCost` are orderings, corroborated by being permutations against tables of exactly 45 and 83 rows -- and `Spelunky[26]` is new. **The brief's four `RANDOlist` indices are three sections**: `Spelunky[26]`, `Research[32]`, `Research[43]`, and only 55 is `RANDOlist`. **`Titans` 5-8 unchanged.** Six unasked tables checked: five agree, and **`PlayerCapacities` column 0 is `ID` to the author and `order` to us**. **New evidence kind `developer`**, and `named-columns.md` now counts the author's words apart from ours: **543 positional names, 135 with evidence, 68 authored**. **3254 passed, 2 skipped** (3251 at branch point, same tree and data); ruff and mypy clean over 825 files. `format: true` (**66 exported field names**), `renderer: true` (**4 of 1,497 rules**, all four the two corrected orderings). Decisions **245-248**. Residue: `tasks/what-a-marker-and-a-gene-type-are.md`, unnumbered | `developer-notes.md`, `tiered_upgrade.py`, `formula.py`
| 101 | Two questions the report cannot ask | — | ~~—~~ | ~~—~~ | ➡️ **absorbed by 113** — merged to cut context loading; brief kept at `tasks/done/` and read in full by the merged task |  |
| 102 | [A sprite is drawn at two pixels to one](tasks/done/102-a-sprite-is-drawn-at-two-pixels-to-one.md) | [dispatch](prompts/done/102-a-sprite-is-drawn-at-two-pixels-to-one.md) | **Sonnet** | S | ✅ **done — every animation is written at two pixels to one.** 718 GIFs, **7,845 frames, every 2×2 block one solid colour**, every one exactly twice both axes, frame counts and durations unmoved, and 718 of 718 byte-identical across two runs. **The 2× was never a manual resize**: every `Idle` and `Walking` frame of the 2024 set is block-solid and **every `Death` frame is not**, so that art was already at two when the fade was composited — and no build we hold ships it (0 of 18,454 on 1.21), so nearest-neighbour is the only route. **The five cannot match the wiki's sizes**: the 2024 script cropped height once per sheet and we crop per animation. **The NPCs double too** — a second writer the brief did not name. Decisions 249, 250 | `core/sprites/animate.py`, `core/store/npcs.py` |
| 103 | Spelunking on the wiki | *(branch, no brief)* | **Opus** | L | ✅ **done — rocks, tunnels, elixirs and hauls published.** Two Cargo tables that each own their fields and **join on `Tunnel = Position` rather than copying one**; 115 rocks with POW requirement, health, amber multiplier and minimum depth. **Five tunnel slots deliberately not published** — the game's list holds fifteen and has named ten, and a placeholder on a page reads as a place. A **lore boss is a rock**, picked out by its minimum depth being its tunnel's boss depth. `ElixirRepo` and `HaulRepo` are new, both keyed by position because the game names neither. Fixed on merge: the branch failed `ruff` on an import block | `repos/world7/`, `wiki/` |
| 104 | [A mark is a number the page can sometimes say](tasks/done/104-a-mark-is-a-number-the-page-can-sometimes-say.md) | [dispatch](prompts/done/104-a-mark-is-a-number-the-page-can-sometimes-say.md) | **Opus** | M | ✅ **done — a mark vocabulary, an override per row, and a repository that refuses.** `core/bonuses/marks.py` names **eight** marks and not six — `]` is real in `Owlz` and `GuildBonuses`, `[` in `DungPlatforms`. **`}` has six readings across 52 sections**, and the sixth is the trap: in `TaskShopDesc` it is **a name, not a number** (*"craft Amarok }"*). `overrides/tables/readouts.toml` is per row with the bundle expression quoted; `ReadoutRepo` refuses an entry whose row was renamed or whose sentence lost the mark — an upgrade inserted at 30 refuses 5 of 15 readings and names each one. The shop gains a Cargo `Filled` **beside** `Description`: **six rows said**, **nine readouts recorded unsayable**, and the six rows that read `xx more amber` are gone. Placeholder is **`?`, never `x`** — the game writes `x` after a multiplier itself. **Two rows the note had wrong**: `Deep Pockets` reads an unnamed live depth (`(GenINFO[70]+1)/150`, not `7 x {%`), and **no rule anywhere reads upgrade 22**. Export: 797 files byte-identical, 5 added. 3268 → 3290 tests. Residue: `two-mark-lists-that-disagree`, `the-readers-own-tally-still-reaches-the-page`, `nineteen-sections-of-marks-nobody-has-read`, `no-rule-reads-spelunking-upgrade-22` | `core/bonuses/marks.py`, `overrides/tables/readouts.toml`, `repos/misc/readout_repo.py`, `core/wiki/data_pages.py`, `wiki/Module_Spelunking.lua` |
| 99 | [A re-derived capture is the same capture](tasks/done/99-a-re-derived-capture-is-the-same-capture.md) | [dispatch](prompts/done/99-a-re-derived-capture-is-the-same-capture.md) | **Opus** | M | ✅ **ten processes, one bundle, one answer -- and the suspect both findings named was not the cause.** `simplify_hoists`'s `sorted(key=len)` is not a total order, but its input is a deterministically-ordered dict and Python's sort is stable: **ten hash seeds, one output, untouched.** The source is `logic/values.py` -- `_candidates` answers with a **set** and `_next_value` scanned it keeping `saved > best`, so two equally-worthwhile values were separated by nothing but how their text happened to hash. **Ten seeds over 1.20d gave exactly two `rules.json`, five each, differing in exactly one rule of 1,497** (`DungAction.SwitchActivated`, `== 25` and `== 14` swapping `_value` for `_value2`); ordering the candidates gives **10 of 10 identical**. The other three artefacts were already the same bytes at every seed. **The deliverable is the test, and it has to fork**: hashing is seeded once per process, so two derivations inside one pytest process agree whether the code is a function or not -- a test written the obvious way is green against the fault it exists to catch. Three of them, each proven red against the code before its fix: the deciphered rules in two processes at two seeds (27 s, `slow`), **the whole pipeline in two processes at two seeds, all four artefacts identical** (~250 s, `slow`+`archive`), and a fast one where two runs build one entry and the entry ends up holding one run's work. **The race is closed by renaming, not by locking**: a build goes into `<hash>.building-<pid>-<n>` and takes the entry's name once it is whole and stamped, the entry it displaces is renamed aside and removed afterwards, and the swap retries for three seconds against the two ways it loses -- another run taking the name, and Windows refusing to rename a directory a reader has open, **both seen**. A run that dies leaves a directory nothing reads as an entry, and `archive rederived` lists it rather than reclaiming it: the pid may belong to a run still going. `format` measured **false** (`data.json` byte-identical across the change), `renderer` **true** | `core/logic/values.py`, `core/store/rederived_build.py` (new), `core/store/rederive.py`, `core/store/rederived_cache.py`, `core/cli/archive.py`, `tests/test_derivation_is_a_pure_function.py` (new) |
| 105 | [The rest of the marks](tasks/done/105-the-rest-of-the-marks.md) | — | **Opus** | M | ✅ **done — 39 sections, 86 readings, 681 marks settled**, zero problems on 1.21 and on 1.20d. `readouts.toml` gained a **reading that covers a column**, counted against every row it claims — the shape `ShopUpgBonus` and `Grid_Bonus` both have, and what lets one sentence say what `SummonUPG` does instead of 26 copies. Four verdicts now: 6 **says**, 73 **unsayable**, 4 **presentation**, 3 **not_a_mark**. The last two had to exist — a talent's second table and `DungeonTraitRepo`'s `~` meaning *and* would otherwise have printed `?`. **The premise did not survive measurement**: of the marks in published fields, most are not marks — quest `{{ItemDisplay}}` braces (2,576), a talent named `Symbols Of Beyond ~r`, dialogue ending `###`. The one live defect was the **chapter table printing `x Total Spelunking POW`**; it now publishes Form/X1/X2 and the page writes the mark. **Upgrade 22 is not a hole**: nine upgrades are read by no rule and all nine fire at a moment in play. `text.py` now derives `MARKERS` from the vocabulary (it was missing `#`, 52 uses, 0 of 2,058 grants move). `_says` splits a third shape, 5 rows. Export: 796 of 802 files byte-identical; 8 of 9 data pages byte-identical. 3295 → 3303 tests. Residue: `a-section-stored-the-other-way-up` (4 transposed sections, ~124 marks, blocked on `section_indexes`), `two-columns-nobody-has-identified` | `overrides/tables/readouts.toml`, `repos/misc/readout_repo.py`, `core/bonuses/marks.py`, `core/bonuses/text.py`, `core/wiki/data_pages.py`, `wiki/Module_Spelunking.lua` |
| 106 | Amber at text size, and `filled` passed through | *(branch, no brief)* | **Opus** | S | ✅ **done.** Amber icons are uploaded at twice the game's size, so one left to itself drew 60px and towered over its sentence — held to a **height** instead, since the five tiers are all 27px tall. Both Cost figures now say they are the price with nobody behind them. And **`p.store` never passed `filled`**: 104 published it, the template declared and stored it, `p.shop` read it, and nothing carried it the one hop between — so every mark on the page was still the placeholder | `wiki/Module_Spelunking.lua` |
| 107 | A number on a page uses the wiki's own templates | — | ~~—~~ | ~~—~~ | ➡️ **absorbed by 113** — merged to cut context loading; brief kept at `tasks/done/` and read in full by the merged task |  |
| 108 | The arcade shop on the wiki | *(branch, no brief)* | **Opus** | L | ✅ **done.** The gold ball shop is a Cargo table, and the hand-written one had drifted three ways — it listed **67 of the game's 72**, marked **eight of a rotation's nine**, and put its *"more expensive"* note on the six bonuses costing 139,478 and **none of the five costing 216,306**, the dearest in the shop. **`Module:NumberFormater` is now taken from the game's own display code** and `Chancedisplay` borrows it. A render found what review did not: `tostring` writes a small float as `2e-06`, so **a millionth displayed as 206**. A price is written with separators, not abbreviated | `wiki/Module_Arcade.lua`, `wiki/Module_NumberFormater.lua` |
| 112 | [Render every logic function, make re-derivation pure, fix update's reporting](tasks/done/112-fix-the-pipeline-render-missing-logic-make-rederivation-pure.md) | — | **Opus** | L | ✅ **done, three parts — and "why 73 and not 236" is that nothing was ever excluded.** `dispatch_by_function` walks all 2,754 definitions and keeps whatever `scan` finds branches in; the 163 it misses split into five reasons that account for every one — **32 take no arguments** and are skipped as data sections, **115 make no string test against any parameter** (they are procedures, not dispatchers), **7 dispatch on a parameter that is not the first**, **7 have every branch refused by a comma-sequence guard**, and 3 are compound `"key" == e && …`. The brief's *"27 already the right shape"* **does not survive measurement**: it counted string comparisons in the text, and `5sec`'s 44 "keys" are chest names compared inside a loop while `MonsterKill`, `dungeonKill` and `CastAttack2` test no string against any parameter at all. The two fixable reasons are fixed — **the dispatch key is now the parameter the branches test** (`NotateNumber` keys on its second argument, `GrowImgInstREAL` on its fifth), decided by trying each and keeping the one that explains the most branches, *measured against the walk* and not by counting string tests, which moves `PetStuff` and loses all 29 of its keys; and **a statement the minifier folded into a guard is kept rather than refused**, rendered as the statement it was written as. **1,499 rules → 1,578, 78 refusals → 52, and all 1,499 existing rules byte-identical** — `AFKgains` +10 (the AFK rates), `RNGitemdrop` +8 (the drop paths), `GetSetBonus` +4, `GrowImgInstREAL` +24. **The UI boundary is marked, not filtered**: 41 rules across five functions carry what they draw, from `overrides/names/logic_kinds.toml` with evidence, because `setAnimation` is what tells us a building is a shop and a dropped rule is invisible to the next reader. Three Stencyl engine rules stay, by decision. **Verdict on stage B: worth a task, and the biggest thing left — 60 functions the rendered corpus calls from 936 sites have no page**, `Talent` 100, `StampBonus` 81, `Companions` 74, `ArcadeBonus` 61. **Verdict on stage C: real and not next** — the locator cannot see one of the 462 `_event_*` because they are object properties rather than `owner.name = function`, so the reach is small and the consequence is half the bundle. **Part 2**: `manifest.json`'s `source` held an absolute path and is removed rather than replaced (the archive is content-addressed and 99's two-process test runs from one `REPO_ROOT`, so it could never have caught it); **one capture's work is done once** — a run finding a build in flight follows it and reports the other run's own step, weaker than a lock on purpose, and a follower whose leader stops beating notices in 5 s and builds. **Part 3**: the wiki root comes from the writer (1.21's 24 pages across 8 categories all raised against the first page's category); a reporting failure returns a deliberate **3**, because the capture is not what failed — and the brief's *"exited 0"* **did not reproduce**, an unhandled reporter failure is exit 1 through `python -m`; a half-extracted build now skips on `_manifest.json`, which `extract` already writes last, and names what is missing | `core/logic/dispatch.py`, `core/logic/report.py`, `core/logic/rules.py`, `core/logic/markdown.py`, `core/store/rederived_follow.py` (new), `core/store/rederive.py`, `core/store/update.py`, `core/cli/update.py`, `core/extract/report.py`, `core/extract/runner.py`, `overrides/names/logic_kinds.toml` (new), `tests/conftest.py` |
| 113 | [Number templates, stale Cargo tables, transposed sections, and the questions with no home](tasks/done/113-wiki-output-number-templates-cargo-tables-and-mark-readings.md) | — | **Opus** | L | ✅ **done — absorbs 107, 89, 110 and 101.** **Part 1**: a changelog number goes through the wiki's template for its *field*, from `overrides/wiki/number_templates.toml` — 39 entries against 825 (repository, field) pairs, because only 140 ever reach 1,000 and below that the template writes the digits. A monster's health now reads `2 E33 => 3 E35` where it read `2x10^33 => 3x10^35`, a drop chance `1 in 10 M => 1 in 500 M`. **The brief's premise did not survive measurement**: the page was never printing two 34-digit runs — `values.reading` already wrote the notation past 2**53, which no template parses, so the value is read back out of the text and handed over positionally. **107's central trap is gone**: after 108's rewrite `{{Numdisplay}}` renders `0.001` as `0.001` and `0.000000002` as `2 E-9`. What replaced it is that a **negative exponent gives `<BAD NUMBER>` and two maintenance categories with no message**, so every value is handed over positionally. And a new one: three significant figures rounded up make **50 of 1,548 changed lines publish as no change** — all prices and one level cap, so those are `plain`, agreeing with 108 from the other side. Terminal, markdown and the shared structure byte-identical on three pairs. **Part 2**: proposals only, nothing built, nothing uploaded — `.claude/notes/the-one-page-cargo-tables.md`. **`SlabOrder` is not one insertion of two**: the offset steps **30 times** over 24 values, 109 of 1,833 agree, 13 names are on it twice, and 23 of the 24 'missing' are `&#039;`. **`DefenseList` answered — we do not hold it**: two of three columns are `Module:DefenseCalc`'s, and it regenerates itself from `Enemies.Attack`. **Part 3**: `transposed = true`, a reading covers a *purpose*; 20 purposes, **151 marks**, all `unsayable` and **structurally so** — the row is the sentence, so there is no column beside it to point at. The 39 upright sections' 681 unchanged. 14 of the 20 purposes are identified by nothing and go to the developer. **Part 4**: `overrides/tables/written_questions.toml`, section 11 of the report, 5 questions, 4 of them freed from task briefs. **The report could not be regenerated at all** — a row path with no delimiter split on `""` and raised — which is why its header said `1.20d`; it reads the newest build on disk now. **+48 tests** (45 new, 3 from the new module and stem) | `core/wiki/numbers.py`, `core/wiki/changes.py`, `overrides/wiki/`, `overrides/tables/readouts.toml`, `repos/misc/readout_repo.py`, `core/tools/reports/questions.py` |
| 114 | [Raise or answer the residue threshold, fix line wrapping, split the questions tool, move the wiki-only overrides](tasks/done/114-fix-the-residue-threshold-line-wrapping-questions-tool-and-override-folders.md) | — | **Opus** | M | ✅ **done, four parts — and `main` is green.** **Part 1**: the engine-namespace bound is 22, and the number was never the question. **All 22 read and placed**: the receiver is the enclosing function's own parameter in **20** — `AdjustImgInst(t, i)` calls `t.set_scaleX`, `GrowImgInstREAL(e, i, n, s)` calls `e.get_width` on the image it was handed — is assigned in the rule body in `createPolygon.MbsWireframe`, and in `mapToList.keys` is the `var i = []` the function declares above the branch. **None is a receiver bound to nothing**, which is what the category exists for. The whole increase is two functions that had **no rules at all** before 112 keyed on the parameter the branches test: `GrowImgInstREAL` 0 → 24 and `mapToList` 0 → 1. Confirmed against the last export before 112 — 1,499 rules, engine-namespace **5**, and the five are five of today's six non-`GrowImgInstREAL` rules. **A count cannot tell a seventeenth easing curve from a receiver nobody has read**, so a second check names the seven functions. **Part 2**: `_wrap_line` split an indented line on a space, and the accumulator dropped every empty token the indent produced — first piece at column zero, continuations indented, a statement that had left its block. The indent is put back after the loop, so **every break position is where it was**; console view only, the stored formula and the markdown pages fold elsewhere. **Part 3**: 1,643 lines → **786 / 584 / 381** along the shape the file already had — the ten sweeps, the sections, and the document with `main`. `check_vocabulary` is at the top of the sections rather than 1,400 lines from what it guards. Two are still over 400 **on purpose**: cutting further means grouping the sweeps by what they read, a division the file does not make. **The four roots stayed in one module and are read through it** — `finders.SECTIONS`, never a second binding. **Both documents byte-identical across the split.** **Part 4**: `wiki_pages`, `wiki_prose` and `wiki_bonus_tabs` join `number_templates` in `overrides/wiki/` — pure moves, `git diff -M` 0 lines. **The rule is what could contradict the file**: the bundle can contradict a table of cauldron bonuses and has no opinion about what the wiki's own pages say. `format` measured **false** (362 files, byte-identical, exported both sides); `renderer` measured **false** (1,578 rules, 736,173 characters, identical). Tests 3,461 → 3,466 | `core/logic/report.py`, `core/tools/reports/questions.py`, `core/tools/reports/question_finders.py` (new), `core/tools/reports/question_renderers.py` (new), `repos/overrides.py`, `overrides/wiki/`, `tests/test_residue.py` |
| 115 | Render the value-returning functions the corpus still misses | [brief](tasks/done/115-render-the-value-returning-functions-the-corpus-still-misses.md) | **Opus** | M | ✅ **done. 1,578 rules across 87 functions becomes 1,678 across 187**, and every one of the 1,578 is byte-identical. **49 of the 100 added are called by an already-rendered rule** from 908 call sites, and **356 rules — 23% of the corpus — reach at least one**, so that many formulas stop leading to a name with no page. My census was wrong both ways: `_customBlock_` returns a value in **170** not 148, and **zero** of the 631 event definitions return one, not 46 — the 55 that look like it are `runLater` callbacks | `core/logic/dispatch.py` |
| 116 | [Strip narrative from comments and docstrings, and clean up](tasks/116-strip-narrative-from-comments-and-clean-up-the-codebase.md) | — | **Opus** | L | — **READY.** **33% of the codebase is prose** — 32,481 of 96,463 lines across 713 files, `wiki/changes.py` is 48% docstring. Narrative markers: **148 first-person**, 69 past-tense discoveries, 11 `decision N`, 8 dates. **The standard already forbids this**, so it is enforcement rather than a new rule — and it says *formal is the target, not short*, so this is not a deletion pass. **A reason is not narrative**, and nothing that is the only record of a fact is deleted without moving it first | `idleonwikibot/` |
| 117 | [Decide whether the 683 side-effect functions are rendered](tasks/117-decide-whether-side-effect-functions-are-rendered.md) | — | **Opus** | M | — **READY**, 115's residue, and a question before it is work. 697 functions return nothing and **14 are already rendered** — because they contain a string chain, which is the corpus's own test and has never been about whether a rule returns anything. **So "a rule returns a value" is not a line the corpus draws**; 115 drew it for the whole-function mode only. 463 `_event_*` and 168 `_customEvent_*` remain invisible | `core/logic/` |
| 109 | The invariant 99 did not reach | — | ~~—~~ | ~~—~~ | ➡️ **absorbed by 112** — merged to cut context loading; brief kept at `tasks/done/` and read in full by the merged task |  |
| 110 | Four sections stored the other way up | — | ~~—~~ | ~~—~~ | ➡️ **absorbed by 113** — merged to cut context loading; brief kept at `tasks/done/` and read in full by the merged task |  |
| 111 | The functions logic never renders | — | ~~—~~ | ~~—~~ | ➡️ **absorbed by 112** — merged to cut context loading; brief kept at `tasks/done/` and read in full by the merged task |  |
| 100 | A run says what it actually has | — | ~~—~~ | ~~—~~ | ➡️ **absorbed by 112** — merged to cut context loading; brief kept at `tasks/done/` and read in full by the merged task |  |
| 94 | Spelunking's columns have names | *(branch, no brief)* | **Opus** | S | ✅ **done — five of eight rock columns named from the wiki's own table headings**, checked against every rock both sides carry: `x1` **Health** (89/89), `x4` **Minimum Depth To Spawn** (89/89), `value` **Amber Amount Multiplier** (88/89), `x3` **POW Requirement Multi**, `x5` the tunnel's POW factor. `chance` became `pow_base` — it is not the requirement alone, but `pow_base x 100 x the tunnel's factor` reproduces the wiki on all 89. **`x2` kept its neutral name**: 0 on 104 rocks, 1 on 11, and nothing says what it selects. Found a real bug — **boss depth was off by one**, because the game adds one before showing it | `models/world7/`, `repos/world7/` |
| 95 | A half-extracted build reads as present | — | ~~—~~ | ~~—~~ | ➡️ **absorbed by 100** (decision 94) — the same guarantee from another direction; brief kept at `tasks/done/95-a-half-extracted-build-reads-as-present.md` and its measurements carried across |  |
| 96 | One rule in 1,497 is not reproducible | — | ~~—~~ | ~~—~~ | ➡️ **absorbed by 99** (decision 94) — the same guarantee from another direction; brief kept at `tasks/done/96-one-rule-in-1497-is-not-reproducible.md` and its measurements carried across |  |
| 97 | Two runs can build one cache entry at once | — | ~~—~~ | ~~—~~ | ➡️ **absorbed by 99** (decision 94) — the same guarantee from another direction; brief kept at `tasks/done/97-two-runs-can-build-one-cache-entry-at-once.md` and its measurements carried across |  |
| 98 | What an NPC's quest marker is made of | — | ~~—~~ | ~~—~~ | ➡️ **absorbed by 93** (decision 94) — the same guarantee from another direction; brief kept at `tasks/done/98-what-an-npcs-quest-marker-is-made-of.md` and its measurements carried across |  |
| 84 | `Meta.leaf` is declared 27 times and read nowhere | — | ~~Sonnet~~ | ~~S~~ | ➡️ **absorbed by 86** (decision 94) — a declaration resting on nothing, which is 86's whole question. Brief kept at `tasks/done/84-meta-leaf-is-declared-and-read-nowhere.md`; its measurements are carried into 86 |  |
| 85 | The names this project gave itself | — | ~~Sonnet~~ | ~~S~~ | ➡️ **absorbed by 86** (decision 94) — a name resting on nothing, which is 86's whole question. Brief kept at `tasks/done/85-the-names-this-project-gave-itself.md`; its measurements are carried into 86 |  |
| 71 | [Where a thing comes from](tasks/done/71-where-a-thing-comes-from.md) | [dispatch](prompts/done/71-where-a-thing-comes-from.md) | **Opus** | L | ✅ **done -- and the brief's own code search would have invented sources.** Every figure in the brief reproduced exactly off 1.20d: 1,684/2,771, 826/5,835, 608/1,625, **732** with no source, **59** placeholders, **673** unaccounted, **1,853** with no use, and the same 21 repositories referencing items nothing records. **Three did not.** `addNewItem` is the item registry, not a grant -- its 36 calls sit in `scripts.ItemDefinitions.make` beside `addNewEquip` (1,190) and `addNewConsumable` (222), and mining it adds **11 invented sources**. **No literal argument is a prefix**: all nine families appear as concatenations, so the prefix trap is a subset of the computed-argument trap and not a second one. And sweeping *every* call name in the bundle -- **3,592 distinct over 403,347 calls** -- found `_customBlock_GiveItem`, which no brief had: **195 calls, 87 items, 45 new**, and reading the code around it names the route outright -- the **purchasable bundles**, `bun_a` onward, each guarded by its own `BundlesReceived` flag and naming its own contents. The identical block is compiled into two scenes, checked to be the same 56 items rather than assumed from the matching size. **Phase 1 is the deliverable the mentions are.** `overrides/names/item_routes.toml` gives all **50** repositories that name an item id a verdict, a field and a reason; **25 are mentions**, and four of those are one word colliding with an item id -- `GuildIconRepo.colour` `Gold`, `MealRepo.bonusKey` `Cash`, `DungeonPassiveRepo.levelUpText` `EXP`, `ObolRarityRepo`'s two keys. An unclassified repository exits the report non-zero and a test refuses a source whose origin is a mention. **The `Drop` route was reading half the drops** -- a monster's own list and never the shared tables, so **98 items the project already knew a monster drops carried no drop source**, which is the whole of the 828-vs-732 gap. `Drop` entries **1,043 -> 4,416**. Mined: `CodeGrantRepo` 123 items, `FishPoolRepo` 22, `RefineryCostRepo` 9, `WeeklyShopRepo` 5, `TaskShopDescRepo` 2 -- **158 gained a source, nothing lost one**, 28 of them only by a run-time family choice and marked `runtime`. `SourceRepo` **1,684/2,771 -> 1,971/6,781**; no source **732 -> 574**; unaccounted **673 -> 527**; `SourceKind` emitted **10 of 13 -> 15 of 16**. **`RandoListRepo` yields nothing, by the rule rather than by assertion**: exactly one granting call reads a rando list and it picks its row at run time. `UseKind` and `DropRoute` type the other two, and `UsesRepo` gains the five routes the classification says it never read (**1,625 -> 1,810** entries). `SourceRepo` no longer declares `KeychainBonusRepo`, which it never read; `SourceKind.Keychain` is still emitted by nothing and is reported rather than removed. `format` measured **true** -- 5 of 172 repositories differ, one file added; `renderer` **false** -- every section byte-identical but the new `_grants.json`. Tests **2,784 -> 2,809** | `core/extract/grants.py` (new), `core/extract/grant_pass.py` (new), `core/tools/reports/item_routes.py` (new), `repos/item/code_grant_repo.py` (new), `overrides/names/item_routes.toml` (new), `repos/item/source_repo.py`, `repos/item/uses_repo.py`, `repos/item/det_drops_repo.py`, `models/enums/use_kind.py` (new), `models/enums/drop_route.py` (new) |
| 72 | [What a player sees](tasks/done/72-what-a-player-sees.md) | — | **Opus** | M | ✅ **renumbered from 66 at merge** (decision 95). A map picture drawn **for a named player from their own save**: of **51 actors a map hides conditionally, 20 removed for this save, 18 kept, 12 the save cannot answer, 1 asks what nothing here can read** — each named on the page with the question and the answer | `core/tools/scenes/` |
| 73 | [How do I improve this](tasks/done/73-how-do-i-improve-this.md) | [dispatch](prompts/done/73-how-do-i-improve-this.md) | **Opus** | L | ✅ **done -- and the vocabulary the game hands over is five vocabularies, not one.** Re-measured on 1.20d: **103 of 176** repositories carry a bonus or description field (brief: 88 of 168), across **155 (repository, field) pairs** and **42** field names (brief: 8), **14,488** non-empty strings of which **5,341** carry a marker (brief: ~2,600). The gap is a measuring error worth keeping: the marker alphabet is `{ } $ ^ ~ [ ]`, and counting `{` alone finds 4,710 and **misses `PetUpgradeRepo.boostEffect` entirely**, which is twelve bonuses written with `}`. **`bonusKey` is on three repositories, not two** -- `PostOfficeUpgradesRepo` carries 72 more, and **60 of those are slot ids** (`12a`, `13b`) rather than names; `StampBonusIndexRepo.bonus` (105) and `DungeonItemRepo.bonus` (45) are two more key vocabularies under other names. **472 distinct keys and 11 in more than one of the five**, so a key is evidence about its own rows and nobody else's. **Phase 1 is the deliverable the traps are.** `overrides/names/bonus_fields.toml` gives every field a verdict, a shape and a reason -- 107 `Effect`, 16 `Flavour`, 12 `Label`, 8 `Mixed`, 7 `Requirement`, 4 `Reward`, 1 `Continuation` -- and **the unit is the pair, never the repository**: `SpecificItemRepo` writes `effect` at four paths and it means a sentence at one, a machine key at another and a statistic's name at a third. The guard paid for itself on its first run, reporting **16 fields nobody had classified**, among them `StarSignRepo.bonuses[]` (136) -- **where the wiki's own *Pet Damage* star sign lives** -- `ArtifactRepo`'s five tier bonuses (205) and `SpecificItemRepo.misc1`/`misc2` (804). **33 bonuses, 1,793 rows placed** across 73 repositories, 108 by the game's own key and 1,685 by a hand-written phrase; **150 proposed and not exported**; **4,787 statements no bonus reaches, published rather than absorbed**. *Pet Damage*: the wiki lists 5, **we reach 4 and hold 5 it does not**; the miss is **Curviture of the Paw**, whose own text says `{x Higher Mob Power` -- the wiki reached it by an inference about the game's arithmetic that no reading of the text supports. *Shiny Chance/Speed*: lists 13, **we reach 12 and hold 3 it does not**; the miss is its Summoning row, `x Shiny EXP`, which **appears in no exported repository at all**. **`Shiny` is two different things**: matching the bare word puts twenty-odd Trapping **Shiny Critter** rows on Breeding's **Shiny Mob** page, so the phrases are narrow and Shiny Critter Chance is a bonus of its own. `bonus key` and `topic phrase` are declared **not independent** -- the phrases were written from the rows the keys already reached -- so **nothing here reaches the 0.9 band**, which is the honest answer rather than a missing route. `format` measured **true** -- four new files, every other repository byte-identical; `renderer` **false**. Tests **2,895 passing**, 55 skipped, **32 added** (29 new, plus the three override-header cases the new files parametrise); the 13 failures are the worktree's missing generated data and are unchanged | `core/bonuses/` (new), `core/tools/reports/bonuses.py` (new), `repos/misc/bonus_repo.py` (new), `models/misc/bonus.py` (new), `models/enums/bonus_route.py` (new), `overrides/names/bonus_fields.toml` (new), `overrides/names/bonus_topics.toml` (new), `overrides/tables/wiki_bonus_tabs.toml` (new), `core/naming/verdicts.py`, `repos/overrides.py` |
| 62 | [An NPC knows where it stands](tasks/done/62-an-npc-knows-where-it-stands.md) | [dispatch](prompts/done/62-an-npc-knows-where-it-stands.md) | **Sonnet** | S | ✅ **done** -- `NpcRepo` declared a location and Task 60 decoded every map, and nothing joined them. **112 of 121 NPCs are now placed, 9 in more than one map, 9 placed nowhere.** The brief's numbers all reproduced -- 95 placed by a map's own actors, **no orphans in either direction**, 80 of 85 declared locations agreeing and 5 disagreeing -- but **the declared field is the wiki's word, not the game's**: it lives in `overrides/tables/npc_heads.toml`, is the only surviving record of a scrape decision 3 dropped the repository for, and is **byte-identical for all 121 rows** afterwards. **`MapSceneRepo.mainNpc` turned out not to be a third opinion about the same thing**: 270 of its 327 rows carry a value, **159 are the game's padding `Z`**, and of the 99 distinct values **20 are monster ids or `Nothing`** -- it names a map's headline subject and places nobody. On the maintainer's call it still feeds the field, which takes the unplaced from 26 to 9, so decision 76c binds and **every placement records which source vouches for it -- 64 both, 40 an actor only, 19 the table only**. The **2 contradictions are carried, never resolved** (`Toadstall` stands in `Dungeon1` and `GrasslandsE`, the table says `ColosseumA`), and so are the **5 disagreements**, all the developer's own. The field is a **list on `Npc`, not `NpcHead`** -- **21 NPCs have no head at all** and three of them are placed -- and each entry carries **both names**, because four map files ship with no row in `MapNameRepo` and `Capital P` stands in one of them. `NpcRepo` reads `_maps` behind a `has_section` guard rather than depending on `MapLayoutRepo`: the section exists for **1 of 51 captures** and an NPC's dialogue must not stop arriving for the other 50. `reports/npc-placement.md` prints both sides of every disagreement. `format` measured **true** -- **6 files of the whole export differ** and no field on any row moved but the new one; `renderer` measured **false**, 60 logic files byte-identical | `models/npc/npc_place.py` (new), `models/npc/npc.py`, `repos/npc/npc_repo.py`, `core/tools/reports/npc_places.py` (new), `reports/npc-placement.md` |
| 10 | [The identification backlog](tasks/done/10-identification-backlog.md) | — | ~~Opus~~ | ~~L~~ | ➡️ **folded into 09** (decision 94) | — |
| 11 | [Logic quality: expressions, names, honest diffs](tasks/done/11-expression-simplify.md) | [dispatch](prompts/done/11-expression-simplify.md) | **Opus** | L | ✅ **done** — 4.2.0, four phases | `logic/`, `diff/logic.py` |
| 18 | [Link every name; file images by repository](tasks/done/18-name-everything.md) | [dispatch](prompts/done/18-name-everything.md) | **Opus** | L | ✅ **done** — 4.7.0, six branches, phases 1–5 | `export/images.py`, `repos/names.py`, `extract/resources.py`, `tools/` |
| 19 | [Output a human can read](tasks/done/19-readable-output.md) | [dispatch](prompts/done/19-readable-output.md) | **Opus** | L | ✅ **done** — decisions 143–150 | `core/tools/reports/questions.py`, `diff/`, `models/` |
| 20 | [Run every command from the app](tasks/done/20-command-gui.md) | [dispatch](prompts/done/20-command-gui.md) | **Opus** | L | ✅ **done** — decisions 151–153, 20 runnable leaves | `app/`, `cli/` |
| 21 | [One edit per line, and no broken slices](tasks/done/21-changelog-honesty.md) | [dispatch](prompts/done/21-changelog-honesty.md) | **Opus** | M | ✅ **done** | `diff/logic.py` |
| 22 | [Three fixes: the idle frame, and two changelogs that hide the change](tasks/done/22-idle-off-by-one.md) | [dispatch](prompts/done/22-idle-off-by-one.md) | Sonnet | L | ✅ **done** — 4.25.9, all five criteria | `sprites/animate.py`, `diff/` |
| 23 | [Wrap a whole rule so the change is findable](tasks/done/23-wrap-whole-rules.md) | — | ~~Sonnet~~ | ~~S~~ | ➡️ **folded into 22**, done with it | — |
| 24 | [Infer the save slots from what the game writes](tasks/done/24-save-slots-from-writes.md) | [dispatch](prompts/done/24-save-slots-from-writes.md) | **Opus** | L | ✅ **done** — 4.26.0, **595 of 949** proposed, none bound | `core/tools/saves/save_slots.py`, `overrides/names/save_indexes/` |
| 25 | [Proposals you can see, and a suite you can run](tasks/done/25-proposals-and-suite.md) | [dispatch](prompts/done/25-proposals-and-suite.md) | Sonnet | M | ✅ **done** — 4.27.0; suite 63s → 29s | `logic/annotate.py`, `tests/conftest.py` |
| 26 | [A death frame, a changelog that stays put, a diff that reports noise](tasks/done/26-walk-death-boundary.md) | [dispatch](prompts/done/26-walk-death-boundary.md) | Sonnet | L | ✅ **done** — all five parts | `sprites/`, `diff/`, `cli/` |
| 27 | [The logic overhaul](tasks/done/27-computed-indices.md) | [dispatch](prompts/done/27-computed-indices.md) | **Opus** | L | ✅ **done** — 4.28.2, five parts (absorbed 28) | `logic/` |
| 28 | [Make the rendered logic readable](tasks/done/28-engine-identifiers.md) | — | ~~Opus~~ | ~~L~~ | ➡️ **folded into 27** (decision 94) | — |
| 29 | [A false span, a hidden atlas, a leaking map](tasks/done/29-stale-inline-map.md) | [dispatch](prompts/done/29-stale-inline-map.md) | **Opus** | M | ✅ **done** — all three parts | `logic/`, `overrides/` |
| 30 | [The `inputs:` header lists what the rule reads](tasks/done/30-inputs-header.md) | — | **Opus** | S | ✅ **done** 2026-08-28 — raised from a question, not dispatched; 1,947 listed names → 594, 493 rules lose the line, 33 flagged as reused; also unpinned the suite's decipherer from a lost capture | `logic/inputs.py`, `logic/report.py`, `logic/markdown.py`, `tests/conftest.py` |
| 31 | [The corpus is pinned to a lost capture](tasks/done/31-corpus-pinned-to-a-lost-capture.md) | [dispatch](prompts/done/31-corpus-pinned-to-a-lost-capture.md) | Sonnet | M | ✅ **done** — 4.29.3; the fixture asks the archive, no number adjusted | `tests/` |
| 33 | [The changelog and the rule pages read](tasks/done/33-changelog-reads.md) | — | **Opus** | M | ✅ **done** 2026-08-28 — raised from a question, not dispatched; one layout for every rule this project shows, and a data page says a repeated finding once | `logic/layout.py` (moved), `logic/tokens.py` (moved), `diff/changelog.py`, `models/misc/asset.py` |
| 32 | [Get the lost builds back from Steam](tasks/done/32-recover-old-builds.md) | [dispatch](prompts/done/32-recover-old-builds.md) | **Opus** | M | ✅ **done** — 4.35.0; **49 builds recovered, 1.00 to 1.20b**, all with pak | `extract/`, `archive/` |
| 34 | Readable loops | — | **Opus** | M | ✅ **done** — merged; branch deleted 2026-08-29 | `logic/` |
| 35 | [What a real save is worth](tasks/done/35-the-save-as-an-oracle.md) | [dispatch](prompts/done/35-the-save-as-an-oracle.md) | **Opus** | L | ✅ **done** (absorbed 36) — 148 refutations, value check 668 → **865 of 1,070**, **87 agreements with the game's own answers** | `outside_data/` (new), `save/` (new), `core/tools/checks/statements.py` `statement_page.py` `statement_bundle.py` `oracle.py` `absurdity.py` (new), `core/tools/saves/save_slots.py`, `core/tools/reports/index_atlas.py`, `core/tools/reports/questions.py`, `docs/` |
| 37 | [The rest of the statement language](tasks/done/37-the-rest-of-the-statement-language.md) | [dispatch](prompts/done/37-the-rest-of-the-statement-language.md) | **Opus** | M | ✅ **done** — value check **865 → 973 of 1,070**, still **0 disagreements**; the remaining **97** are named and grouped, and **17 of them look like the two sides reading different slots** | `core/tools/checks/value_bundle.py`, `core/tools/checks/statement_bundle.py`, `core/tools/checks/statement_page.py`, `core/tools/checks/statements.py`, `logic/simplify.py`, `logic/rewrite_statements.py`, `logic/rewrite_expressions.py`, `logic/annotate.py`, `logic/residue.py` |
| 38 | [Ask the game ourselves](tasks/done/38-our-own-oracle.md) | — | **Opus** | L | ✅ **done** — not as briefed: the game's own code runs **offline** in Node, **237 rule functions**, **130 of 353** live answers reproduced exactly | `harness/` (new), `core/tools/checks/harness_oracle.py` (new), `core/tools/checks/oracle.py` |
| 39 | [Check the rules against the harness](tasks/done/39-check-the-rules-against-the-harness.md) | — | **Opus** | L | ✅ **done** with 38 — **1,527 agree, 14 differ** across 337 rules; two evaluator defects found | `core/tools/checks/rules_against_the_game.py` (new), `core/tools/checks/value_eval.py` |
| 36 | [Rules against a real save](tasks/done/36-rules-against-a-real-save.md) | — | ~~Opus~~ | ~~L~~ | ➡️ **folded into 35** (decision 94) | — |
| 40 | [One way in: layout, CLI, app](tasks/done/40-one-way-in.md) | [dispatch](prompts/done/40-one-way-in.md) | **Opus** | L | ✅ **done** (absorbs 41) — machinery moved to `core/`, `tools/` into five subpackages, `docs/` split from `reports/`; the five argument rules implemented as decisions 172–177; `commands` and `new-repo` added; the page reskinned with real progress bars. **Found and fixed: both app browsers defaulted to the OLDEST build.** | `idleonwikibot/core/` (everything moved), `core/cli/`, `core/app/`, `idleonwikibot/reports/` |
| 42 | The visual pass | — | **Opus** | M | ✅ **done** — 4.43.0; raised and run without a brief, so this row is the only record it happened. A real progress bar driven by the command's own streamed output, a design system on the eight existing tokens, an OS-following dark theme, and a run strip on every page. Decisions 184–189 | `core/app/`, `core/app/templates/` |
| 43 | [Patch day, and the naming scheme's first test](tasks/done/43-the-first-patch-since-everything-changed.md) | [dispatch](prompts/done/43-the-first-patch-since-everything-changed.md) | **Opus** | M | ✅ **done** — `update` named **`1.20c`** with nothing typed; captured, 50 in the archive. Decision 96's warning fired for real: **247 changed rules plain → 20 re-derived**, and data and assets came out byte-identical, so the whole format contamination was in the logic. **Two defects found and left for scoping: bare `logic` does not implement Rule 4 (`resolve.bundle_for` skips the archive), and `sections-diff` prints the manifest's provenance string instead of the label.** New companion **Verminous**; Ricecake went live | `archive/`, `generated/` |
| 44 | [Remove the weight, keep what it carried](tasks/done/44-remove-the-weight-keep-what-it-carried.md) | [dispatch](prompts/done/44-remove-the-weight-keep-what-it-carried.md) | **Opus** | L | ✅ **done** (absorbs 46) — **411 markers across 159 files to four**, and the four survivors are data. **The brief's grep missed the larger half: 221 references to the 3.0 fork across 138 files**, swept where narrative and kept where live. **The export is byte-identical across all 305 files touched** — 652 export files and 60 logic pages, diff empty. The suite **180s → 41s with every assertion intact**, and nothing sampled: `test_monster_sheets` 62.5s → 14.5s by deleting three duplicate reads, all 9,976 of its checks still made. **The brief's two premises were both wrong** — `slow` covered 20 tests not three, and `ImageCache()` costs 0.00s. Decisions 192–195 | every `*.py`, `tests/`, `pytest.ini`, both standards |
| 45 | [A change with no address](tasks/done/45-a-change-with-no-address.md) | [dispatch](prompts/done/45-a-change-with-no-address.md) | **Opus** | M | ✅ **done** — every changed rule now prints under its bullets with the changed parts marked in place, folded in a `<details>`; **23 of 23 edit bullets carry an address** where none did. The repeat count is counted off the marking, so `9 times` became **`in 9 places`** and the marks a reader counts are the number. **The brief's "12 bullets" was the raw half — there are 23.** Plus `exported/<v>/new/` (79 art, 73 unnamed, 0 monster sheets) and both Task 43 defects. Decisions 190–191 | `core/diff/whole.py`, `core/diff/changelog*.py`, `core/store/new.py`, `core/cli/resolve.py`, `core/diff/sections.py` |

| 13 | [Back-fill the 93 historical bundles](tasks/done/13-historical-backfill.md) | [dispatch](prompts/done/13-historical-backfill.md) | ~~Opus~~ | ~~L~~ | ❌ **cancelled** (decision 71) | `store/`, `archive/`; reads `codefiles/` |
| 14 | [Archived images are gzip, not PNG](tasks/done/14-blob-decompression.md) | [dispatch](prompts/done/14-blob-decompression.md) | ~~Opus~~ | ~~M~~ | ➡️ **absorbed by 16** (decision 86) | `store/blobs.py`, `store/capture.py`, `extract/pak.py`, `archive/blobs/` |
| 15 | [Generate the developer question list](tasks/done/15-developer-questions.md) | [dispatch](prompts/done/15-developer-questions.md) | Sonnet | M | ✅ **done** | `core/tools/reports/questions.py` (new), `reports/questions-for-the-developer.md`, `reports/questions-internal.md` (new), `overrides/names/save_containers.toml` (new), `repos/overrides.py` |
| 16 | [Archive the game's inputs; build `release`](tasks/done/16-archive-the-bundle.md) | [dispatch](prompts/done/16-archive-the-bundle.md) | **Opus** | L | ✅ **done** 2026-08-26 (absorbed 14; `release` now exists, so step 7 works) | `store/` (new: `versions.py`, `release.py`, `rederive.py`, `images.py`), `extract/images.py` (new), `export/images.py` (new), `cli.py`, `app/`, `diff/assets.py`, `overrides/archive/versions.toml` (new), `changes/` |

Effort: S under an hour, M a session, L more than one session.

**Order matters.** 01 defines the storage the others build on; 02 and 03 would be
redone if attempted first. 04 is independent and can run in parallel. 05 produces
the renderer 07 serves. 07 is the app the maintainer asked for on 2026-08-24, and
is now done.

### Task 07 is done

Built `app/` (a stdlib `http.server` app: `build_status.py`, `crossref.py`,
`views.py`, `server.py`) and `core/app/templates/` (jinja2), wired in as
`python -m idleonwikibot app`. Verified live against the real archive and the installed
1.19 build in a browser -- changelog (1.18→1.19 matches the CLI's own 278
changed rules, 5/61 repositories), rule browser (997 rules, residue filter
narrows correctly), data browser (61 repositories, 24,261 rows, the new
data↔logic cross-reference links 34 of 61 repositories to at least one rule).
475 tests (32 new), clean over the 34 files this task touched or added.

Both of the brief's own open questions were answered by the maintainer on
2026-08-26 (no minified source in the rule browser; yes, build the data↔logic
link) -- and two more surfaced while building that the brief had not
anticipated, both approved the same day: `logic.rules.RuleRecord` replaces
`_rules.json`'s bare-string rule with `{formula, calls, state, params}`,
because Uses/Reads/Inputs were never actually persisted (only ever rendered to
markdown prose); and `jinja2`, declared in `requirements.txt` but imported
nowhere until now, is used as originally planned rather than swapped for
something else. Full reasoning for all four in `tasks/done/07-local-app.md`'s
"Open questions" section.

**Not yet numbered.** Another worker (Task 09, porting) was live in the tree at
the same time these were decided; `decisions_log.md`'s own instruction for that
case is to report rather than claim a number, so they are not yet in
`decisions/app.md`.

**One outstanding item this surfaces, not this task's to close:** 1.19's
archived `rules.json` still predates `RuleRecord` (it was captured before this
task ran), so the rule browser currently shows "This capture predates
Uses/Reads/Inputs" for it -- handled gracefully, not a bug, but re-running
`logic --markdown` and re-capturing 1.19 would show the new fields. Folds into
the existing "re-capture 1.19" item below, which was already waiting on Task 09
landing its first porting batch.

**Ordering hazard, resolved.** 03 and 06 both touched `logic/diff.py`; 06
landed first (decision 49) and taught it to normalise both sides so its
reformat cannot masquerade as a game change (decision 40), then 03 moved the
*finished* module -- canonicaliser and all -- into `diff/logic.py` and
`diff/canonical.py`. The `_residue.json` sidecar Task 07's rule browser reads
is untouched by either.

**07 is not blocked on 06, but is much less useful before it.** The rule
browser's residue filter has nothing to filter on until 06 lands (06 is done).

### Task 01 is done

The three things the 2026-08-24 review found outstanding have been closed, and
the review was right about all three.

1. **Tests: 321 → 341.** `tests/test_archive.py` is 18, and `tests/test_diffs.py`
   gained 2 for the key change in `export/diff.py`. They cover capture, an
   uncaptured artefact recorded as `null` rather than `0`, a version with no
   bundle hash, a label held by a different bundle, re-capture replacing in place,
   the no-op re-capture, `--force`, capture-order ordering with labels that sort
   backwards, a missing artefact naming the command that writes it, the blob store
   refusing two pictures under one hash, and the round trip with `sections/` and
   `exported/` deleted.
2. **Git repository: created.** One commit on `main`, no remote, nothing pushed.
   Not the two of decision 35 — the maintainer decided mid-task that the archive is local
   (decision 50), which supersedes the storage half of 25, 34's first clause and
   35 entirely. The archive commit was made, then dropped and its objects pruned;
   the repository is 300.79 KiB.
3. **The board was not updated.** This is that.

`ruff` and `mypy --strict` are clean, mypy now over 228 files rather than 207 —
`store`, `logic` and `export` were added to the `files` list (decision 36), which
closed a gap where `coding_style.md` claimed a coverage `pyproject.toml` did not
have.

Verified against the real pipeline, not only fixtures: 2.32 re-extracted, all five
versions captured, the blob store seeded with 16,232 images, and `changelog`
producing the 1.18 → 1.19 report — 5 of 61 repositories changed, 13 rules changed,
3 rules added, and the asset comparison correctly refusing to run because 1.18 has
no asset list.

**One thing was found and deliberately not done.** 93 historical bundles are still
on disk in `codefiles/`, back to May 2021. Back-filling them is possible and will
never be cheaper, but it is hours of pipeline, ~650 MB of working tree, no assets
for any of them, and many will fail to build against today's models. Decision 37
makes it a separate task rather than a clause in this one.

### The port gap is measured now: 82% ported, and the rest is blocked

**Task 09's porting is finished, in the only sense it can be**: every
repository that can be ported from the fork is ported, and the 29 that remain
each wait on something nobody has answered. 130 of 159 -- 82% -- from 75 (47%)
when the task started.

The batches, in order: the six item leaves plus `SpecificItemRepo`, decision
58's enemy group, six structured-section repositories, eight nested-section task
and shop tables, four that read two sections, nineteen leaves, the NPC group,
seven more leaves, and the four aggregators. Released as 4.12.0 through 4.20.0.

**The scope widened on 2026-08-26.** The maintainer: port everything that is not
blocked; the blocked ones wait on the developer question list. Measured across
the 85 then outstanding, **only 20 were blocked on anything** -- 18 ragged-section
repositories whose indices nobody has named, and 2 more behind them. The other 65
needed no answer anybody was waiting for. "Hand-work" in this tracker has only
ever meant `tools/port --write` cannot emit it, which is a statement about the
generator's one supported shape, not about the difficulty of the port.

Batches are branched, verified, merged and released one at a time (decision 135:
there is one working tree, so a long-held branch blocks every other task).

**There are two 3.0 trees on disk.** `Desktop/IdleonWork/IdleonWikiBot3.0` is the maintainer's
own, 120 repositories, stopped at the 2.28 era.
`Desktop/IdleonWork/IdleonWikiBot3.0-master` is the fork, 165 repositories, current, and a **strict
superset** -- `set(own) - set(fork)` is empty. `reports/still-to-port.md` was always
generated from the fork; the earlier gap analysis used the maintainer's tree. Decision 53 makes
the fork the source and the denominator.

| | 2026-08-25 | item batch | enemy group |
| --- | ---: | ---: | ---: |
| Fork repositories | 165 | 165 | 165 |
| 4.0 repository classes | 61 | 68 | **78** |
| Ported under the same name | 54 | 61 | **70** |
| Renamed, evidenced by a shared section | 4 | 4 | **5** |
| Dropped under decision 3 | 5 | 5 | 5 |
| **Outstanding** | 102 | 95 | **85** |
| **Coverage** | 58 of 160 -- 36% | 65 of 160 -- 41% | **75 of 160 -- 47%** |
| New in 4.0, no source counterpart | 3 | 3 | 3 |

**`ItemRepo` is 14 repositories away, from 19.** Measured through its whole
dependency closure, which is 38 repositories including itself; five of the ten
just ported are in it. The NPC group -- `NpcRepo`, `NpcHeadRepo`, `NpcNoteRepo`,
`QuestNameRepo` -- is now the thing in the way, along with `SourceRepo`,
`AnvilRepo`, `VendorRepo`, `GemShopRepo`, `PostOfficeRepo`, `TaskUnlocksRepo`,
`CustomSourceRepo`, `ItemSetRepo` and `SlabItemSortRepo`. That is the next batch.

**The enemy group was verified row by row against 3.0's own 1.19-era export.**
Four of the ten are identical -- `DropTableRepo` over 49 keys, `SubTableRepo`
over 44, `DungeonEnemyRepo` over 49, `MapPortalsRepo` over 327 -- and every
difference in the other six is a placeholder key 4.0 deliberately does not key
(decision 9), a recorded decision, or a 3.0 defect. The full table is in
`state/port.md`.

Three things it found and fixed: the game splices **26 drops** into its tables
after load and 3.0 carried 22 of them, four attached to the wrong monster;
3.0 discarded **19 of 122 boss attack damage values** to name collisions; and six
monsters were published linking to `Blank`, a monster that does not exist.

**Why the tracker missed them.** `reports/still-to-port.md` recorded what the
auto-generator *tried and could not prove*, not what is missing. Measured by
instrumenting `survey`: of 165 candidates it recorded 38 and dropped **127 before
any record** -- 51 already ported, 34 with dependencies, 12 reading two sections,
17 with non-flat sections, 6 with no section, 4 with an unresolvable alias. It was
stale in the other direction too: three of its 38 entries had already been ported,
because its already-ported test matched *model module stems* and two 4.0 files hold
two repository classes each.

**Three claims in the earlier analysis were wrong**, and all three are the same
mistake -- a plausible reading asserted without checking:

- "26 entries name repositories that exist in neither tree." All 39 exist in the
  fork. The generator cannot emit a name that is not a file in its source.
- "`EnemyRepo` -> `MonsterRepo`?" No: `EnemyRepo` is a nine-dependency aggregator.
  `MonsterRepo` is `EnemyDetailsRepo`, verified by 18 matching fields.
- "`PostOfficeRepo` -> `PostOfficeUpgradeRepo`?" No: `PostOfficeUpgradesRepo`
  already exists in the fork under that exact name, and `PostOfficeRepo` reads a
  different section entirely.

The tracker now refuses to be guessed at: a rename must name a 4.0 repository that
exists and that reads a section the source repository read, or
`tools/port_coverage` raises instead of rendering.

**The fork is a superset by repository, not by field.** Measured across the 145
models both trees share, exactly one is poorer in the fork: `NpcHead`, which lost
`birthWeight`, `starSign` and `mothersMaidenName` -- the three fields decision 4
keeps by name. `NpcHeadRepo` must be ported from the local 3.0 tree, and the tracker
says so on the row.

### Residue sweep, 2026-08-25

Audited every task against its actual state rather than its board row. What the
runners left behind:

**Done, and the board now says so.** Tasks 01 and 06 both still carried
"Status: unblocked" in their briefs. Fixed, with what each left behind.

**Blockers that had already cleared.** 02, 03 and 05 were still marked "after 01";
07 was "after 01, 05"; 08 was "after 02, 03, 04, 06". 01 and 06 are done, so 02,
03 and 05 are **ready now**, 07 waits only on 05, and 08 waits on 02, 03 and 04.

**One new task spawned: 13**, back-filling the 93 historical bundles. Decision 37
identified it and said explicitly it was its own task rather than a clause in 01.

**One finding folded into 08 rather than spawned.** Five files break
one-repository-per-file and one-model-per-file. It is five files, so it does not
deserve a board row, but it is not only style: `core/tools/port/port.py` matched on model
module stems and those doubled-up files made it report three ported repositories
as outstanding.

**One stale number killed.** Task 07's brief still described "4,683 rows". The
executive summary already recorded that figure as irreconcilable with anything the
export prints and dropped it; the brief had not caught up.

**Nothing left in the code.** No `TODO`, `FIXME`, `XXX` or `HACK` anywhere in the
tree. Tests, ruff and mypy all clean.

**The one thing a worker cannot fix.** Tasks 06, 09 and 10 are **entirely
uncommitted** — 49 changed or new files in the working tree, against three commits
in `git log`. `archive/` is gitignored and has no second copy, so the working tree
is currently the only copy of three tasks' work. See the questions below.

### Running tasks in parallel

Work out overlap from the **import graph**, not the Files column. Two tasks that
name different files still collide if one is rewriting an API the other builds on.

**Task 06 landed on 2026-08-25**, so the restriction below has lifted; it is
kept because **Task 11** inherits it almost exactly. While a `logic/` task is in
flight it owns all of `logic/` — `diff.py`, `rewrite.py`,
`report.py`, the new `simplify.py` and `residue.py`, and `tests/test_logic.py`. The
consumers that matter:

```
cli.py           -> diff.sections/.assets/.logic/.data, logic.markdown, logic.report
store/report.py  -> diff.logic.diff_rules, diff.sections, diff.assets, diff.data
store/capture.py -> logic.rules.RULES_FILE
logic/markdown.py-> logic.rules.rules_of, .write_rules
tools/*.py       -> logic.dispatch.branches_of
```

**Rewritten after Task 03.** All four comparisons now live in `diff/`, and the
`_rules.json` reader and writer moved to `logic/rules.py` rather than to
`store/` -- measured, `store/` only ever wanted the filename and the comparison,
while `logic/markdown.py` writes the file as part of the pipeline's own output.

| Alongside 06 | Verdict |
| --- | --- |
| **09** port gap | **Safe.** Nothing in `repos/`, `models/`, `core/tools/port/port.py` imports `logic/`. |
| **10** identification | **`scenes.mbs` is done and 06 has landed**, so the hold on the evidence-mining rounds is lifted. What 10 touched in `extract/` is `pak.py` and a new `scenes.py`, which is the seam with 04 — see below. |
| **04** runner split | ✅ **done**. |
| **02** cli package | **Now safe** — 06 landed and added its CLI surface. |
| **03** diff package | ✅ **done**. |
| **05** changelog | **Now safe** — `store/report.py`'s dependency on `diff.logic` (was `logic.diff`) has settled. |
| **07** | Waits on 05. **08** waits on 02. |

Among 04, 09 and 10 themselves: 09 and 10 touch different files inside `tools/`
and `docs/`, which is fine.

**The 04/10 seam hit exactly as predicted, and was caught in time.** Task 10
committed a fourth pass (`_extract_scenes`, using its new `extract/scenes.py` and
`extract/pak.py`'s `scene_table()`) to `extract/runner.py` on `main` while Task 04
was already mid-flight, working from a read of the pre-Task-10 file. Task 04's
worker caught the drift via `git status`/`git log` before writing anything to
disk that would have overwritten it, and redid the split against the
post-Task-10 file: four passes now, `extract/scene_pass.py` alongside
`resource_pass.py`, `assets_pass.py` and `sections.py`, all the same shape.
Verified byte-identical against a real `extract --version 1.19` both ways —
against the checked-in `sections/1.19` and against a second extraction run from
the pre-split code in a scratch worktree. The near-miss is worth naming for
whoever runs the next parallel pair: the warning in this file said the seam was
coming and it still needed a live `git status` to actually catch it.

**Tasks 11 and 12.** 11 owns `logic/simplify.py`, `logic/rewrite.py` and
`logic/residue.py`, so it conflicts with anything else in `logic/` -- which
`diff/canonical.py`'s `normalise`/`unbracketed` now sit outside of, since 03
moved them out of `logic/diff.py`. 11's output change still has to keep
passing that canonicalisation, wherever it lives; the file just moved. 12 is
disjoint *unless* its open question 1 is answered "rewrite the bodies", which
would put it in `logic/` too. **Run 11 before 12.** Both are safe alongside 09.

### Task 03's diff-package split

Done 2026-08-25, and it hit the same seam-detection story Task 04 did, in the
other direction: `logic/diff.py` had grown from the 374 lines the brief quoted
to 600 by the time this task ran, because Task 06 (which had to land first,
decision 49) added a ~250-line notation canonicaliser. The brief's own
`tokens.py` rationale -- self-contained, fiddly, reusable -- was extended to a
second new module, `diff/canonical.py`, to keep every file in the package
under 250 lines. `write_rules`/`rules_of`/`load_rules`/`RULES_FILE` went to a
new `logic/rules.py` rather than `diff/` or `store/`, the brief's two guesses:
measured by grep, only `logic/markdown.py` calls the writer, and `store/`
wants only a filename constant and the actual comparison. Full reasoning for
all three findings, plus the render-signature question the brief explicitly
asked the worker to decide, is in `decisions_log.md`, "Task 03 — the diff
package, worker's findings".

**One thing this task found and did not fix.** `logic-diff 1.18 1.19` now
reports 278 changed rules rather than the long-quoted 13 -- not a regression
(the canonicaliser moved verbatim), but decision 52's named boundary finally
showing up in a live command: the archive's 1.19 capture is in the
post-Task-06 rule format, 1.18's is not, so the 260 structurally-reformatted
rules read as changed until both sides are re-run through the current
pipeline. 1.18's bundle is not gone -- `idleon1.18.txt` is in the 3.0 fork's
`codefiles/` -- so re-capturing it is possible; it just was not this task's
job. Sharpens the existing "Re-capture 1.19 after Task 06" item below: it is
now visibly wrong in a command output, not only in the archive's stored form.

#### The hazard that has already bitten us

Every worker's steps 3 and 6 write to `context/decisions_log.md` and this file.
Two concurrent workers both appended a decision numbered **46** on 2026-08-24, and
it took a later audit to catch it. Four workers will do worse.

With more than one worker running, **the decisions log is the architect's to
write.** Workers report their decisions and reasoning; the numbering is assigned
once, in one place. A worker that must write it directly should append under a
clearly marked heading rather than claiming a number.

### Deliberately not in scope

- `extract/evaluate.py` (512 lines) and most of `logic/rewrite.py` (480). One
  method per syntax node — long because the grammar is, cohesive, readable top to
  bottom. Splitting them spreads one subject across files for no gain.
- ~~`core/tools/port/port.py`~~ — **no longer out of scope, and `survey` is no longer the
  worst function in the tree.** Task 09 split it into `candidates` / `_spec` /
  `_only_section` / `_model_of` / `_mapping` / `_key`: **104 lines and 37 branches
  became 52 and 7**, and decision 55 answers Task 08's first open question — it is
  not throwaway. `tools` is now in mypy's `files` list, closing the gap decision 36
  left open (241 files, clean).

  Two long functions remain there and are **deliberately** left, both flat
  template-writers rather than logic: `emit` (81 lines, 16 branches, unchanged) and
  `port_coverage.render` (76 lines, 7 branches). Task 08 may disagree; the
  measurement is here so it does not have to re-take it.

**The following are no longer out of scope.** the maintainer put them on the board on
2026-08-25:

- The unported repositories — **Task 09**, and there are far more than 39.
- 325 unidentified asset families, 24 unknown ragged indices, ~~`scenes.mbs`~~
  (done, 318 files named) and the three suspected fork off-by-ones (deferred by
  the maintainer, still open) — **Task 10**.

## Found on patch day -- both fixed by Task 45

Task 43 turned these up and left them, because a patch day that also changes the
code cannot say which of the two moved a number. Both are fixed on `main`.

**Bare `logic` did not honour Rule 4.** `bundle_for` skipped its own resolver
when no label was given, so the newest capture was never asked for and
`cli/logic.py` fell back to the bundle's short hash -- then hunted
`generated/sections/<hash>`. It now says *"no --version given; using the newest
capture: 1.20c"* like the other five. **`extract` shares `bundle_for` and gets
the same fix**, which is what the question about it was: it wants the newest
capture for the same reason, and nothing in it wanted the installed build by
default. Its error message went too -- it suggested `extract --version <hash>`,
which would have created the directory under a hash and made the mess permanent.
See decision 191.

**`sections-diff` named a build the caller did not type.** Fixed by giving
`diff_manifests` the labels, like the other three. **The interesting half was
the manifest and it is reported now**: a manifest recording a version that is
not the label it lives under says so on the report, because
`generated/sections/1.20a/_manifest.json` records itself as `25daf0ee63c5` and
nothing else would have told anybody. See decision 190.

## Questions outstanding

**None blocking.** The nine questions that blocked Tasks 01 and 05 were put to the maintainer
on 2026-08-24 and all nine were answered, along with a tenth that surfaced while
checking them, and six more during Task 01's implementation. They are recorded
with their reasoning as decisions 25–37 and 50 in `context/decisions_log.md` and
the briefs have been rewritten to match. Do not reopen them; a worker that wants
to is misreading the brief.


### Raised 2026-09-07, by Task 114 — not blocking

- **Two members of the question tool are read by nothing.**
  `question_renderers._section_block` renders a block that
  `unnamed_column_question` builds inline instead, and `question_finders.ROOT`
  is `paths.REPO_ROOT` under another name that no sweep consults. Both predate
  the split; cutting the file into three is what made them visible. Left in
  place so the split's byte-identical check could only ever answer one question.
  `tasks/two-members-of-the-question-tool-are-read-by-nothing.md`.
- **The logic state note counts a corpus two hundred rules ago.**
  `context/state/logic.md` gives residue per category against 1,070 rules and
  the corpus is 1,578. Six of the seven figures have moved, and the one that
  matters is `engine-cast`: the note says 136 and the category has been closed
  since, with a test asserting it covers nothing.
  `tasks/the-logic-state-note-counts-a-corpus-that-has-grown.md`.

### Raised 2026-09-07, by Task 113 — not blocking

- **The wiki-only override files are in two folders.** `overrides/` gained
  `wiki/` for `number_templates.toml`, whose claim is about the wiki rather than
  about the game. Three files already making that claim — `wiki_pages.toml`,
  `wiki_prose.toml`, `wiki_bonus_tabs.toml` — are still in `tables/`, and two of
  them are the subject of work this task did not touch, so moving them here
  would have been a merge conflict for no gain. Either the three move or
  `wiki/` goes; it is one edit in `FOLDER_OF` each way.
  `tasks/the-wiki-only-overrides-are-in-two-folders.md`.
- **The developer question list is one file of 1,643 lines**, against a cap of
  400. It was 1,505 before this task added 138, and it is still the natural home
  for the next kind of question. It has a clean split — the finders, the
  renderers, and `main` as the order of the sections — and the vocabulary check
  that refuses the whole document sits 1,400 lines from most of what it guards.
  `tasks/the-questions-tool-is-sixteen-hundred-lines.md`.

### Raised 2026-09-07, by Task 99 — not blocking

- **Two runs still do one capture's work twice.** The entry is safe now: each
  run builds beside it and the last to finish renames its own directory into
  place. The work is not — a terminal `changelog` and the app still both spend
  ~200 s and 124 MB on the same archived bundle, and the loser's build is then
  removed. By the time the second finishes, the first run's entry is in place,
  complete, and stamped at the counters the second would have written; nothing
  looks. `tasks/two-runs-still-do-one-captures-work-twice.md`.
- **A manifest records the path it was read from.** Re-deriving one bundle in two
  checkouts gives two `manifest.json`, differing only in `source`, which is the
  absolute path of the archived bundle. The other three artefacts are
  byte-identical. Nothing compares the field, so nothing has broken; it is the
  one thing derivation is not a pure function of.
  `tasks/a-manifest-records-the-path-it-was-read-from.md`.

### Raised 2026-09-06, by Task 91 — not blocking

- **A half-extracted build reads as present.** `conftest.extracted` and
  `test_export._archived_labels` both decide "on disk" with `is_dir()`, so a
  `sections/<label>/` holding 2 of its 320 files satisfies them and the suite
  goes red with `SectionNotFound` — a message about the game's sections, for a
  fault in the checkout. `extract` writes those files one at a time, so an
  interrupted run leaves exactly that shape. The manifest is already there to
  check against. `tasks/a-half-extracted-build-reads-as-present.md`.

### Raised 2026-09-06, by Task 88 — not blocking

- **One rule of 1,497 is not reproducible.** Three re-derivations of 1.20d by
  one unchanged code gave two different `rules.json`, and the odd one out is
  byte-for-byte what the main checkout's own cache entry holds.
  `DungAction.SwitchActivated` swaps which value two equal-length hoisted
  temporaries take. A changelog counts differences in that stored text, so this
  is a rule a comparison can report as changed when the game did not change it —
  the distortion re-derivation removes, arriving from inside it. Written up at
  `tasks/one-rule-in-1497-is-not-reproducible.md`, with the first thing to try.
- **A terminal run and the app can build one cache entry at once.** The
  one-run-at-a-time lock is the app's; a `changelog` typed in a terminal does not
  take it and is invisible to it. Seen happening. Nothing detects the entry that
  results, because it has four artefacts and a stamp with the right counters.
  `tasks/two-runs-can-build-one-cache-entry-at-once.md`.
- **1.21's label row is not committed**, so no fresh checkout or worktree can
  name that capture — the build resolves as `47a60ba994e6`. The capture, its
  bundle and its pak are all committed; one line of `versions.toml` is not.
  `tasks/1-21s-label-is-not-committed.md`.
- **The 755.1 MB of superseded cache entries stay**, on the maintainer's call of
  2026-09-06. `archive rederived --prune` removes them whenever it is wanted;
  nothing accumulates further, because a rebuild now clears what it replaces.

### Raised 2026-09-01, by Task 70 — not blocking, not acted on

- **The wiki writes `|notes=` and leaves it blank; we write no parameter at
  all.** Of the pages read, **1,674 of 1,755 item pages, 109 of 138 monsters and
  33 of 112 NPCs carry the parameter with nothing in it**, and only 30, 13 and 7
  have no parameter at all. `template.py`'s rule is that a falsy value is not
  written, and its own docstring says an empty parameter and an absent one
  render differently on the wiki — so on roughly 1,780 pages the page we would
  upload differs from the page that is there by exactly that line. Not changed
  here: reversing `template.py`'s rule for one field is 66's uploader's
  decision, not the prose scrape's, and doing it needs a three-state value —
  *no parameter*, *blank*, *a paragraph* — where `prose.py` has two.
  `wiki_prose.toml` **records the distinction already**, so whoever takes it on
  does not have to read the wiki again.
- **Five quest rows in `wiki_pages.toml` name a quest neither the game nor the
  wiki has any more** — Constructor Crow's `Restoring Power to Another Portal`,
  Dog Bone's `Bow Wow Going Dow..n!`, Gobo's `ntense Pet Fighting` (itself a
  letter short), Scripticus's `The Unoccupied Picnic` and Secretkeeper's `The
  Few, The Proud`. Left as they are: there is nothing to check a repair
  against, and guessing the letter is what the file's own header forbids.
- **48 of the monster pages we write have an item's infobox on the wiki**, and
  33 more have `{{SkillNode}}`. A monster and an item sharing a display name
  share a page title, so `EnemyRepo`'s page would be written over an item's.
  The prose read only reports it; which page wins is the uploader's problem.

### Raised 2026-09-01, by Task 57 — not blocking, not acted on

- **`/review` raises rather than answering when a captured build has no
  extracted sections.** It needs the archived bundle *and*
  `generated/sections/<label>/`, and `generated/` is regenerable, so clearing
  it turns the page into a traceback in the terminal instead of a 404 naming
  `extract`. The message it raises is already the right one — it names the
  command and the label — so this is a matter of catching `FileNotFoundError`
  in `do_GET` beside the three it already catches. Left alone because
  `do_GET`'s docstring makes that list deliberate: *"a local read-only app
  hiding its own bugs behind a 404 helps nobody"*, and deciding which
  `FileNotFoundError` is a missing input and which is a bug is a judgement,
  not a line. Documented as it stands in `docs/app.md`.
- **`overrides/README.md`'s entry counts were not re-measured.** Its
  `WRITTEN BY CODE` table was corrected (three → 69 of 93); the folder table
  above it still claims 480, 624, 138, 44 and 53 entries, and nothing checked
  those. They may be right.

### Raised 2026-09-01, by Task 62 -- not blocking, not acted on

- **`MapSceneRepo` publishes `mainNpc: "Z"` on 159 rows**, which is the game's
  own map padding rather than an NPC. `MapNameRepo` recognises `Z` as padding
  and drops those rows; `MapSceneRepo._one` only treats `_` as blank, so the
  padding survives into the export. Harmless where the row is read by index --
  the padded slots have no map either -- but a reader joining the two tables
  meets 159 rows naming an NPC that is not one. Not touched: it is Task 60's
  file and no placement in Task 62 comes from those rows.
- **`overrides/tables/npc_heads.toml` is the only record of the wiki scrape and
  nothing checks it against the game any more.** The join Task 62 built is now
  in a position to: 5 declared locations disagree with the map the NPC stands
  in and are the developer's own, but a sixth kind of disagreement -- a
  declaration that is simply stale -- would look identical and nothing
  distinguishes them. Left alone deliberately; deciding would need the wiki,
  and decision 3 dropped wiki-reading repositories.
- **Whether the 17 NPCs placed only by `MapMainNPC` should also get art.** Task
  60 wrote 121 NPC GIFs from the resource table, and these 17 -- every Soul, and
  the World 7 aQua NPCs -- are drawn by something other than an `NPCs` actor on
  a map. Not investigated; noted because it is the same question one hop further
  on.

### Answered 2026-08-30, during Task 50

Four put to the maintainer with every option shown as real rows from the corpus;
the reasoning is in `context/decisions/identification.md`. Do not reopen them.

- **The confidence function is four bands and a floor**, and the fifth band the
  question offered was taken: a row with real evidence and no readable name is
  `proposed` at **0.2 with `name` absent**, not `unreachable`. 1,675 rows are in
  it -- somewhere to start rather than something to accept.
- **The review queue orders by `(corpus reads + 1) x (1 - confidence)`.** The
  plus one is the fix for a measured degeneracy: 98 of 191 proposals are read by
  the corpus zero times, and the bare product buries them at score nought.
- **`port_map.toml` stays in `names/`**, with the folder's line reworded to "this
  thing is identified as X" rather than "this thing the game ships".
- **`unreachable` and machine-`proposed` rows are derived every run**, never
  written into the hand store. 21 of the 22 save-index files are written by no
  code path at all.

**Left for the cleanup task, on the maintainer's call:** `overrides/archive/`
collides with the root `archive/`, which is 2.9 GB and the one directory with no
second copy. `builds/` reads as builds of the package, so `idleon_builds/` was
the maintainer's suggestion. **Both names are the cleanup task's to settle** --
this one and the root directory -- rather than half of the rename landing here.

### Answered 2026-08-29, during Task 40

Fifteen put to the maintainer across four rounds, all answered; the reasoning is
decisions 169-183 in `context/decisions/app.md`. Do not reopen them. The three
worth knowing about from outside the task:

- **The machinery folder is `core/`**, chosen over `internal`, `engine`, `lib`
  and `pipeline` with real import lines shown side by side. `internal` cost
  twice as many wrapped lines and marks a boundary this codebase does not have.
- **`docs/` is the manual and `idleonwikibot/reports/` is what the tools write.**
  The maintainer overrode a proposed `docs/internal/`, and was right: a folder
  called `reports/` cannot be mistaken for hand-maintained source, which was the
  whole of the objection.
- **`archive capture` keeps two names** -- `--version` for the capture and
  `--from` for the extracted directory -- because it genuinely needs both, and
  it **refuses to auto-letter** where `update` does it silently.

**One thing left open on purpose.** `docs/architecture.md` is 556 lines written
before this layout and was updated only where it named a path that moved. It is
the largest hand-written document in the tree and nobody has re-read it whole
against what the code now does. That is a task, not a gap in this one.

### Answered 2026-08-27, during Task 22

Four put to the maintainer, all answered; the reasoning is decisions 162-167.
**No new question goes to the developer:** every one this task raised was
settled by the game's own data or by the maintainer.

| Question | Answer |
| --- | --- |
| A monster with `MovingFrame == 0` has no idle -- write the walk under the idle's name, as the tool this replaces does? | **No.** Walking only, no `Idle` file. 617 animations become 610 |
| Should a new row show every field, or only the ones with a value? | **Only the ones with a value.** `AssetRepo` brings 319 new rows of eleven fields to one page |
| How does a row learn which field names it? | **`Meta.title` on the model**, applying wherever declared. Deriving it from `name` would head 13,059 asset rows with a file stem |
| What length should a rule line be wrapped at? | **None.** *One read of the game's data or the player's save per line* -- content, not length |

### Answered 2026-08-27, during Task 24

Four put to the maintainer, all answered; the reasoning is in
`context/decisions/identification.md` under "Task 24's decisions".

| Question | Answer |
| --- | --- |
| Add `tree-sitter-typescript` to harvest `idleon-efficiency`? 759 of its 774 files fail under our JavaScript grammar | **No -- harvest by hand.** No new dependency; 135 entries transcribed with file and line |
| Where does the save-key map (`OptLacc` -> `OptionsListAccount`) live? | **A new extracted section, `_savekeys.json`**, so a key renamed in a patch shows up in the patch report |
| Proposal-side only, or annotate the logic too? | **Annotate too.** Built, and inert until a name is confirmed, so no formula moved in that commit |
| Twenty a round, per decision 75? | **No cap this round.** 595 proposals, grouped by evidence kind rather than listed flat |

**Now open, and it is a review rather than a question.** 595 save-slot proposals
in `reports/save-slots.md` and 135 transcribed names in
`overrides/names/save_indexes/`, none confirmed. Setting `verdict = "confirmed"` on
an entry is what puts the name into the deciphered logic. 15 of the
transcriptions name something the write-inference does not, and those are listed
for a person rather than resolved.

### Answered 2026-08-26, during Task 11

Five put to the maintainer, all answered; the reasoning is in
`context/decisions/logic.md` under "Task 11's decisions, awaiting numbers".

| Question | Answer |
| --- | --- |
| How should the DNSM memoisation guard read? | `cache.DNSM.X is not set` / `is set` |
| Which prefix should DNSM carry? | **`cache.`** — unprefixed it reads like a shipped table, `save.` claims it is the player's progress |
| Widen `!= 0`, bare `"" + x`, `elif` with a trailing `else`? | **All three** — each is the same proof as the form already asked for |
| What shape is a proposed input name? | **Suggest a name, state the container**, maintainer edits |
| Does phase 3 build the applier too? | **Proposal side only** — renaming inputs moves the diff baseline and wants its own measured change |

**Still open, and not this task's to close.** Which of the other 120
`save.<container>` names are caches rather than save state. DNSM and
`DummyNumbersStatManager` are now recorded as settled in
`overrides/names/save_containers.toml`, which is what dropped them off the generated
question list; the remaining 52 are still there.

### Answered 2026-08-26

Eleven questions closed in one sitting; decisions 90–94 carry the reasoning.

| Question | Answer |
| --- | --- |
| Capture semantics: at-the-time or normalised? | **At-the-time**, re-derived on request (90) |
| Re-derive automatically on a mismatch? | **Explicit**, never automatic (90) |
| Re-derive 1.19? | **Done by hand** the same day; only `data.json` could be brought forward (90) |
| Archive 1.20's inputs? | **Done**, and every capture archives its inputs from now on (90) |
| Asset content hash: packed, image, or both? | **Both** (91) |
| Where does the blob cache live? | **Anywhere** — it is a cache. Plus a human-readable image export, gitignored (92) |
| Does `update` still write `exported/`? | **Yes**, unchanged |
| Hashless legacy captures in the version table? | **Omitted** (93) |
| The 20 asset-family proposals | **Use them.** Only one was actually a proposal — see below |
| The three off-by-ones | **Deferred**, deliberately |
| Where does `archive/` get backed up? | The maintainer is handling it off-machine |
| Should `index.json` record which code version produced a capture? | **Yes, as a format version** — not a commit hash (96) |

**The round-1 asset-family report oversold itself.** It offered *"the 20
best-evidenced"* families; measured, **19 of the 20 carry `repo = "?"` and
`evidence = "?"`** — they are questions, not proposals. Exactly one, `Titan`,
proposed a binding, and it is now confirmed (23 families, up from 22). Task 10's
next round must be judged on **answers produced, not rows printed**, and the
generator should say how many of each it found rather than counting both as
proposals.

Still open, and none of them blocking.

- ~~**Should `index.json` record which code version produced a capture?**~~
  **Resolved 2026-08-26**, and better than proposed. Not a commit hash, which says
  the code differed without saying whether it differed in a way that matters — a
  **format version** (decision 96), bumped only when the shape of the exported
  data changes. **Built and shipped 2026-08-26 by Task 16.** Every capture is
  stamped, and a comparison across two different stamps warns in its header and
  points at `--rederive`.

- **Four of Task 07's decisions have no number yet.** Answered 2026-08-26 with
  full reasoning in "Task 07 is done" above and in `tasks/done/07-local-app.md`;
  not filed in `decisions/app.md` because another worker (Task 09) was live in
  the tree at the same time, and `decisions_log.md`'s own instruction for that
  case is to report rather than claim a number.
- ~~**Tasks 06, 09 and 10 are uncommitted.**~~ **Resolved.** `git log` now shows
  one commit per task (06, 09, 10, plus documentation-only commits), HEAD is
  `8dffdcc`, and `git status` is clean apart from a task actively in flight.
  Verified 2026-08-25 while closing out Task 04.
- **Why is the archive local?** Decision 50 records what the maintainer chose on 2026-08-24
  and what it costs, but not the reason, and the reasoning is the half of a
  decision that stops it being reopened. One line from the maintainer completes it.
- **Where does `archive/` get backed up?** It is now the only thing in the
  project with no second copy anywhere. `sections/` and `exported/` are
  gitignored too but rebuild from the installed game with two commands; a
  capture rebuilds from nothing, and 38.6 MiB of it is art a later patch can
  redraw out of existence.
- **Pushing anywhere** is still a question, and a sharper one than it was: with
  the archive local, a remote protects the code, which can be rebuilt, and not
  the captures, which cannot. `git init` is done — one commit on `main`, no
  remote, nothing pushed.
- **Back-filling the 93 historical bundles** in `codefiles/`, back to May 2021.
  Possible, never cheaper than now, and its own task (decision 37).
- **`tests/test_residue.py`'s two corpus regressions are red at HEAD**, and they
  belong to the logic pipeline, not to Task 09. Found 2026-08-26 while verifying
  the item batch. The fixture computes the corpus live through
  `logic.rules.rules_of(Decipherer("1.19"))`, and that now returns **1,070
  rules where the test asserts 997**, with residue at **276** against a band of
  255-275. `sections/1.19/` is untouched and `exported/1.19/logic/_rules.json`
  on disk still holds 997, so the change is in the code: `logic/rules.py` and
  `logic/markdown.py` are Task 07's, committed in `40a6e1f`, and Task 09
  modified nothing under `logic/`. Either 1,070 is right and the two numbers
  need re-baselining with the reason recorded, or `rules_of` is now returning
  something it should not -- and which it is, is a question for whoever owns
  the rewriter, because the comment on that test says the number is meant to be
  looked at rather than silently moved.
- ~~**The exported JSON has moved under Task 09's item batch.**~~ **Closed
  2026-08-26.** 1.19's `data.json` was re-derived by hand the same day
  (61 repositories/23,998 rows → 68/27,204) and Task 16 folded that record from
  `archive/1.19/PROVENANCE.md` into `index.json`, where every reader looks. The
  general case now has machinery: `changelog --rederive`.

- **The format version does not catch an overrides edit, and one is already
  pending.** Found by Task 16 while re-deriving 1.20 from its archived inputs and
  comparing against its own at-capture artefacts, with the game held constant:
  `rules.json` was byte-identical, `manifest.json` differed only in provenance
  strings, `assets.json` only by the new `imageHash` key — and `data.json`
  differed in **`Misc/AssetRepo` alone, 35 rows, no field added or removed.**
  Those 35 are every `Titan*` asset gaining a `displayName`, because Task 10
  confirmed the `Titan` family binding *after* 1.20 was captured.

  So the next 1.20 → 1.21 report will show 35 assets gaining names as though the
  game named them, and **the format-version warning will not fire**, because no
  model's shape changed. `--rederive` fixes it. Whether an overrides edit should
  also bump a counter is the maintainer's call: it would fire far more often and
  most of those firings would be about nothing, which is the argument that killed
  the commit-hash proposal in the first place.
- **`repos/overrides.py` is not repository code** and now has to be imported
  from `models/`. `models/item/specific/tables.py` is the single seam holding
  that import so the move is one line when Task 08 gets to it; nothing else
  under `models/` imports from `repos/`.
- **A subclass of a positional model inherits no `column()` bindings.**
  `Model.__pydantic_init_subclass__` pops each marker off the shared
  `FieldInfo`, so the parent consumes them. Nothing in the tree relies on it, so
  it is recorded rather than fixed.
- ~~**Task 05: anything beyond the changelog** — browsing assets, searching
  rules? Ask before adding.~~ **Resolved by Task 07.** Rule and data browsers,
  both searchable; no asset browser (decision 43).
- **The three off-by-ones are deferred, not answered.** the maintainer on 2026-08-25: "leave
  them for now, lets come back to it". `Spelunky[34] = SmokeMeat_Multi`,
  `Spelunky[37] = CharismaBonus`, `HolesInfo[52] = MeasurementBonusTOTAL` keep
  their bindings meanwhile. One conversation, not a task.
- **The first round of twenty asset-family proposals is waiting for review** in
  `reports/asset-families.md`, under "This round". Only 53 of the 325 have evidence
  beyond their size, so this loop runs out of proposals after about three rounds
  and the remaining 272 need a different kind of evidence entirely.
- **Where should the 3.0 fork live?** Decision 53 makes
  `IdleonWork/IdleonWikiBot3.0-master` the port source and
  the denominator of the coverage number, and `Downloads/` is not a place things
  are kept. If it is cleared, `tools/port_coverage` cannot run and the only record
  of what is left to port is the last rendered `reports/still-to-port.md`. Moving it
  beside `IdleonWikiBot3.0` would settle it. Related: the local 3.0 tree is 45
  repositories behind the fork — is it still wanted for anything besides
  `NpcHead`'s three fields?
- **`NpcHeadRepo`'s random MMM / starsign assignment** (Task 09, not blocking
  until the NPC batch). Decision 4 says "seeded from the NPC's name so it is
  stable". Measured, 3.0 does **not** do that: `doMMM` and `doStarsign` call
  `random.choice` on an unseeded global, once, for NPCs that have no wiki page —
  everyone else's values are read back off the wiki template. So they were rolled
  once and never reproducibly.

  What makes this answerable rather than lost: the rolled values **survive** in
  `IdleonWikiBot3.0/exported/repo/Npc/NpcHeadRepo.json` — 95 NPCs, 94 with a
  maiden name and star sign, 95 with a birth weight. So the choice is (a) lift
  that table into `overrides/` and keep the exact joke, or (b) seed a fresh stable
  assignment from the NPC's name as decision 4 describes, which changes every
  value the wiki currently shows. Not a question about a PRNG.
- **The `format_version` on a capture is stale, so decision 96's warning never
  fires** (a `store` question, found by Task 19). The archived 1.20 capture holds
  68 repositories and 1.20a holds 78, and the asset model gained a `frames`
  field between them -- yet both record `format 0`, so `Changelog.format_warning`
  says nothing and 17,405 asset rows report themselves changed. The mechanism is
  right and the number was not bumped when the enemy group and Task 18 landed.
  The changelog now *counts and names* those rows (decision 147), which makes the
  report honest but does not fix the version.

- **Re-capture 1.19 after Task 06** (a `store` action, not a question). Task 06
  regenerated `exported/1.19/logic/` in the simplified form, but the archive's
  copy of 1.19 -- which the changelog reads -- is still the old-format one from
  Task 01. The next `update` compares the new build against that last capture, so
  re-capturing 1.19 from the regenerated export spares that one comparison its
  260 structural false-changes. Only 1.19 can be re-captured; the other bundles
  are gone. Detail in decision 52.

  **Task 10 adds a second reason and a reason to wait.** The archived 1.19
  manifest has 307 sections and no `_scenes`, and its `data.json` has the old
  4,580-named `AssetRepo` rather than 4,898 — so the next `changelog` would
  report `_scenes` as a new section and 318 assets as newly named, both of which
  are this repository changing rather than the game. Task 10 deliberately did
  **not** re-capture: Task 09 is adding repositories to the export right now, and
  a capture taken mid-port would bake a half-ported `data.json` into the one
  artefact that cannot be regenerated. Re-capture once 09 has landed, not before.

  **That wait is over, for now.** Task 09's first pass added no repositories — it
  delivered the triage and the tracker and stopped for sign-off, and the export is
  still 61 repositories with the same 12 problems. So the re-capture is unblocked
  *until the first porting batch starts*, and is best done before it rather than
  during it.

### What was decided

| # | Question | Answer |
| --- | --- | --- |
| 1 | Archive in git, or local? | ~~`git init`, commit raw JSON~~ → **local**. `git init` stands; the archive is gitignored (decision 50, superseding 25/34/35) |
| 2 | Full export or digest? | Full keyed export |
| 3 | Labelling | Manual `--label`, `sha256` is identity, buildid recorded |
| 4 | Retention | All versions |
| 5 | Markdown changelog? | Yes, `docs/changelog/<label>.md` |
| 6 | GUI wanted? | No — an HTML changelog in a browser |
| 7 | Toolkit | None. `jinja2`, already a dependency |
| 8 | Read-only or trigger? | Read-only |
| 9 | Redrawn art side by side? | Yes |

Question 10 is the one the briefs did not anticipate. The proposed scheme —
archive the images that changed in this capture — yields the *after* image only,
because those bytes come from the current pak while the *before* belongs to a pak
Steam has overwritten. It would have looked like a comparison without being one.

## How a brief is written — decision 107

**A brief is a spec, not a record.** It says what to build, what is already
decided, and what "done" means. Everything else is requested, not assumed.

Target **under 1,200 tokens**. Past that, something in it belongs somewhere else.

### The four parts, and nothing else

1. **What and why** — a paragraph. The finding that motivated it belongs in
   `context/state/findings.md`, not here.
2. **What to build** — the spec, with the measurements that are the verification
   target. Exact numbers stay; they are what the worker checks itself against.
3. **Already decided** — decision *numbers*, not restated reasoning.
   `Decisions 60-64 settle the forks; do not reopen them.` One line.
4. **Acceptance** — testable statements.

Then a short **"if you need more"** index: where the detail lives, so the worker
fetches what it hits rather than reading what it might.

### What stops going in

| Out | Where it goes |
| --- | --- |
| Reasoning behind a settled decision | `context/decisions/<subject>.md`, which the worker already reads |
| The rejected alternatives and why | Same. A brief says which route won |
| "What was built" / "Done, measured" reports | The commit message, and `context/state/` |
| Answered open-question tables | The decision that answered them |
| Out-of-scope inventories | One line naming them, not a table row each |
| Quotes framing a request | The instruction itself, in one line |

**The duplication this fixes is mine.** Decision 102's rejected-routes table was
written into both the decision and Task 08's brief, in the same sitting. The
worker reads both. That is the same mistake as the dispatch prompt restating
`standards/coding_style.md`, one layer up.

### What must not be cut

- **Exact measurements the worker verifies against.** 195 sites, 264 rules, 96
  references -- these are acceptance criteria wearing plain clothes.
- **Named traps.** "This probe also matches `* 1.5`, so the real count is lower."
  A trap costs two lines and saves a wrong result.
- **The firewall between provable and inferred**, wherever a task has both.

A brief that has been compressed until a worker has to guess has not been
compressed, it has been damaged.

### A worker may write one, unnumbered

The template's step 7 lets a task write a brief for residue it found and cannot
do. It carries the same four parts and the same bar as any other, plus two rules
the architect enforces on merge:

- **No number.** The file is `<slug>.md` and the architect numbers and renames
  it. Decision 95's hazard is the reason -- a live worker cannot know what is
  free, and 46 was claimed twice. **Task 60 numbered its own 61 and got away with
  it**, which is the near-miss rather than the precedent.
- **A measurement, not a hunch.** 60's residue brief carried 551 of 691 and
  63 of 63; that is why it was worth keeping. The architect declines one that
  cannot show its numbers, and the finding goes in `context/state/` instead.

### Done briefs move to `.claude/tasks/done/`

Measured 2026-08-26: **88,066 of 140,116 characters** of brief -- 63% -- belong
to tasks no worker will read again. Compressing those saves nothing at runtime.
Moving them out of the working set costs one `git mv` and makes the live set
visible. Absorbed briefs (02, 12, 17) stay: they are still read, by the tasks
that absorbed them.

---

## How a decision is written — decision 108

Measured 2026-08-26: decisions 1-24 average **188 characters**; 85-102 average
**1,301**. A monotonic 7x slide, so this is drift, not one bad batch, and the
recent end of it is the architect's own writing.

Decisions are **58% of a worker's context** -- 29,852 of Task 11's 51,501
context characters. They are the largest single cost in the read-in.

### A decision has a lifecycle

**Open**: it carries the reasoning *and* the build instructions, because a worker
is about to act on it.

**Landed**: the build instructions *are the code now*. They stay in the file
anyway, read by every worker forever. That is where nearly all the excess is.

So a landed decision keeps three things and drops the rest:

| Keep | Drop |
| --- | --- |
| The rule, stated once, in bold | Implementation directions -- the code holds them |
| Why, including the measurement that proved it | The rejected alternatives, restated |
| Any limit that still binds | The quote that prompted it, once the rule says the same thing |
| | "This folds into Task N", once N has landed |
| | Consequences already stated by the rule |

**Superseded decisions collapse to one line** pointing at the successor. Decision
86 still says `blobs/` is freely deletable; decision 98 overturned that after
measuring 76 blobs that exist nowhere else. Both sit in the file at full length,
and a worker reads the wrong one first.

### The line that does not move

**The reasoning stays.** It is what stops a question being reopened, and it is
the half of a decision that earns its place. Compression here means cutting what
the code, the commit or a later decision already holds -- never the why.

A decision compressed until a worker cannot tell why it was made will be
reopened, and the second answer will disagree with the first.

### Target

Landed decisions back toward the 1-24 norm: **one tight paragraph, 300-500
characters.** Open ones stay long for as long as they are open.

Projected: ~60,000 characters of decisions -> ~25,000, and a Task 11-shaped
read-in from ~18,500 tokens to roughly 9,000.

### Where a worker's context actually goes

Measured 2026-08-26, after tasks were reported reaching 100k:

| | ~Tokens |
| --- | ---: |
| Documentation read-in (standards, decisions, state, brief) | 16,300 |
| Task 11's source and tests, if opened whole | **32,600** |
| The whole codebase | 293,000 |
| `tests/` alone | 64,000 (22%) |
| `logic/rewrite.py`, one Read | 10,468 |

**Docs were 16% of the problem and had been getting all of the attention.** The
lever is how workers read source, not how short the briefs are -- hence decision
110 and the "read narrowly" paragraph in step 1, which costs ~110 tokens of
prompt against tens of thousands of reading.

Second lever: **the briefs name spans, not files.** A filename is an invitation
to open 10,000 tokens; `simplify.py:120-260` is an instruction.

Third: **oversized modules are a context cost, not just a style one.** Task 08
capped `cli/` (decision 105) but `logic/rewrite.py` is 947 lines in one class of
54 methods, and Task 11 has to work inside it -- so splitting it is that task's
phase 0.

## Standardised sub-agent prompt template

**Prompts are written to files, not composed at dispatch time.** Every task has
`prompts/<NN>-<slug>.md`, linked from the Prompt column above. Each of those files
opens with dispatch metadata — the brief it belongs to, the model, the effort, the
blocking status, and *why* that model and that effort — and then carries the
filled template in a single fenced block to be pasted verbatim.

The reasoning is the point, the same way it is in `context/decisions_log.md`. A
model choice with no argument behind it gets second-guessed at every dispatch, and
"Opus because it feels big" is how an L lands on a task that was mechanical. State
what makes the task hard, or state that nothing does.

Keep a prompt file in step with its brief. If a brief changes materially, the
prompt file's status and reasoning are part of that change, not a follow-up.

Effort is the board's scale: S under an hour, M a session, L more than one session.

To fill the template by hand, fill the two bracketed fields — task number and
title, and task file. Do not remove any step.

**Compacted 2026-08-26, decision 94.** 1,470 -> 931 tokens per prompt. The prompt is pasted into every worker, so its size
is a per-spawn cost, which is exactly what decision 94 is about.

What was cut, and why it was safe:

| Cut | Because |
| --- | --- |
| Six coding-standard bullets in step 4 | Verbatim duplication. *Fail loudly and fast*, *never emit a plausible-looking value*, *reads as one voice*, *comments explain why this and not the obvious alternative*, *no new dependencies without asking* are all in `standards/coding_style.md`, which is line 1 of every reading list. |
| Three war stories told in full | Replaced by the decision number that holds them -- 89, 96, and "number 46 was claimed twice". The worker reads those files. |
| Step 1's paragraph on why the list is short | Two lines. |

**What was deliberately kept.** *"Measure before you believe anything. Plausible
assumptions about this game's data have been wrong repeatedly, and confidently."*
That one is not duplication -- it is the sentence that changes what a worker
does first, and it has paid for itself more than once.

**Do not re-expand this by adding rules that already live in `standards/`.** The
prompt says what to do and in what order; the standards say how to write code.
A rule that appears in both gets read twice and obeyed once.

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: <NN> — <title>
BRIEF: .claude/tasks/<NN>-<slug>.md

1. READ, then the source files your brief names.

   - That list is complete. `decisions_log.md` and `current_state.md` are indexes.
   - Measure before you believe anything. Plausible assumptions about this game's
     data have been wrong repeatedly, and confidently.
   - Read narrowly: `grep -n` to locate, `sed -n` for the span. Whole files only
     when you will rewrite them; `grep "def test_"` beats reading test bodies.
     The source is ~293,000 tokens and will not fit.

2. ASK BEFORE WRITING CODE.
   - The maintainer guides architecture and expects a question round first.
   - Ask your brief's open questions, plus anything it did not anticipate.
   - **Show every option; do not describe it.** A question is one real input and
     what each option would produce from it, side by side. Take the input from
     the actual corpus, never an invented one -- a made-up example hides exactly
     the awkward cases the question is about.
   - **Say which you would choose and why**, then let it be overruled. A bare
     menu makes the reader do the work twice: infer what each option means, then
     decide.
   - A question that cannot be shown that way is usually two questions, or one
     you have not finished thinking about. Split it or answer it yourself.
   - Never default past a decision that is theirs. Nothing open? Say so, carry on.

3. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/<subject>.md`, **with the reasoning**;
     that is what stops a question being reopened. Amend your brief to match.
   - Another worker live? Report decisions, do not number them -- 46 was claimed
     twice.
   - What the game's data cannot settle -> `reports/questions-for-the-developer.md`.

4. WAIT YOUR TURN, OR TAKE A WORKTREE (decision 190).

   **If your brief says you may have a worktree**, take one and skip the wait:
         git worktree add -b task-<NN>-<slug> ../wt-<NN> HEAD
         cd ../wt-<NN>
   It checks out its own `archive/`, `exported/latest/`, package and `.claude` in
   about 11 seconds. **Never link anything into or out of it** -- that, not the
   tool, is what destroyed the archive once. **Never remove it**, and never use
   `--force` on one: you commit and stop, and the architect sweeps it.

   **Otherwise wait**, because there is one shared tree: `git switch` carries a
   live task's files across, and five tasks lost their branch that way. Clear
   only when both print nothing:
         git status --porcelain
         git branch --list 'task-*' --no-merged main
   - Busy means **queued, not blocked**. Say what you wait for, then re-check on
     waking -- several may be queued and one wins:
         while [ -n "$(git status --porcelain)$(git branch --list 'task-*' --no-merged main)" ]; do sleep 60; done
   - Branch (safe to re-run; also recovers a lost branch). Never `git switch main`
     holding uncommitted work:
         git switch -c task-<NN>-<short-slug> 2>/dev/null || git switch task-<NN>-<short-slug>

5. EXECUTE, to the standards you read in step 1.
   - A behaviour-preserving move stays behaviour-preserving. A test that must
     change, changes deliberately, and you say what the new expectation is.
   - **Commit to your branch as you go**, whenever a piece is green -- do not
     save it all for step 8. Uncommitted work is the only kind that can be lost,
     and a branch switch carries it somewhere you did not mean. One task nearly
     lost its last increment this way: it stashed instead, then merged and
     released without it.
   - **Files in the tree that are not yours: leave them exactly alone.** Do not
     commit, stash, `git clean`, or move them. Say in your report that they were
     there. The task that stashed a stray file also swept its own work in and
     did not notice.

6. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **A test or a declaration your change breaks is yours to update.** A
     rename, a moved repository or a changed field leaves entries elsewhere
     disagreeing with it -- `overrides/names/export_differences.toml` most
     often. Finishing with `main` red for somebody else is not finishing, and
     nobody else can write the reason: only you know whether ours is now right.
   - **Step 6 is the gate and the only place the whole suite is wanted.** Bare
     `pytest` runs every test across every core in about a minute; nothing is
     deselected by default, so the command you forget to type is the one that
     checks everything.
   - **While you iterate, run one of these instead** -- not the full suite:
         pytest tests/test_<what you touched>.py -n0    one file, in this process
         pytest -m "not archive and not slow"           2,108 of 2,182, ~15 seconds
     `tests/` is named after what it covers, so "the tests for what you touched"
     is a filename. `-n0` turns the workers off: they cost ~3s to start, which is
     more than a single file takes to run.
   - **`archive` marks the checks whose cost grows with the archive** rather than
     with the code -- every capture's export, every capture's sprite sheets. Their
     occasion is a capture being taken, and the default run covers it: the marker
     only ever subtracts, and only when you ask it to.
   - Touching extraction or export? Run the real pipeline and report its row and
     problem counts.

7. UPDATE `.claude/MASTER_STATE.md` -- your task's row, any new questions.
   - Measurements go to `.claude/context/state/<subject>.md`.
   - **Found something real and out of scope? Write it a brief.** Not a note in
     your report -- a brief, to the standard in "How a brief is written", in
     `.claude/tasks/<slug>.md` with **no number**. The architect numbers it on
     merge, because another worker may be live and 46 was claimed twice.
     - **The bar is a measurement in hand.** Task 60 found that the two readers
       of `resources.mbs` disagree -- 551 of 691 names agreeing, **63 of 63
       sprites differing** -- and wrote that up rather than dropping it. Those
       numbers cost a whole task to re-take, and the brief is why they were not
       lost. Without numbers you have a wish, and a wish goes in the report.
     - **Residue is what you found, not what you did not finish.** Work your
       brief asked for is yours: do it, or say plainly that you did not and why.
       A brief is not a way to hand back scope.
     - Say in your report which briefs you wrote and why each is not yours.

8. COMMIT, MERGE, RELEASE. Only if step 6 passed.
   - **`git branch --show-current` must not say `main`.** If it does, stop and run
     step 4's command.
   - `git status`: account for every file, and `git stash list` must not hold
     any of your work. Anything not yours stays where it is.
   - Write `changes/<NN>-<short-slug>.md` in the same commit (format in
     `changes/README.md`):
         bump: minor    a new capability
         bump: patch    a fix or refactor
         format: true   ONLY if the SHAPE of exported data changed
   - **`format: true` matters most**: a field added or removed, a key renamed, a
     type altered -- anything making today's export differ in shape from
     yesterday's. **Measure it** (export one capture with old code and new,
     compare the keys); do not judge it. It bumps `format_version`, the only
     thing that lets a later comparison warn instead of reporting our model
     change as the game's (decision 96).
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - One commit. Subject names the task; body says what changed and what you
     measured, not which files. End with `Co-Authored-By:` naming your model.
   - **In a worktree, you cannot merge and must not try.** git refuses --
     `fatal: 'main' is already checked out` -- because the primary tree holds it.
     Commit, report, stop; the architect merges and releases. That is decision
     95's queue-of-one enforced by git rather than remembered.
   - **In the shared tree**, merge then release. If `main` moved, merge it into
     your branch first and re-run step 6:
         git switch main && git merge --no-ff task-<NN>-<short-slug>
         python -m idleonwikibot release
   - **Never push** -- the architect pushes and handles releases. **Never merge a
     red branch**: leave the work on it, say so, stop. Unfinished is reported as
     unfinished, not merged and called done.

REPORT, and every other thing you write: **formal, not narrative.**
   - **What was done. What was not done. What was measured.** In that register.
   - **Present tense about the code as it is.** Not the story of finding it, not
     first person, not "it turned out". The standard already says this for
     docstrings; it holds for reports, commit messages, change fragments and
     residue briefs too.
   - **A reason is not narrative.** Why a name is refused, what breaks if a bound
     moves -- those stay. What goes is the account of arriving at them.
   - **Titles say what the thing is, plainly.** A residue brief is named
     `zero-argument-blocks-read-the-save.md`, not
     `the-functions-that-only-act.md`. A change fragment's bullets state the
     change, not the discovery.
   - What changed, what you measured, what you deliberately did not do, and
     anything the maintainer should know.
```

## Working agreements

- **Everything written for this project is formal, not narrative.** Reports,
  commit messages, change fragments, residue briefs and task names alike: what
  was done, what was not done, what was measured. Present tense about the code
  as it is; no first person and no account of how a finding was arrived at. The
  reasons stay -- they are constraints, not history. `standards/coding_style.md`
  already requires this of docstrings, and it is the register everywhere.
- **A title never narrates.** `render-the-value-returning-functions.md`, not
  `the-functions-the-corpus-still-misses.md`. This applies to task names,
  residue briefs and change fragments; briefs already filed in `done/` are left
  alone.

- **Anything the bundle cannot settle goes to
  `reports/questions-for-the-developer.md`**, with its evidence, rather than being
  guessed or dropped (decision 67). The developer holds the master
  documentation; the list is asked in one go, not a question at a time.
- **At merge, the architect sweeps the branch for residue before closing it.**
  A worker leaves a finding in `.claude/tasks/<slug>.md` with no number, and
  sometimes in `.claude/notes/` when the maintainer asked for a note rather than
  a brief. **Check both**, plus any file the diff adds under `.claude/` that is
  not the change note. Task 79's survey of curves across the models sat in
  `notes/` and was missed at merge because only `tasks/` was checked.
- **A task updates the tests its own change breaks.** A task that renames a
  field, moves a repository or changes what is emitted owns every test and every
  declaration that then disagrees with it, and does not finish with `main` red
  for somebody else to pick up. The architect does not write reasons on a
  worker's behalf: a stale reason reads exactly like a live one, and only the
  task that made the change knows whether ours is now right.
- Measure, do not assume. Every number in these documents came from running
  something. Re-measure before trusting them.
- A generated report proposes; a human confirms. Tools write ranked evidence to
  `docs/`, never a binding straight into `overrides/`.
- Size coincidence is not evidence. This has produced wrong answers twice.
- When a comparison reports implausibly much changing, the comparison is wrong
  before the game is. 510 of 994 rules "changed" turned out to be 13.
- **Merge, then release, then re-derive. In that order, and it is the architect's
  to get right.** `release` moves `format_version`, so a capture written before it
  carries the old number and is stale the moment the release lands. Done backwards
  on 2026-09-01 after merging 63, 65 and 66: five captures rebuilt at format 8,
  then the release bumped to 9, and the whole rebuild had to be repeated. The
  earlier version of this mistake was subtler and worse -- the re-derivation cache
  is keyed on the counters, so before Task 54 it served entries written under a
  different renderer while printing that it had re-derived.
  - **A capture's `formatVersion` should equal `pyproject.toml`'s.** One command
    checks it, and it is the last thing to run before pushing.
- **Every task declares a bump level; the number is assigned at merge.** Decision
  95. Write `.claude/changes/<NN>-<slug>.md`, never `RELEASES.md`. This is collision-proof
  because merging into `main` is a queue of one — the same reasoning that governs
  decision numbering, after two workers both claimed decision 46.
- **Tokens are the budget. Spend them on work, not on re-reading.** Decision 94.
  A worker pays its read-in -- measured at 15,000-19,000 tokens of standards, decisions, state and brief -- before it does anything at all, and pays it again on the next spawn.
  That cost is fixed per task, so it is a **tax on splitting work up**.
  - **Prefer one task that does three related things** over three tasks that each
    re-read the same context. An S task that needs the full logic context is
    mostly overhead; fold it into the L task standing beside it.
  - Split only when the split buys something real: genuine parallelism, a
    different specialism, a context that would not otherwise fit, or a merge
    conflict avoided.
  - **A dispatch prompt names only the files the task needs.** The reading lists
    are tailored per task on purpose -- splitting `decisions_log.md` and
    `current_state.md` into subject files cut read-in 55%, and that saving is
    lost the moment someone reinstates "read everything".
  - The same applies to the architect. Read the slice, not the file: `sed -n`
    over `cat`, `grep -n` over reading to find, one measurement over three that
    prove the same thing.
  - It applies to output too. Say the number and what it means. A table beats a
    paragraph; a paragraph restating the table is waste.
