# Questions asked and answered

Settled design questions and their answers. **Agents do not read this file** --
it exists so `MASTER_STATE.md` stays small enough to load cheaply. An answer
here is binding; a decision that needed reasoning is in
`.claude/context/decisions/`.

**None blocking.** The nine questions that blocked Tasks A01 and A05 were put to the maintainer
on 2026-08-24 and all nine were answered, along with a tenth that surfaced while
checking them, and six more during Task A01's implementation. They are recorded
with their reasoning as decisions 25–37 and 50 in `context/decisions_log.md` and
the briefs have been rewritten to match. Do not reopen them; a worker that wants
to is misreading the brief.


### Raised 2026-09-07, by Task A114 — not blocking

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

### Raised 2026-09-07, by Task A113 — not blocking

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

### Raised 2026-09-07, by Task A99 — not blocking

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

### Raised 2026-09-06, by Task A91 — not blocking

- **A half-extracted build reads as present.** `conftest.extracted` and
  `test_export._archived_labels` both decide "on disk" with `is_dir()`, so a
  `sections/<label>/` holding 2 of its 320 files satisfies them and the suite
  goes red with `SectionNotFound` — a message about the game's sections, for a
  fault in the checkout. `extract` writes those files one at a time, so an
  interrupted run leaves exactly that shape. The manifest is already there to
  check against. `tasks/a-half-extracted-build-reads-as-present.md`.

### Raised 2026-09-06, by Task A88 — not blocking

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
  `tasks/done/the-1-21-label-is-not-committed.md`.
- **The 755.1 MB of superseded cache entries stay**, on the maintainer's call of
  2026-09-06. `archive rederived --prune` removes them whenever it is wanted;
  nothing accumulates further, because a rebuild now clears what it replaces.

### Raised 2026-09-01, by Task A70 — not blocking, not acted on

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

### Raised 2026-09-01, by Task A57 — not blocking, not acted on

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

### Raised 2026-09-01, by Task A62 -- not blocking, not acted on

- **`MapSceneRepo` publishes `mainNpc: "Z"` on 159 rows**, which is the game's
  own map padding rather than an NPC. `MapNameRepo` recognises `Z` as padding
  and drops those rows; `MapSceneRepo._one` only treats `_` as blank, so the
  padding survives into the export. Harmless where the row is read by index --
  the padded slots have no map either -- but a reader joining the two tables
  meets 159 rows naming an NPC that is not one. Not touched: it is Task A60's
  file and no placement in Task A62 comes from those rows.
- **`overrides/tables/npc_heads.toml` is the only record of the wiki scrape and
  nothing checks it against the game any more.** The join Task A62 built is now
  in a position to: 5 declared locations disagree with the map the NPC stands
  in and are the developer's own, but a sixth kind of disagreement -- a
  declaration that is simply stale -- would look identical and nothing
  distinguishes them. Left alone deliberately; deciding would need the wiki,
  and decision 3 dropped wiki-reading repositories.
- **Whether the 17 NPCs placed only by `MapMainNPC` should also get art.** Task
  A60 wrote 121 NPC GIFs from the resource table, and these 17 -- every Soul, and
  the World 7 aQua NPCs -- are drawn by something other than an `NPCs` actor on
  a map. Not investigated; noted because it is the same question one hop further
  on.

### Answered 2026-08-30, during Task A50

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

### Answered 2026-08-29, during Task A40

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

### Answered 2026-08-27, during Task A22

Four put to the maintainer, all answered; the reasoning is decisions 162-167.
**No new question goes to the developer:** every one this task raised was
settled by the game's own data or by the maintainer.

| Question | Answer |
| --- | --- |
| A monster with `MovingFrame == 0` has no idle -- write the walk under the idle's name, as the tool this replaces does? | **No.** Walking only, no `Idle` file. 617 animations become 610 |
| Should a new row show every field, or only the ones with a value? | **Only the ones with a value.** `AssetRepo` brings 319 new rows of eleven fields to one page |
| How does a row learn which field names it? | **`Meta.title` on the model**, applying wherever declared. Deriving it from `name` would head 13,059 asset rows with a file stem |
| What length should a rule line be wrapped at? | **None.** *One read of the game's data or the player's save per line* -- content, not length |

### Answered 2026-08-27, during Task A24

Four put to the maintainer, all answered; the reasoning is in
`context/decisions/identification.md` under "Task A24's decisions".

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

### Answered 2026-08-26, during Task A11

Five put to the maintainer, all answered; the reasoning is in
`context/decisions/logic.md` under "Task A11's decisions, awaiting numbers".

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
proposed a binding, and it is now confirmed (23 families, up from 22). Task A10's
next round must be judged on **answers produced, not rows printed**, and the
generator should say how many of each it found rather than counting both as
proposals.

Still open, and none of them blocking.

- ~~**Should `index.json` record which code version produced a capture?**~~
  **Resolved 2026-08-26**, and better than proposed. Not a commit hash, which says
  the code differed without saying whether it differed in a way that matters — a
  **format version** (decision 96), bumped only when the shape of the exported
  data changes. **Built and shipped 2026-08-26 by Task A16.** Every capture is
  stamped, and a comparison across two different stamps warns in its header and
  points at `--rederive`.

