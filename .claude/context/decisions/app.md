# The changelog and the local app

Read for the changelog document or the local app. Numbers are global across this
directory.

---

## What the app is

**42. A local web app on stdlib `http.server`.** *(Revises 31, which chose a
static HTML file.)*
- A page opened from `file://` cannot fetch its own JSON, so browsing ~1,000 rules
  and tens of thousands of rows means pre-rendering everything into enormous HTML.
  A local server removes that limit for the cost of one command.
- **31's actual reasoning still holds** — no toolkit, no event loop, no window
  code, no new dependency. Only the delivery changed. `jinja2` was already used by
  the exports.
- It stays a view over the archive and calls the same functions the CLI calls.

**43. Three views: the patch changelog, a rule browser, a data browser.** No asset
browser. The rule browser pays for itself twice, because it is how the residue
gets looked at.

**44. The app absorbs the changelog page, but the changelog stays renderable as a standalone document.**
- *"We will need to write it to the wiki at some point so keep that point open."*
- The renderer is a function producing a document; the app view and the file on
  disk both call it. **Nothing about the changelog may assume a server is
  running**, or the wiki export will have to be written twice. Wiki publication is
  not built — the seam is.

**151. The app runs commands, and every form is generated from the parser.**
*(Revises 45, "the app is read-only".)*
- 31 and 45 rejected triggering `update` because *"a long-running job with
  progress reporting is most of the work and none of the value"*. **What changed
  is that the work turned out to be small**: `ThreadingHTTPServer` was already in
  use, chunked transfer encoding is stdlib, `run_update` already takes a
  `progress` callback, and the reporting is the subprocess's own stdout.
- **The brief said 87 arguments; the parser carries 102**, across 17 top-level
  commands and 20 runnable leaves. **That gap is the argument in miniature** — the
  count was taken before `sprites` landed, and a hand-written form per command
  would have drifted the same way. So `app/commands.py` walks
  `cli.build_parser()`, and a command added to `cli/` gets a form the day it lands,
  carrying the help text `--help` prints.
- Rests on `parser._actions` and `_SubParsersAction.choices`, both **private**.
  There is no public route: `format_help()` is prose for a person, and
  re-declaring 102 arguments is the second declaration this module exists to
  avoid. Said plainly in the docstring, and pinned by a test that invents a
  command and asserts a form appears.
- **It found a real gap it was not looking for.** `tests/test_cli.py` listed
  sixteen commands by hand and had been missing `sprites` since it landed — the
  test only checked that the names it *knew* appeared in order. It now asserts the
  registered set **equals** the stated tuple.

**45. The app hashes the installed bundle and says when a build is not yet
captured.** Reporting an uncaptured build removes most of the reason to want a
capture button.

---

## Running commands safely

**152. Three commands are withheld, and an unclassified one is treated as destructive.**
- **`archive forget`** — `archive/` is the only directory with no second copy and
  `--inputs` deletes an `N.js` Steam overwrites in place. **`release`** — it
  commits to git on `main`, and merging into `main` is the queue of one that 95
  relies on. **`app`** — it is the server.
- The terminal still runs all three, and the page lists them **with the reason**
  rather than pretending they do not exist.
- The rest are tiered by worst-case cost — `reads`, `writes-generated`,
  `writes-archive`. **The tier cannot be read off argparse**, which knows `--force`
  is a boolean and not that it overwrites a capture, so it is declared.
- **Fail-safe rather than fail-loud, a deliberate exception.** Refusing to serve an
  unclassified command would make adding one to `cli/` a change that breaks the app
  — the coupling 151 exists to remove; treating it as harmless would let a new
  `forget` arrive as a one-click button. A round of unnecessary typing, paid once,
  is the cheaper mistake.

**153. One run at a time, confirmed by typing the capture's label, and every run recorded.**
- Two concurrent `update` runs would interleave writes into the archive, so the
  lock **refuses rather than queues**, naming what is running: a queued `update`
  starting twenty minutes later against a Steam install that has since changed is
  worse than one that never started.
- Anything reaching `archive/` asks for **the capture's own label typed back**, not
  an OK button — **typing `1.21` is an act about that capture, where clicking OK is
  an act about nothing.**
- **`--force` is never a checkbox ticked in passing**: its own block, its
  consequence stated, and ticking it pulls the run up to typed confirmation
  whatever tier it started in.
- Runs go to `generated/runs.jsonl`. Not the archive: losing the log costs the
  history and nothing else. **A terminal has scrollback; an app that puts these
  actions one click away has nothing.**
- **The subprocess is the point, not an implementation detail.** `argv_for` builds
  one argv, `display` renders that same argv, and the page shows it above the
  output — so the app **provably runs what you would have typed**, and there is no
  second code path into the pipeline to drift down. `PYTHONUNBUFFERED` goes in the
  child's environment rather than `-u` in its argv, so what is shown stays what a
  person would type.

---

## What the changelog says

**145. A page per repository and per logic function. What a model declares is naming and order — never whether a change is shown.**
- **Derived by default, declared by exception.** 78 repositories' worth of field
  lists is 78 places to keep true, mostly restating the field name. So: a row's
  title is its `displayName` with the id beside it (`Green Mushroom Card  (A0)`), a
  field's label is its own name in sentence case, order is the model's declaration
  order, and **rows keep the game's own order** — sorting the keys put
  `A0, A1, A10, A11` in that order, which is nobody's.
- **Filtering does not come across from 3.0.** `intToWiki` decided what rendered,
  so a field nobody had listed changing was invisible. **A changelog that can hide
  a change is not a changelog.** `Meta.hide` leaves a field out of the table and
  the row still says how many it left out. It ships empty.
- **`writeWiki` does not come across either, and the pages are why.** A page is
  structure — `RowLine`, `FieldLine`, `EditLine` — with three renderers over it:
  text, markdown, HTML. A model returning `|key=value` could serve one. Keeping
  every format out of the page is what makes 44 true rather than promised.

**146. The written changelog splits the same way the served one does.**
- `changelog.md` is the index; `changelog/data/<Repo>.md` and
  `changelog/logic/<Function>.md` are the pages.
- The reference is the wiki's own `Changelog/1.19/Items`: **a patch page is one
  subject, not a whole build.** Splitting only the app would make the wiki export
  a re-split rather than a copy.
- **A repository or function that arrived or vanished whole gets a page too.**
  That is a patch's largest single statement and it was its least informative line
  — `RoyalG  (63 rules)`.
- Sections and assets stay whole on the index: sections is a short inventory, and
  the asset list has no natural per-thing page.
- **A page exists exactly when something changed**, so a comparison the archive
  could not make contributes no pages rather than an empty one.

**147. A row that says it changed must say what changed.**
- `AssetRepo` reported **18,311 rows changed with nothing underneath them**. The
  model had gained a `frames` field: absent on the old side, `None` on the new, and
  `before.get(name) != after.get(name)` reads those as equal. **So the row
  differed, no field did, and the report said so twice over.**
- A field one side does not have is now its own value, `MISSING`, distinct from an
  empty one. A row whose every difference is of that kind is counted on the summary
  line. That is 96's subject exactly, and it is **reported rather than hidden
  because only a person can say which of the two they are looking at.**

**165. A row a patch added shows what it is, and its empty slots are left out.**
- Measured 1.19→1.20: **387 rows read `**new**` with empty columns** — 319 assets,
  and a whole new card whose monster, effect, category and order the repository
  was holding all along. *"Something appeared"* is the one thing the reader could
  already see from the count.
