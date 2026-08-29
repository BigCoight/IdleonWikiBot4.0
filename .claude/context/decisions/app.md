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
  for Task 09, not a rendering one.
- `RowStyle` carries the field and applies 22's guard: **a name that is the key
  spelled back is not a name.**

**Many rows saying one thing are said once, and counted.** (Task 33)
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
  `overrides/versions.toml` is written oldest first and `record` appends, so **its
  file order is the build order.** `Archive.in_build_order` reads it.
- A capture the table has never named **sorts after everything it has**, because it
  has no place in the sequence until somebody gives it one.