- **Four of Task A07's decisions have no number yet.** Answered 2026-08-26 with
  full reasoning in "Task A07 is done" above and in `tasks/done/A07-local-app.md`;
  not filed in `decisions/app.md` because another worker (Task 4) was live in
  the tree at the same time, and `decisions_log.md`'s own instruction for that
  case is to report rather than claim a number.
- ~~**Tasks A06, 4 and A10 are uncommitted.**~~ **Resolved.** `git log` now shows
  one commit per task (06, 09, 10, plus documentation-only commits), HEAD is
  `8dffdcc`, and `git status` is clean apart from a task actively in flight.
  Verified 2026-08-25 while closing out Task A04.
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
  belong to the logic pipeline, not to Task 4. Found 2026-08-26 while verifying
  the item batch. The fixture computes the corpus live through
  `logic.rules.rules_of(Decipherer("1.19"))`, and that now returns **1,070
  rules where the test asserts 997**, with residue at **276** against a band of
  255-275. `sections/1.19/` is untouched and `exported/1.19/logic/_rules.json`
  on disk still holds 997, so the change is in the code: `logic/rules.py` and
  `logic/markdown.py` are Task A07's, committed in `40a6e1f`, and Task 4
  modified nothing under `logic/`. Either 1,070 is right and the two numbers
  need re-baselining with the reason recorded, or `rules_of` is now returning
  something it should not -- and which it is, is a question for whoever owns
  the rewriter, because the comment on that test says the number is meant to be
  looked at rather than silently moved.
- ~~**The exported JSON has moved under Task 4's item batch.**~~ **Closed
  2026-08-26.** 1.19's `data.json` was re-derived by hand the same day
  (61 repositories/23,998 rows → 68/27,204) and Task A16 folded that record from
  `archive/1.19/PROVENANCE.md` into `index.json`, where every reader looks. The
  general case now has machinery: `changelog --rederive`.

- **The format version does not catch an overrides edit, and one is already
  pending.** Found by Task A16 while re-deriving 1.20 from its archived inputs and
  comparing against its own at-capture artefacts, with the game held constant:
  `rules.json` was byte-identical, `manifest.json` differed only in provenance
  strings, `assets.json` only by the new `imageHash` key — and `data.json`
  differed in **`Misc/AssetRepo` alone, 35 rows, no field added or removed.**
  Those 35 are every `Titan*` asset gaining a `displayName`, because Task A10
  confirmed the `Titan` family binding *after* 1.20 was captured.

  So the next 1.20 → 1.21 report will show 35 assets gaining names as though the
  game named them, and **the format-version warning will not fire**, because no
  model's shape changed. `--rederive` fixes it. Whether an overrides edit should
  also bump a counter is the maintainer's call: it would fire far more often and
  most of those firings would be about nothing, which is the argument that killed
  the commit-hash proposal in the first place.
- **`repos/overrides.py` is not repository code** and now has to be imported
  from `models/`. `models/item/specific/tables.py` is the single seam holding
  that import so the move is one line when Task A08 gets to it; nothing else
  under `models/` imports from `repos/`.
- **A subclass of a positional model inherits no `column()` bindings.**
  `Model.__pydantic_init_subclass__` pops each marker off the shared
  `FieldInfo`, so the parent consumes them. Nothing in the tree relies on it, so
  it is recorded rather than fixed.
- ~~**Task A05: anything beyond the changelog** — browsing assets, searching
  rules? Ask before adding.~~ **Resolved by Task A07.** Rule and data browsers,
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
- **`NpcHeadRepo`'s random MMM / starsign assignment** (Task 4, not blocking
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
  fires** (a `store` question, found by Task A19). The archived 1.20 capture holds
  68 repositories and 1.20a holds 78, and the asset model gained a `frames`
  field between them -- yet both record `format 0`, so `Changelog.format_warning`
  says nothing and 17,405 asset rows report themselves changed. The mechanism is
  right and the number was not bumped when the enemy group and Task A18 landed.
  The changelog now *counts and names* those rows (decision 147), which makes the
  report honest but does not fix the version.

- **Re-capture 1.19 after Task A06** (a `store` action, not a question). Task A06
  regenerated `exported/1.19/logic/` in the simplified form, but the archive's
  copy of 1.19 -- which the changelog reads -- is still the old-format one from
  Task A01. The next `update` compares the new build against that last capture, so
  re-capturing 1.19 from the regenerated export spares that one comparison its
  260 structural false-changes. Only 1.19 can be re-captured; the other bundles
  are gone. Detail in decision 52.

  **Task A10 adds a second reason and a reason to wait.** The archived 1.19
  manifest has 307 sections and no `_scenes`, and its `data.json` has the old
  4,580-named `AssetRepo` rather than 4,898 — so the next `changelog` would
  report `_scenes` as a new section and 318 assets as newly named, both of which
  are this repository changing rather than the game. Task A10 deliberately did
  **not** re-capture: Task 4 is adding repositories to the export right now, and
  a capture taken mid-port would bake a half-ported `data.json` into the one
  artefact that cannot be regenerated. Re-capture once 09 has landed, not before.

  **That wait is over, for now.** Task 4's first pass added no repositories — it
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