- **Fields it has no value for are left out**, the maintainer's call over showing
  every field: `AssetRepo` brings 319 new rows of eleven fields to one page, and a
  new row's nulls are the noise that made showing anything look unaffordable.

**166. A field whose value is a container is diffed inside the value.**
- A value was flattened to one string and cut at 70 characters, so a list that
  changed past element ten printed **the same prefix in both columns**. Measured:
  **312 rows of `SpecificItemRepo`** on 1.20→1.20a, every one `cardData` whose
  `displayName` gained the word "Card".
- A list says which index moved and shows that element; a nested object names the
  field path; a long string is **windowed around the first difference** rather than
  cut from the start — the beginning of a forty-element list is exactly the part
  that did not change.
- **A list is matched, not indexed position for position.** *"The game inserts rows
  mid-array"* is this project's oldest comparison lesson and it holds one level
  down. Every list change in the archive today is a small edit or a bulk append and
  the matcher agrees with position on all four — **it is there for the fifth.**
- Above four changed elements the rest become a count, carried as a `note` on the
  field line rather than pushed through the two columns, because
  `7 more elements changed:  -> ` is what the other way printed.

**167. Which field names a row is the model's to declare, and only where it is not `display_name`.**
- `TalentRepo` printed `**225**` as a heading over a row saying `Castle Convene`
  underneath. Measured: **30 repositories are keyed by a bare number and 8 ship a
  name.**
- **Declared rather than derived because `name` is not reliably a name.** Reading
  any field called `name` would title 14,995 more rows, 13,059 of them `AssetRepo`
  rows headed by a file stem — and on **5,252 the stem disagrees with the row's own
  `display_name`.** Decision 22's failure with a plausible answer in front of it.
- The number stays beside the name — `Castle Convene  (225)` — because a rule
  reading `Talent(1, 225)` must stay findable. **The other 22 numeric-keyed
  repositories are left alone**: they have no name to show, which is a naming gap
  for Task 4, not a rendering one.
- `RowStyle` carries the field and applies 22's guard: **a name that is the key
  spelled back is not a name.**

**Many rows saying one thing are said once, and counted.** (Task A33)
- `SlabItemSortRepo` reported **1,514 changed rows** on 1.19→1.20, every one
  `Order` rising by 1, 4, 5, 13 or 14 — fourteen items inserted into the ordering
  and every later item shifted. `ItemRepo` is 1,509 of 1,518 the same way.
- **This is the oldest comparison lesson one level down.** Rows match by key, not
  position, because the game inserts mid-array; here the *value* is a position, and
  inserting shifts every value after it.
- **One line per constant, not one for the field** — five constants is five places
  rows went in: *"1505 rows changed only in `Order`. It rose by 14 on 741, by 5 on
  413, by 1 on 253 and by 4 on 98."*
- **Ten rows before a shift collapses.** Shown `TomeRepo` both ways: eleven rows of
  one sentence is already a wall and the row that really changed sits in the middle.
  A shift covering nine rows is still listed.
- **A collapsed row leaves the table and the note carries its own count**, so the
  summary's arithmetic still closes. `ItemRepo` 820 lines → 127,
  `SlabItemSortRepo` 818 → 82, and no reader wonders where 1,500 rows went.

**A field another comparison answers better is declared, counted, and pointed at.**
- `Meta.reported_by = {"size": ...}` on the asset model. **157 of `AssetRepo`'s 171
  changed rows were a picture's byte length, and every one is among the 175 the
  assets comparison reports as redrawn — which finds 18 more**, art repainted at
  the same size. The data page was a weaker restatement of section four.
- **Counted rather than hidden**: 147 forbids a changelog that can hide a change,
  and naming where a change *is* reported is not hiding it. `Meta`'s key list
  refuses an unknown name, so the declaration cannot be a typo that silently does
  nothing.

---

## Where the changelog is written

**`changelog` writes its pages into the export, and it did not.**
- A plain `changelog 1.19 1.20` touched **zero** pages. The help said why — *"so
  that re-reading an old comparison cannot overwrite a patch's own report"* — **and
  that reason had expired.** It was written when a page was a flat file named for
  the label; 146 moved pages to `exported/<new version>/changelog/`, keyed by the
  capture being reported, so re-reading 1.19 against 1.20 now writes exactly
  1.20's own page.
- **The guard outlived the layout it guarded and nobody noticed**, because
  `update` still wrote one on capture.
- `--markdown DIR` sends pages elsewhere; `--no-markdown` suppresses them.

**`update` refreshes `exported/latest/`, and it is a copy.** Three rules, each of
them something that has gone wrong:
- **A real copy**, never a junction or symlink — one junction into `archive/` was
  followed by `git worktree remove --force` and destroyed seven captures.
- **Replace, do not merge**, or the folder becomes the union of every build and its
  diff stops meaning anything.
- **`images/` stays out** — 15,000 PNGs that delta badly, already gitignored
  inside `latest/`.
- Measured on 1.20b: 712 files, 54 MB, **0.6s to copy, 0.17s to clear** against an
  `update` that takes minutes — which is why it is a step and not a flag. The
  export is byte-deterministic: re-exporting and diffing gives **zero differing
  files**, so a refresh produces a reviewable diff rather than 712 touched files.
- **The changelog goes into `latest/` too**, so the committed diff of
  `latest/changelog.md` is the patch report itself, in git, replaced whole each
  capture.

**Capture order stopped being build order, so build order is the version table's.**
- `archive/index.json` runs `1.20b, 1.20, 1.20a, 1.19b … 1.00` since 48 builds were
  recovered and re-captured in one afternoon, newest first. A bare `changelog`
  therefore reported **`1.00a -> 1.00`**, and `update` would have compared the next
  patch against the oldest capture in the archive.
- **The labels are not an order either** — `1.19` is newer than `2.35`. But
  `overrides/archive/versions.toml` is written oldest first and `record` appends, so **its
  file order is the build order.** `Archive.in_build_order` reads it.
- A capture the table has never named **sorts after everything it has**, because it
  has no place in the sequence until somebody gives it one.

---

## One way in (Task A40, 2026-08-29)

**169. The machinery lives in `idleonwikibot/core/`; only the three folders a person adds to stay at the top.**
- Decision 102 collapsed the root from 26 entries to 12 and measured why: *"the
  overwhelm is the nine Python packages."* The same thing had happened one level
  down -- fourteen folders, of which three are what anybody adds to.
- `models/`, `repos/`, `overrides/` stay. Eleven packages move. **Nothing is
  flattened**: `logic/`, `store/`, `diff/` keep their names and contents.
- **`core` over four alternatives, each rejected on evidence rather than feel:**
  - `internal/` marks a boundary against outside importers, and decision 5 keeps
    this codebase un-installable on purpose, so there are none. It also cost
    twice as much: **15 of the 611 moving import lines break ruff's 90-column
    limit under `internal`, against 7 under `core`.**
  - `engine/` is already the game's own Stencyl/OpenFL runtime -- `extract/shims`
    stubs it, `logic/residue` reports on it. One word would mean our machinery in
    an import line and the game's runtime three lines below.
  - `lib/` is where vendored code sits. Every line here is first-party.
  - `pipeline/` is true of `extract/`, `export/`, `logic/` and false of `app/`,
    `cli/`, `tools/`.
- **The two most-typed prefixes get shorter, not longer.** `repos.base` (161
  uses) and `models.base` (163) are untouched; the 627 moving references gain one
  segment.
- **`paths.py` stays loose**, and that is decision 103 restated: it exists because
  `parent.parent` meant two different things at two depths, so giving the module
  that settles depth a depth of its own is the mistake it ended.
- **`templates/` moves to `core/app/templates/`.** The app is the only thing with
  templates; a second consumer would move them back up, and there is not one.

**170. `tools/` groups into five subpackages, by what each module imports.**
- Thirty modules and 9,711 lines, the largest thing in the project. `checks/`
  (15 modules, 4,205 lines), `assets/` (4), `saves/` (2), `port/` (3),
  `reports/` (6).
- **Grouped by imports, not filenames, and two filename readings were wrong.**
  `where_used` looks like a report for a human; nothing runs it, and it exists
  only because `port_coverage` imports it. `shipped_names` is the same shape
  under `reports.questions`.
- **The four `against_bare*` modules are not four generations of one tool** and
  are explicitly not consolidated. They are one subject at four depths -- names,
  constants, operators, evaluated values -- and each docstring names what the one
  before it cannot see. `against_bare_values` exists precisely because the first
  three are blind to a precedence error: `a + b * c` and `(a + b) * c` hold the
  same names, the same numbers and the same operators.
- The cost is honest and was weighed: every invocation gains two segments.
- `core/tools/reports/` shares a noun with `reports/` at the package root, and
  that is this tree's existing habit rather than a collision -- `logic/` writes
  `exported/<v>/logic/`, `export/` writes `exported/`, `sprites/` writes
  `.../Sprites/`. The written reports are markdown and are never imported, so no
  import line is ambiguous.

**171. `docs/` is the manual; the generated reports move to `idleonwikibot/reports/`.**
- Measured: **11 of the 15 files in `docs/` were written by a tool**, one is a
  hand-pasted input, three are prose. *"Look at it from the perspective of
  another user -- they don't need to know things like questions for the dev,
  questions internal, unknown indexes."*
- `docs/` keeps `adding-a-data-type.md`, `architecture.md`, `steam-manifests.md`
  and the generated `commands.md`.
- **`steam-manifests.md` stays in `docs/` deliberately**, and it is the exception
  that shows the rule: a person pastes Steam console output into it and `sweep`
  reads it back, so it is an input a human maintains, not a report.
- **`reports/` over `docs/internal/`, on the maintainer's call.** The objection
  raised and dropped: 11 of the 12 are rewritten on every run, so they leave the
  *package* dirty in git where they used to leave only `docs/`. That cost is real
  and it is smaller than the name is worth -- decision 100 already had to give
  `overrides/archive/versions.toml` a header explaining that something writes it,
  *"otherwise the next worker assumes the directory's convention"*, and a folder
  called `reports/` cannot be mistaken for hand-maintained source. Its README
  names which tool writes which file.

---

## The argument scheme (Task A40, the maintainer's, 2026-08-29)

*"Clean up and unify the cli... we need to make all the cli arguments uniform."*
Then: *"I actually want you to decide the CLI arguments... I want the GUI to
follow."* Five rules, signed off before implementation.

**172. Rule 1 -- one word per concept. Rule 2 -- a build resolves through the archive.**
- **Which build is `--version`, everywhere.** A pair of builds is two
  positionals. An explicit input file is `--bundle` or `--pak`, never positional.
- `--version` wins because it was already the majority spelling and it is the
  word a human uses. **`--label` is retired**: *label* is our internal term for
  the annotation on a hash, and it leaked implementation into the command line.
- The audit that prompted it: **`--version` was spelled one way and meant three
  things** -- an archive label to `images`/`sprites`, a directory under
  `sections/` to `export`/`validate`/`sections`, and a name for the annotator's
  overrides to `extract`/`logic`, which read whatever bundle Steam had on disk.
- **`--version 1.19` now means "the build the archive calls 1.19", and reads that
  capture's archived bundle.** `by_label` and `read_bundle` already existed and
  all 49 captures have their inputs; nothing routed a label to them.
- Resolution happens in **one module**, `core/cli/resolve.py`, because a second
  answer to "which build is 1.19" is how the original defect came back.
- **A label the archive does not hold warns and falls back**, and the warning is
  a bordered block on stderr, not a line. *"A warning that scrolls past is not a
  warning"* -- replacing a refusal with a line nobody reads is strictly worse
  than leaving the refusal alone. A test asserts the block, not the words.

**173. `logic`'s refusal goes, and only `logic`'s, because the archive removes the case.**
- It refused a mismatch because a build's rules were once written into
  `exported/<label>/logic/` under another build's name -- an artefact
  `logic-diff` compares and `archive capture` reads verbatim, in the one
  directory nothing can regenerate.
- Under 172 the label **is** how the bundle is chosen, so the label and the
  bundle can no longer disagree. **The case was removed, not the check.**
- Verified per command rather than assumed: `extract` and `logic` read a bundle
  and are clean. `images` and `sprites` already resolved through `by_label`.
  `sections` falls back to the archived `manifest.json` -- **verified
  byte-identical to the extracted one on 1.19**, so decision 90's at-the-time
  question does not arise, and it says which it read either way.

**174. Rule 3 -- the name is derived, never typed, and the claim it replaces was false.**
- **The measurement, re-run before automating anything.** `RANDOlist` carries the
  release banner and the banner names the version. Across the whole archive:

  ```
  49 captures: 21 exact, 28 agree via hotfix suffix, 0 state nothing, 0 ambiguous
  ```

  No bundle has two rows matching the pattern, so the single answer is never a
  coin toss. `store/stated_version.py` was built by Task A32 for the recovery
  sweep and **nothing else used it.**
- **So the CLI's standing claim was false.** `extract --version`'s help said
  *"Not stored in the bundle -- the game reads it from the server -- so it must
  be given"*, and `game`, `update`, `store/entry`, `store/labels`,
  `store/versions`, `README.md`, `docs/architecture.md` and
  `standards/architecture_patterns.md` repeated it. All corrected.
- Bare `update`: hash the installed bundle; **already archived -> report its
  label and stop**, which is the read-only "is there a new build?" answer and
  costs a hash; new hash -> take the base from `RANDOlist`; base free -> capture
  as it; **base taken -> it is a hotfix, take the next unused letter**, nothing
  typed and nothing confirmed. `--version` remains as an override.
- **What the bundle never states is the hotfix letter.** `1.20b`'s bundle says
  `1.20` exactly as `1.20`'s does, and correctly -- the letter is a human
  annotation on a base version.
- Costs one extra parse of the bundle, **measured at 14s against a run of
  minutes**, and it is emitted as its own named step rather than hidden.
- **Not extended to `sweep` or `recover`.** They capture out of order and already
  file under the hash with `--no-label`.

**175. `archive capture` gets `--from`, and refuses to letter.**
- Rule 1 gives one word and this command genuinely needs two names: which
  extracted directory to file, and what to call the capture. `--version` names
  the capture; **`--from` names the input directory**; the label is derived from
  that directory's own `RANDOlist` when neither is given.
- The case is real and on disk: `generated/sections/1a45d0b87905/` exists from
  the sweep, and it states `2.41`.
- **Lettering is refused here where `update` does it silently.** `update` reads
  the *installed* build, which is by definition the newest thing Steam has, so
  "the next unused letter" is a fact. A directory extracted out of order could
  sit anywhere in the sequence, and `overrides/archive/versions.toml`'s file order **is**
  the build order `Archive.in_build_order` reads -- so a wrong letter silently
  reorders what the changelog thinks came before what. It stops and names both
  ways out. Naming a build is one typed argument; un-naming it is not possible.
- A name counts as taken if **either** the register or the version table holds
  it. Erring towards taken costs one typed argument; erring the other way files
  two builds under one name in the directory with no second copy.

**176. Rule 2 does not reach `export` and `validate`, and that is recorded rather than hidden.**
- Their input is `generated/sections/<v>/`, and **raw sections are the one thing
  a capture does not keep** -- everything a capture holds is derived from them.
- So the archive resolves the *name* (catching a typo, supplying the newest
  default) and the sections still come off disk, with the directory printed.
- **A missing one names the command that rebuilds it rather than re-extracting.**
  Rejected: silently extracting first. `export` already takes minutes over 150
  repositories, and a run that quietly does a different job first is the progress
  bar of decision 180 lying by omission. It also turns *"generated/ is
  regenerable, two commands rebuild it"* into "one command rebuilds it,
  sometimes, invisibly".

**177. Rule 4 -- bare means the newest capture, in build order, and the command says which.**
- `export`, `images`, `sprites`, `logic`, `sections`, `validate`.
- **Build order, never capture order.** 48 builds were recovered and re-captured
  in one afternoon, so `index.json` runs `1.20b, 1.20, 1.20a ... 1.00` and the
  last row is the *oldest* build. This is the same trap the changelog already
  fell into, and the app's browsers had fallen into it too -- see 181.
- `archive forget --version` is the one read-side command with **no** default:
  "forget the newest thing I captured" is not a request anybody makes by accident
  and should not be one keystroke.

**Rule 5's exceptions all stand, and are documented where the rule is.** The four
diffs keep `<old> <new>`. **`changelog` keeps its optional pair** -- a deliberate
convenience, and uniformity is a means here rather than the goal. `archive
relabel <old> <new>` is a pair of names. Roots follow use: `logic` gained
`--exported-root` for the directory `--markdown` writes into, which it had been
writing to without being able to be pointed at.

---

## Two commands, and a page that regenerates itself

**178. `commands` prints the whole surface, and `--write` writes `docs/commands.md`.**
- *"I also need a cheat sheet of what commands to run and what they do, what
  params they need."*
- **Generated off the real parser, never written twice.** Decision 151 measured
  this exact failure: `tests/test_cli.py` listed sixteen commands by hand and had
  been missing `sprites` since the day it landed. 24 leaves and 141 arguments is
  141 more chances at it.
- Grouped by purpose, not tier -- the four headings are declared per command
  (152) and patch day is one workflow spanning all three tiers.
- Default paths render relative to the checkout, so the committed page does not
  carry somebody's home directory and does not differ between machines.

**179. `new-repo` writes the first draft of a data type from the section it reads.**
- Model, repository and test, and **the columns are pre-filled from row 0 of the
  real section with each cell's actual value beside them as a comment.** The
  boilerplate was never the slow part; working out what column 3 means is.
- **Types are never inferred.** Every field comes out `DisplayText` with a TODO.
  `"500"` looks like a `Count` and `"0"` looks like a `Flag`, and 3.0 forced
  `lvReqToCraft` through an integer type that returned `-1`, so 82 items silently
  recorded a crafting level of -1. Decision 22: a plausible answer in the wrong
  place is worse than a blank, because it looks like somebody decided.
- **Nothing is overwritten**, and it names every collision rather than the first
  -- it is reachable from a button, and a generator that can eat an afternoon's
  work is not one to be casual about.
- Keyed sections are refused rather than half-drafted: they take aliases, not
  columns, and a wrong draft would cost more than none.
- The three files pass `pytest`, `ruff` and `mypy` as generated.

---

## The page

**180. A progress bar only where a real denominator exists.**
- Bars: `export` (150 repositories), `images` (14,914 pictures), `sprites` (219
  sheets). All three totals are known before the loop starts.
- **Everything else names the step it is on.** `extract` *discovers* its
  candidates, so the total is not known until the walk that produces it has
  finished; a bar over that is drawn over a guess. **A bar filling at a made-up
  rate is a lie about the one thing the reader is watching it for**, and worse
  than silence, because silence does not claim to know.
- The bar rewrites one line on a terminal and prints at intervals when it is not
  one -- the app's subprocess is not a tty, and 15,000 rewritten lines in a
  browser would be 15,000 lines.

**181. The app's browsers defaulted to the oldest build, and it was found by opening them.**
- `views._default_version` read `reversed(archive.entries())` -- capture order.
  After the sweep that runs newest-first, so `reversed()` yielded **1.00**: both
  browsers opened on the oldest capture in the archive while the picker beside
  them listed 1.20b at the top.
- `Archive.in_build_order` existed for exactly this and the changelog used it;
  the app was missed when it landed. Rule 4 makes it this task's -- a bare
  command means the newest capture, and a page meaning the oldest by the same
  word is the app and the CLI disagreeing about which build you are looking at.
- Pinned by a test whose fixture **registers out of order on purpose**. A tidy
  fixture is how this survived.

**182. The captures table groups by release, and the grouping is the game's own.**
- 49 rows in a table designed for seven -> **21 releases**, newest open,
  `<details>` and no JavaScript.
- Not a presentation convenience: **every hotfix's bundle states its base
  version**, 28 of 49 agreeing via the suffix and none disagreeing, so `1.20`,
  `1.20a` and `1.20b` really are three builds of one release.
- A label the scheme does not fit -- a bare hash -- groups alone rather than
  being forced under a neighbour. Decision 22 at the level of a heading.

**183. The commands page was already grouped, and the brief's second awkwardness was wrong.**
- Measured in a browser before changing anything: the page already carried the
  four headings and already showed each command's tier.
- What was weak is that **all three tiers were the same grey pill**, so `reads`
  and `archive/` looked alike at a glance -- the one distinction on that page
  that matters. The tiers get three colours; the purpose groups stay, because 152
  declared them and patch day spans every tier.
- Streamed output is classified from **the CLI's own conventions** rather than a
  protocol invented for the page: `error:` is what `cli.common.fail` prints, `!`
  is 172's fallback block, `[###` is a real bar. Whole lines only -- half a line
  says the wrong thing.
- `--version` offers the archived labels as a **datalist, not a select**:
  `archive capture --version 1.21` names a build that by definition is not
  captured yet, so the field has to stay typeable.
- The hint is tier-aware. On the read side empty means the newest capture; on
  `update` and `archive capture` `--version` *names* a build and empty means the
  name is read from `RANDOlist`. Telling somebody that leaving `update --version`
  empty gets them 1.20b would be the opposite of what happens.

---

## The visual pass (Task A42, 2026-08-30)

Task A40 fixed the seven awkwardnesses its brief listed and stopped there. Asked
whether the result looked like a modern application, the honest answer was no:
the structure was right and the styling was thin. This is the design pass, and
six things were settled before any of it was written.

**184. The progress bar is driven by parsing the command's own output.**
- The counts were already real and already streaming to the page as text. The
  only question was how the page turned them into a bar.
- **Parsed, not replaced by a machine-readable line.** The CLI prints exactly
  what it printed before, and the page reads what a person reads. The rejected
  alternative -- a `##progress 61 150` sentinel -- would either show that line to
  a terminal user or make the CLI behave differently when watched, and decision
  153 put `PYTHONUNBUFFERED` in the child's *environment* rather than `-u` in its
  argv precisely so that what is shown stays what a person would type.
- **The cost is a coupling and `tests/test_app_progress.py` pays it in full.**
  The pattern is lifted **out of the template** rather than restated, and fed
  **real `Bar` output** rather than a lookalike fixture -- a copied pattern
  drifts, and a hand-written sample proves only that the pattern matches itself.
  Ten of the sixteen cases are ordinary lines that must **not** match: a matched
  line is swallowed to keep 150 of them out of the log, so a false positive
  silently eats output rather than merely looking wrong.
- Without this, a change to the bar's rendering would leave the page showing no
  progress at all -- no error, no failed request, just a form sitting there for
  four minutes looking hung, with `pytest`, `ruff` and `mypy` all green.

**185. A restrained refresh, not an app shell.**
- Rejected: a left sidebar. It reads more like an application, and the data
  browser needs the full width for tables up to 18,311 rows -- a sidebar takes
  240px of it permanently. It was also the option most likely to break a view,
  and a view that stops working is a failure however good it looks.
- Also rejected for now: turning the front page into a dashboard. It would
  invent numbers to display, and every one is another thing to keep true.
- **The eight original tokens are kept and built on.** Renaming one is a rewrite
  of eight templates dressed as a stylesheet.

**186. A dark theme, and the game's art keeps a light plate in it.**
- Dark follows `prefers-color-scheme` and is **one `@media` block redefining
  tokens**. Nothing below that block knows which theme it is in, which is what
  the token discipline bought.
- **`--art-plate` is deliberately not themed.** The game's sprites are drawn for
  a light game canvas and many are dark line art on transparency. The
  side-by-side view exists to decide whether a picture was redrawn (decision 30),
  and a sprite that vanishes into a dark page is a comparison that cannot be
  made. A light rectangle on a dark page is the smaller cost and is what diff
  tools do. Verified on a real `<img>` in dark mode: `rgb(244, 246, 248)`.
- Rejected: theming the plate with everything else. That is choosing consistency
  over the thing the view exists to do -- a view that stops working, dressed as
  a view that looks right.

**187. Forms are stacked fields; tables stay dense.**
- Name, control, help, one field per block. The control becomes the widest thing
  on its row instead of the narrowest, which is what the three-column table got
  backwards, and a focused field is distinguishable from an unfocused one -- it
  was not.
- Rejected: collapsing the three `--*-root` arguments into an "Advanced" block.
  They appear on 11, 11 and 13 commands and are changed about never, so hiding
  them would tidy every form -- but a hidden argument is one somebody does not
  know exists, which is the objection this project raises everywhere else.
- **The spacing rhythm applies to page furniture and not to the big tables.**
  The data browser renders up to 500 rows at a time from repositories as large as
  `AssetRepo`'s 18,311. A comfortable table you scroll twice as far through is
  not more usable. They gain sticky headers instead, so a 500-row view still says
  which column you are reading.

**188. The run strip polls on every page, always.**
- `GET /api/running` is new and is the first polling this app does: every page
  asks on load and then every two seconds.
- **Because the lock is global.** One run at a time holds across every tab and
  the terminal alike, so a run started anywhere blocks a run started anywhere
  else. A strip that only knew about runs *this tab* started would leave you
  clicking Run and getting a 409 you could not have predicted -- it would add the
  most where you already have the most, and nothing at all in the case it was
  for.
- Rejected: polling only while a run is known to be live. Cheaper on an idle app,
  but a run started in another tab while you sit on an already-loaded page would
  never appear.
- The cost, measured rather than waved at: about 100 bytes every two seconds
  against a local stdlib `ThreadingHTTPServer`. Not free, not close to mattering.
- `{}` when nothing is running rather than a 404 -- "nothing is running" is an
  answer, and a 404 in the console every two seconds on an idle app is noise
  nobody can act on.

**189. The nav's current section is declared per template, not derived from the URL.**
- `/commands/update` and `/changelog/data/ItemRepo` are both sub-pages. A nav
  that lit up only on an exact path would go dark exactly when you had navigated
  somewhere, which is when you most want to know where you are.

---

## The rule is the address (Task A45, 2026-08-30)

**The rule itself is printed under the edit bullets, marked in place.** The
maintainer, reading `exported/1.20c/changelog/logic/Sailing.md`: *"This changelog
fails to show where these things changed, it just states that they do."*
- **This dissolves the location problem rather than solving it.** A bullet cannot
  say *where* without inventing a place -- decision 22 in the one form where the
  reader will go and look and find nothing. Printing the rule with the changed
  parts marked where they sit means no bullet has to.
- **Once per rule, not once per edit**, inside a `<details>` that starts folded.
  `BoatUpgCostQty` is 76 lines and eight rules changed on this patch; open, the
  page is a wall.
- Marking: **removed struck through, new bold, changed italic**, with colour
  added on top as a `<span style>` the emphasis survives without. Strikethrough
  carries "removed" on its own, which is what frees the two colours -- and what
  makes the scheme work in a renderer with no colour at all. **Not git's `+`/`-`**,
  the maintainer explicitly: the marks go on the text, so the rule still reads as
  the rule.

**The marked rule is a `<pre>` block with HTML emphasis, not markdown emphasis.**
- A fenced code block renders no emphasis, so the fence has to go. **And the
  moment it goes, the rule's own characters are markdown syntax**: `Have_ban_i`,
  `"GODSHARD_SET"` and `save.OptionsListAccount[484]` all mean something to a
  parser. Escaping the build's own text reopens a promise this project has
  already narrowed once -- *the tokens are the build's own and in order, and only
  a bracket can go*.
- `<pre>` escapes `<`, `>` and `&` alone, and is the only container that keeps a
  wrapped rule's alignment in a proportional-font renderer. GitHub strips `style`
  and keeps `<b>`, `<i>` and `<s>`, so the three states survive there on the
  emphasis alone.
- Rejected: markdown `**`/`~~`/`_` with `&nbsp;` indentation inside `<code>`.
  Renders acceptably and matches the settled spelling literally, but the raw
  `.md` stops being readable and every underscore in the game's own names needs a
  backslash.

**The marking lives on the structure; how it is drawn is each renderer's business.**
`MarkedRun` carries a state -- `same`, `added`, `removed`, `changed` -- and the
text it covers. Markdown draws `<pre>` and tags, the terminal draws ANSI, the app
draws its own tokens. Two renderers assembling the same sentence is how they come
to disagree, and they already had: the app's template renders no `edit.beneath`
at all, so a branch edit shows its reading and loses its reads.

**A repeat count is counted off the marking, not off the term matcher.**
- *"9 times"* on `BoatUpgCostQty` was true about the rendering and false about the
  game -- three cost branches, each a ternary the compiler writes three times.
  **The three branches do not have the same shape** (the compiler hoisted the
  third's condition into its `elif`), so nine cannot be collapsed to three by
  counting anything structural, and *"in all three cost branches"* would be a
  derivation from one sample.
- So the number is reported as **places**, not times, and the marked rule below it
  shows every one. *Places* is a count of positions in the text, which is what the
  number is; *times* reads as a count of events, which it is not.
- **One computation, not two.** Counting marked runs -- merging runs separated
  only by whitespace, since the display wrap splits one contiguous insertion
  across lines -- gives **20 of 20 agreement on 1.20b -> 1.20c**, and 255 of 267
  across four adjacent pairs.
- **A run made only of brackets is not a change**, which is parity with what the
  term matcher already does and what `tokens.PUNCTUATION` was written for.
  Agreement without it is 239 of 267; with it, 255.
- `TermEdit.repeats` **stays and is cross-checked** rather than deleted. The two
  mechanisms agreeing is a real invariant, and a test over the archive makes the
  day they stop loud rather than invisible.

**A marked run is snapped out to bracket balance.**
- Measured on the four rules where the marking and the term matcher land
  differently: one produced `) + 86400 * max(0, save.OptionsListAccount[484] - 9`
  -- **half an expression, which is exactly what `isolated` refuses in a bullet**
  and had no business being highlighted as a finding either.
- The bullet keeps the term matcher's fragment. The other two divergences are
  balanced on both sides and merely anchored differently; one of them
  (`RooCost`) is the marking's and is the better of the two, but neither is
  wrong, and a rule that switched sources per case is a rule nobody can predict.

**The terminal prints the marked rule under `--full`, not by default.**
461 lines of rule for eight pages. The markdown page is where a reader goes to
look; the terminal is where they scan, and `LogicDiff.render` already had the
flag.

**`exported/<version>/new/` is what a patch brought, and it is a view.**
*"We should have a new folder, somewhere in generated that gives me the new logic
functions, new images, new sprites, whatever is new in the patch."*
- Beside that build's `repo/`, `list/`, `ts/`, `logic/`, `images/` and
  `changelog/`, which is decision 116's shape. Written by `changelog`, because it
  is the only command holding two captures -- and it therefore says which pair it
  is a diff of, on the page, the way the changelog states its own.
- **Every count is read from the comparisons that already ran.** Not a second
  implementation: if it disagrees with the changelog, the changelog is right and
  that is a defect.
- **A picture with no name is still new.** 73 of this patch's 79 new assets have
  no repository behind them, so a `new/` listing only named things would hide 92%
  of a patch's art. The internal name is shown where there is no display name --
  it is unique, and it is what the game's own code calls the file.
- **A directory of copies, not a manifest of links.** 74 pictures, 269,110 bytes,
  replaced whole each capture. A manifest is cheaper and needs something to open
  it; copies are what "go and look" means.
- **`new/images/` is gitignored.** The maintainer, 2026-08-30: *"I dont think its
  fine to have the images freely accessable on github."* `index.md` and
  `new.json` are tracked and carry every name, count and size; the links into
  `new/images/` work on a checkout and are said on the page to be local. A dead
  link nobody was warned about is the failure; a stated one is not.
- **Sprites are reported as an answer, not as an empty list.** 1.20c brought one
  new `sprite-*` asset and it is `Scenery3`; monster sheets are the `sprite-2-*`
  family and this patch brought none. Listing only the sheets that cut cleanly
  would hide a monster sitting one override line away, so the section says how
  many arrived, how many produced animations, and how many did not.

**190. A report names the pair it was asked about, not the one its inputs remember.**
- `sections-diff 1.20b 1.20c` printed `Sections: 1.20a -> 1.20c`. `diff_manifests`
  built its result from `old["version"]` inside each manifest -- the provenance
  string -- where the other three comparisons all take `old_version=` and
  `new_version=` arguments. **The comparison was right and the name was wrong**,
  which is the more dangerous half: a reader has no way to detect it.
- Checked all four; it was the only one.
- **And the wrong label is not always another label.**
  `generated/sections/1.20a/_manifest.json` records its version as
  `25daf0ee63c5`, a bundle hash, so the same defect reached `changelog.md`'s
  section 1 as `Sections: f189f5ea7665 -> 9772dd7f002f` under a page headed
  `1.20b -> 1.20c`. Two names for one comparison, on one page.
- Provenance is a property of an artefact and stays available as one. The
  changelog index already has a column for it; it is not the report's title.

**191. `bundle_for` asks the archive even when nothing was named.**
- Bare `logic` resolved the *installed* build, named it by its hash, and then
  looked for `generated/sections/9772dd7f002f`, which nothing writes. Its error
  then suggested `extract --version 9772dd7f002f`, **which would have created
  that directory and made the mess permanent** -- the suggestion was worse than
  the failure.
- One clause: `resolve(archive, label) if label is not None else (None, ...)`
  never asked. Decision 172's Rule 4 was implemented in five commands of six
  because the sixth took a different route to the same question.
- The fallback to the installed build stays, for a label the archive does not
  hold. What goes is reaching it *by default*.

---

## The pseudocode is drawn in its kinds (Task A49, 2026-08-30)

**201. One classifier, three renderers.** `logic/highlight.py` answers *what is
this token* and nothing about how it is drawn; the written pages, the changelog
and the app's rule browser all consume the same :class:`Kind` values, and the
terminal consumes them as ANSI.
- **A borrowed highlighter could not have done it.** Pygments and highlight.js
  lex a language; this corpus is not one. `then` is on 394 lines by decision 62,
  `is not set` on 80 by decision 65, and an index annotation on 118. A Python
  lexer colours none of them and would have to be told to leave them alone.
- **It starts from `logic/tokens.py`, which already existed** and which six
  modules import. The work was a kind per token, not a tokeniser -- a dotted
  path already came out as one token, a quoted string already came out whole.
- **Two classifiers would disagree and nothing would fail.** Decision 150 learned
  this on `canonical.mask`; the app's page script is where a second one would
  have gone, so the payload carries `formula_html` built on the server instead.
- Measured on 1.20c: **94.4% of identifier tokens get a kind.** The rest are the
  game's own parameter letters (`t` 1,907 sites, `i`, `s`) and engine residue
  (`ActorEvents_20`, `gameAttributes`, `_GenINFO`), and **a kind it cannot name
  renders plain** -- decision 22 applied to a colour.

**202. No fence anywhere, on any surface.** The rule pages moved from a
` ``` ` fence to a `<pre>`, which is what the changelog already used.
- A fence renders nothing inside it, so a fenced rule can be code or it can be
  highlighted and **not both** -- and making the same choice on the changelog
  would have cost Task A45's marking, which is the content there.
- `<pre>` escapes `<`, `>` and `&` and leaves the build's own text alone, so
  nothing reopens the escaping the fence was avoiding.
- The maintainer reads these locally, so the one argument for a fence -- that
  GitHub highlights one server-side while stripping `style` -- does not apply.

**203. The changelog draws the change and what the change is made of, in one
block.** Shown as three rendered options on the real `Sailing.md`; the maintainer
chose both-in-one-block and then **"bold is not enough to distinguish it here"**,
which was right: bold stops being findable the moment every other token has a
colour.
- **Three devices, chosen after seeing five rendered:** everything unmarked steps
  back to 55% *across the whole block*, a marked run takes a translucent wash,
  and a line holding a mark takes a coloured gutter. The maintainer's own
  wording: *"The rest recedes, a tint and stripe. Make the tint much less
  opaque."*
- **The wash is `rgba` and not a flat tint.** The file carries no media query and
  cannot know whether it will be opened on a white ground or a dark one; an alpha
  over the reader's own background is right on both.
- **The gutter is `inline-block`, not `block`.** Inside a `<pre>` a block-level
  line takes its break from the box *and* from the newline after it in the file,
  and the rule comes out double-spaced. Inline-block draws the border full height
  and lets the file keep one source line per line of rule.
- **The marking is untouched underneath all of it.** `<b>`, `<s>` and `<i>` still
  carry added, removed and changed; stripped of every `style`, the block is
  character for character what it said before. That was rendered and checked, not
  asserted.
- **The line is classified whole and then cut at the marks.** A mark covers a
  slice and does not respect a token -- half of `cache.DNSM.SailzCR` can sit
  inside a changed run -- so a run classified on its own would see
  `cache.DNSM.Sai` and call it nothing.
- **The wash carries no text colour.** Painting a marked run's unnamed pieces --
  the game's own `t` and `i` -- the mark's colour would say they were a kind they
  are not.

**204. Nothing depends on hue.** Every kind is redundant with the text it covers:
`save.`, `cache.` and `CustomLists.` are spelled out on every read (decision 65 B
rejected dropping the prefix, and this is a second reason it was right), a string
carries its quotes, `then` is the word *then*. Two kinds take no hue at all --
an annotation is drawn by weight, `ours` by slant -- and the marking is emphasis
before it is colour. **Three data roots in three hues makes this sharper rather
than looser**: with colour removed the three are still three words.

**205. A clicked table read lands on its section, never on a repository.**
`/data?version=<label>&section=<name>` lists the repositories built from that
section.
- **A section is not always one repository.** Measured on 1.20c: 84 distinct
  `CustomLists`/`CustomMaps` names over 609 reads, 76 reaching a repository and
  **591 reads becoming links**; of those, **ten sections have two or three
  repositories and cover 158 reads**. `Research` is `ButtonTaskRepo`, `SushiRepo`
  and `SushiStationUpgradeRepo`. Picking one is decision 22 wearing a hyperlink.
- It degrades rather than branching: one repository is a list of one, and the
  page opens on it.
- **The mapping is `crossref.repository_sections` read backwards**, not a second
  one, so a repository that appears on one side appears on the other.
- **The eight sections nothing is built from get no link.** The page says which of
  *"nothing reads this"* and *"you did not ask"* it is showing, because they are
  different answers.
- `save.` and `cache.` are deliberately not linked: a save slot's destination is
  the atlas, where almost nothing is confirmed, and the cache has no destination.

**206. The code kinds live beside the app's own tokens, not in a palette of
their own.** Ten `--tok-*` values in `base.html`'s existing block, so one theme
switch still moves everything. Eight hues were needed and the app's existing
eight held six that are free of meaning inside a block of code -- `--danger`
says *this command destroys something*, not *this is a string*.

**212. A name nobody has confirmed recedes; a confirmed one does not.**
*(Corrects 201's single `annotation` kind.)* The maintainer, reading
`save.Meals[0 ?Meal levels]`: *"was meant to be grey, like the # comments"*.
- Drawn as bold full ink, **the least certain thing in a read was the loudest
  thing on the line**, which says the opposite of what it means. `?Meal levels`
  now takes the comment grey, because a note in the margin is what it is.
- **Two kinds, not one greyed.** A confirmed `[71 = Dungeon XP]` is the payoff of
  decision 21's whole annotation system and stays drawn to be read; greying it
  would bury the fact the atlas paid for. `PROPOSAL` covers the proposed slot and
  the proposed input name `floor(?ninja)` alike -- the same claim, so the same
  weight.
- The proposal keeps the grey but **not the comment's italic**: a name inside a
  subscript is part of the expression, where a `#` note is a trailing clause.
- **It survives stripping now, and did not before.** With `style` gone the
  confirmed and proposed names had been identical; the confirmed/proposed
  distinction is now carried twice, by the `=`/`?` marker and by weight.

**213. Colour on the written rule pages is opt-in, and the source is why.**
*(Revises 202, which took the fence off every surface.)* The maintainer, after
reading the regenerated export: *"the source markdown is essentially
unreadable"*.
- **These pages are read as text as well as rendered** -- grepped, opened in an
  editor, read in a diff -- and a `<span style>` per token takes the 57 of them
  from **644,135 characters to 4,037,577**, longest line **984 to 6,921**.
  Measured both ways on 1.20c.
- So `logic --markdown` writes a fence, and `--colour` asks for the `<pre>`.
  Opt-in matches `--with-proposals`: default output is unchanged, and the flag
  says what it costs.
- **202's reasoning was right about the changelog and wrong to generalise.** A
  fence renders no emphasis, and the changelog's marking *is* its content -- so
  it keeps `<pre>` unconditionally. A rule page has no marking to protect, so
  the trade there is colour against a readable source, and that is a different
  trade.
- **Nothing else moves.** The app draws these rules in their kinds whatever the
  flag says: it has a stylesheet, so it pays none of this cost. `_rules.json` is
  byte-identical between the two modes -- checked, not assumed -- so the flag
  cannot reach the archive or the diff.
- Every pipeline caller (`store/update.py`, `store/rederive.py`, `cli/sweep.py`)
  takes the default, so a capture is never affected by it.

**214. The plain fence is tagged `python`, and the changelog gets the same
toggle but keeps its `<pre>`.** *(Extends 213.)*
- **A rule page's fence says `python`.** GitHub strips the `style` a `<pre>`
  carries and highlights a tagged fence server-side, so tagging it buys colour
  on the one surface where the `<pre>` bought none, and costs the file nothing.
  A Python lexer is wrong exactly where decisions 62, 65 and 21 made this
  deliberately not Python -- `then` as a name, `is not set` as three words,
  `[71 = Dungeon XP]` as arithmetic, `?name` as a stray operator -- which is
  **763 of 13,744 lines**. Right on 94% for free beats grey.
- **The changelog takes `--colour` too, and its plain form is still a `<pre>`.**
  A fence renders no `<b>`, `<s>` or `<i>`, so fencing that surface would not
  make it plainer -- it would delete the marking, which is the only thing the
  page exists to show. Decision 45 is not reopened by a source-size argument.
- What the flag drops there is the spans, the gutter and the wash. Measured on
  1.20c: the changelog pages go from **155,946 characters to 48,278**, longest
  line **1,617 to 164**, with all three marks intact.

---

## The app is worth reading (Task A57, 2026-09-01)

Six phases in one pass: two corrections that survive any layout, the
rearrangement, two that decorate the new structure, and the page that writes it
down. **Numbers are the merge's to assign**; these are reported unnumbered.

**The page's own sentences were wrong twice, and only one way was known.**
`resources.mbs` linked to `/sprites` and `scenes.mbs`/`behaviors.mbs` to
`/assets`; neither is a route, so both anchors answered 404. The second way is
the sentence itself: *"there is no parser for it"* is false for two of the
three -- `extract.resources` decodes `resources.mbs` and `extract.scenes`
decodes `scenes.mbs` -- and the four documents under `reports/` it would have
pointed at are **naming worklists written from a single capture**, which cannot
say what moved between two. No destination among them would have made the
promise true, so there is no link at all.
- What can say is the **section each table decodes into**, which the sections
  comparison at the top of the same page already compares. Measured on
  1.20b -> 1.20d: `_scenes` 160 -> 161, `_resources` 691 either side, and no
  `_behaviors` in either manifest, because nothing reads that file.
- **The counts are read off `SectionDiff` and never recounted**, so the note
  cannot disagree with section 1 six inches above it.
- Rejected: serving `idleonwikibot/reports/` as an eighth route. It would make
  the link resolve and leave the sentence just as false.

**An unchanged byte count is not evidence.** `scene-3.mbs` read *"1,324 bytes
before and 1,324 after"* under a sentence saying it changed, and a reader who
sees one number twice concludes the page is broken. It now reads *"Still 1,324
bytes, so the size did not move and the change is inside"* -- the same fact the
terminal already tells by printing the pair only `if change.size_change`.
Chosen over suppressing it entirely: equal counts say the file was rewritten at
the same length, which is itself news.

**One answer to what order the captures are in.** Four pickers read
`archive.entries()` -- capture order -- while `_default_version` beside them had
already been moved to build order, so every picker listed the two newest builds
at the bottom under `1.00`. Nothing failed, because capture order is a real
order and a list in it looks like a list.
- `views.picker_versions` is now the only answer, and `releases` and
  `version_choices` call it rather than repeating the expression.
- **A test walks the syntax tree of every module under `core/app/` and fails on
  any call to `Archive.entries()`**, so a fifth picker is caught before anybody
  opens it. Matched in the tree and not in the text, so `_default_version`'s
  docstring can still quote the defect. The front page's count moved to the
  ordered list too, which is the same number and makes the rule absolute.
- **No version comparator.** The developer renumbered, so `1.19` is newer than
  `2.35`; a label sort looks right only because no `2.x` capture exists.

**The changelog index renders from `result`; `body` is left to the CLI.** All
four comparisons -- `SectionDiff`, `ExportDiff` through `PatchPages`,
`LogicDiff`, `AssetDiff`. `changelog 1.20b 1.20d` is byte-identical to the run
captured before the task, and 16 of 165 repositories before and after.
- **The art section and the redrawn side-by-sides are one section.** They
  listed the same thirty files twice, once flattened and once as pictures.

**A repository's page is two columns, because new and changed are different
news.** `Changed` on the left, `New` then `Gone` on the right; each entity a
card that folds, titled by the game's name with the id beside it; the old value
struck through; a side a line has no value on is not drawn, so a new row reads
`Sell price: -> 1`.
- **The terminal and the written page keep the interleave.** There the game's
  own row order is what a reader follows, and three passes down one column of
  text is three chances to lose their place. `RowLine.groups` and
  `PatchPages.by_category` are properties on the structure rather than template
  logic: what a field is called and what it sits inside are the same fact.
- **Open under ten in that column, folded above.** Fourteen of this pair's
  sixteen pages open fully; `AssetRepo` (79 new) and `ArmoryUpgradeRepo` (29
  changed) fold. A folded card carries its field count, so folding hides
  nothing -- it leaves it unopened.
- **Categories are tabs**, radio inputs with their labels pulled up by `order`.
  No script, and no rule in the stylesheet knows a category's name, so seven
  categories and a hundred cost the same.

**A nested field is opened three containers deep and no further, and the limit
was measured before it was chosen.** Over every changed field of four adjacent
capture pairs -- **6,570 of them: 6,532 scalars, 5 one container deep, 31 two,
and exactly 2 reach three**, both of them `EnemyRepo.drops`. So `VALUE_DEPTH = 3`
opens everything the archive holds and refuses the level below; a container
still unopened at the cap prints as the value it is.
- The gap was a **list element one side only has**: `{"item": "Coral5",
  "chance": 2e-09, "quantity": 1, "kind": "Item", "q...` -- the whole element
  cut mid-key, because there is nothing to compare it against. Its own fields
  travel with the line as `FieldLine.inside`, which is decision 165's argument
  about a new row, one level down.
- **The app draws them and the terminal does not**, which is what keeps `body`
  byte-identical. Rejected with its cost stated: expanding for all three
  renderers, which is truer to one-structure-three-renderers and makes
  `changelog` stop matching the run before it.

**The rule extract is highlighted by the classifier the rule browser uses, and
the three colour systems are settled by being three languages.**
- What moved is weight, slant, strikethrough, a wash and a gutter, and
  **carries no text colour**; what a token is owns the colour of the text; a
  changed pixel is on the picture. That meant taking `color: var(--safe)` off
  `.marked-rule .added` and `color: var(--danger)` off `.changed`. With those
  gone, *added* is not something a token could also be, so a green `cache.`
  read cannot be misread as an added line. Decision 203 reached the same place
  on the written page.
- **No second classifier**, per decision 201: `views.marked_rule_html` runs on
  the server. The line is classified whole and then cut at the marks, never the
  other way round.
- A table read in the extract links where the rule browser links it, through
  the same `_section_destination`. Two surfaces drawing one rule that reached
  different places would be two answers to where a section lives.

**A key generated from `Kind`, folded, on the two pages that draw a rule.**
Seventeen rows in the enum's own order; each swatch is its sample put through
the same classifier, so a colour is never named twice, and `KIND_WORDS[kind]`
raises if a member arrives undescribed -- a key listing sixteen of seventeen
teaches a reader that the seventeenth means nothing. Rejected: a `/key` route
(the key is then a lost scroll position away from the rule that raised the
question) and including it from `base.html` (the data browser draws no code).

**A third pane, painting every changed pixel flat.** Shown as three rendered
options on five real pairs; highlighted pixels chosen over a heat overlay and
old-under-new. **Shading by distance is what a reader reaches for and it is
backwards**: it draws a one-shade change faintly, and a one-shade change is the
one nobody can see any other way. `sprite-32-0.png` moved **134 pixels in a
390x650 sheet**; how much moved is said in words underneath, where a number
belongs.
- **Both sides go onto the same fixed light plate before anything is
  compared.** The art is RGBA cut against nothing and a PNG encoder may put
  anything in the colour channels under a transparent pixel, so comparing them
  raw reports thousands of differences nobody can see. A real alpha change
  still counts, because a pixel that stopped being transparent lets a different
  amount of plate through. **The plate is not themed** -- decision 186's reason
  again: a themed one would make two pictures differ in light mode and agree in
  dark.
- **The largest of the three channels, never their luminance.** `convert("L")`
  weights red at 0.299, so a pixel whose red moved by one rounds to nothing and
  the change vanishes silently. Found by a test; on real data it is **2,955
  more changed pixels on `WheelPrizes.png` alone**, 39,558 -> 42,513.
- **A resized pair is refused.** `font-734.png`, 970x1274 -> 1024x1348, is one
  redrawn picture in nineteen and it must not be the one that lies: stretching
  one side draws a difference across the whole picture, and a diff wrong
  everywhere is worse than none because it looks like an answer.
- `/diff/<old>/<new>.png` is a new route, chosen over inline `data:` URIs --
  eighteen pictures inside one document is about 1.5 MB of base64 that nothing
  can cache. The comparison costs **0.24s across all 23 pairs against a 2.66s
  page build**, so the count is computed at page build and the picture on
  request. A resized pair asked for directly answers **409, not 404**: nothing
  is missing, and what cannot be done is laying one over the other.

**`docs/app.md`, written last so it describes what exists.** Every route the
server answers, both directions checked **by a test** that reads the routing
chain out of the syntax tree and the doc's table out of its rows -- the
argument `commands --write` settles by generating its page, applied to a page
that cannot be generated.
- **Every command line in it was run and every sample is pasted from a run.**
  The startup banner is described rather than pasted, because the only sample
  of it carries a checkout path -- decision 178's rule that a committed page
  does not hold somebody's home directory.
- **No new README under `overrides/`.** The brief expected three;
  `overrides/README.md` already covers all five folders in the register the
  brief points at as the target, and its own stale table is the argument
  against a sixth copy of a fact.
- **`overrides/README.md`'s `WRITTEN BY CODE` table had gone stale and is
  corrected here.** It said *"Three places say yes"*; measured 2026-09-01,
  **93 of 93 files carry the header and 69 say yes** -- Tasks A55 and A56 added
  `naming --write-proposals` writers to `save_indexes/` (37),
  `section_indexes/` (28), `asset_families` and `logic_inputs` after it was
  written.
- **Do not generalise per folder, and the evidence is inside one folder of
  three**: `sprites/sprite_grids.toml` says yes, `sprite_groups.toml` and
  `sprite_sheets.toml` say no. A rule about the folder would be wrong about two
  files in three.

**What keeps `docs/app.md` true next time.** The route table is tested in both
directions, so a route added or withdrawn fails a test rather than leaving a
paragraph behind. Everything else in the page is a *claim about behaviour* --
what a page says with an empty archive, which two pages write, what a folded
card carries -- and each is held by a test one of the phases above added. The
numbers in it are dated and sourced: 1,069 rules and the review tallies are
1.20d's, so a reader who re-measures gets a different figure rather than a
wrong one. **What the page deliberately does not carry is a per-folder table of
`overrides/`**: that is `overrides/README.md`'s, and the page sends the reader
to the file's own header instead, which is right for all 93 whatever any table
says.
