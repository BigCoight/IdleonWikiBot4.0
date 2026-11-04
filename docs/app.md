# The local app

A local web app over the archive. It shows what a patch changed, lets you read
the deciphered rules -- 1,069 of them on 1.20d -- and the exported rows, decide
the names nobody has confirmed, run the project's own commands as background
jobs with a live progress bar, and commit what changed.

**To work through an update in it, read [maintaining.md](maintaining.md)**: the
task-ordered guide to these pages, with worked examples on 1.22. Each page
below links to its section there.

It is a *view*: every page calls the same functions the CLI calls, and nothing
in it recomputes game data. What writes is named below: a command run as a job,
a review decision, a label or capture save, and a commit.

**No page waits on work.** Anything that takes more than a moment -- a command,
a label save's check, the touched tests, a push -- runs as a job, and the
request that asks for it answers at once. What a page reads that takes seconds
the first time -- a build's bundle parsed for `/capture`, a section's column
evidence for `/label`, a build's rules laid out for `/rules` -- is made once in
the background and kept: until it is ready the page says *Preparing* and
reloads itself. Navigation is grouped by task:
**Update**, **Data**, **Facts**, **Wiki** (the `wiki-*` commands) and
**Tools** (Commands, Jobs, Commit).

## Starting it

```bash
python -m idleonwikibot app
```

That serves `./archive` on <http://127.0.0.1:8000/> and opens a browser tab. It
prints the archive it is serving and the URL, then waits for Ctrl+C.

Three flags, and no more:

```bash
python -m idleonwikibot app --help
```

```
usage: idleonwikibot app [-h] [--port PORT] [--no-browser]
                         [--archive-root ARCHIVE_ROOT]

options:
  -h, --help            show this help message and exit
  --port PORT           Where to listen.
  --no-browser          Do not open a browser tab automatically.
  --archive-root ARCHIVE_ROOT
                        The version archive. Holds one directory per capture,
                        plus the content-addressed image store.
```

It listens on **localhost only**. There is no authentication and none is
wanted: `/commands` can start a subprocess, and the reason that is safe is that
nothing off this machine can reach it.

## With an empty archive

Every page is a view over captures, so most of them have nothing to say until
there is one. None of them pretends otherwise: a page whose input is not made
yet says what is missing and offers the command that makes it as a button.
Driven against an archive directory with nothing in it:

| Page | | What it says |
| --- | --- | --- |
| `/` | 200 | *"Nothing is captured yet."* — and why the first capture matters: Steam overwrites the bundle in place, so the archive is the only copy there will ever be of an old build. A **Run update** button. |
| `/commands` | 200 | The whole command surface. It reads the argument parser, not the archive, so it works before anything exists. |
| `/jobs`, `/commit` | 200 | Nothing running; the checkout's changes. Neither reads the archive. |
| `/api/jobs` | 200 | `{"current": null, "waiting": [], "held": []}` |
| `/changelog` | 200 | *Not made yet*: *"The archive holds 0 capture(s) and a changelog compares two."* — **Run `update`**. |
| `/rules` | 200 | *Not made yet*: *"No capture in the archive holds rules.json. It is written by: `python -m idleonwikibot logic --version <a version> --markdown`"* — **Run `logic`**. |
| `/data`, `/label` | 200 | *Not made yet*: *"No capture in the archive holds data.json. It is written by: `python -m idleonwikibot export --version <a version>`"* — **Run `export`** / **Run `extract`**. |
| `/review` | 200 | *Not made yet*: *"No capture in the archive holds rules.json."* — **Run `naming`**. |

**A 404 means nothing answers at that address** -- an unknown label, an unknown
command, a mistyped path -- and its page says which, with a way back. A page
that exists but whose input is not made yet is a 200 and says what makes it: a
comparison that could not be made and an address that is wrong are different
answers. A route that raises answers 500 with a page naming the error; the
traceback goes to the terminal running the app. `tests/test_app_crawl.py`
starts the app on a one-build archive and on an empty one, follows every link
and form target from every page, and fails on any 404, any 5xx, or any
response over 2 seconds.

**`/review` needs more than a capture.** It reads the archived bundle *and* the
extracted sections for that build, so a capture whose `generated/sections/<label>/`
has been cleared raises rather than answering — the error names `extract` and
the label to run it under. It is the one page whose inputs are not all inside
`archive/`.

## The pages

### The front page — `/`

Whether the build Steam has installed is already captured, and every capture
grouped by release. The grouping is the game's own: each hotfix's bundle states
its base version, so `1.20`, `1.20a` and `1.20b` really are three builds of one
release rather than three rows that look alike.

### The changelog — `/changelog`

Guide: [reading what changed](maintaining.md#read-whats-new-and-what-changed).

What one patch did, as four comparisons: the sections the bundle gained or
lost, the rows and fields that moved, the rules that changed, and the art.
Pick two captures with the two pickers at the top; they are in **build order,
newest first**, which is not the order the archive captured them in.

The data comparison splits into a page per repository and the logic comparison
into a page per function, at `/changelog/<kind>/<slug>` — one subject per page,
the shape the wiki's own patch pages take. A page exists exactly when something
changed, so asking for one that does not answers 404.

**A pair's comparison is built once, by a job, and kept.** The first visit to a
pair shows a progress bar while `changelog <old> <new> --no-markdown
--app-cache` runs (24 s on 1.21 to 1.22, after the builds are re-derived);
it keeps the comparison under `generated/cache/app-pages/`, keyed by the two
bundles' hashes, the comparison's mode and this code's format and renderer
versions. Every later visit, and every page of the pair, reads it: 0.1 to
0.2 s measured.

On a repository's page: two columns, because a row a patch added and a row it
changed are different news. Each entity folds, titled by the name the game
gives it with the internal id beside it. A field whose value is a container is
opened — a monster's drop table shows the one drop that moved, not all nine.

On a function's page: what each changed rule now says, and the whole rule
printed underneath with the changed parts marked where they sit. A bullet
cannot say *where* without inventing a place, so printing the rule means none
has to. The rule is drawn in its kinds by the same classifier the rule browser
uses, and there is a folded key at the bottom of the page saying what every
colour means.

Under the art comparison, each redrawn file is titled by its name with its two
pictures underneath and a third pane showing which pixels changed. **A pair
that is not the same size gets no third pane and says so** — stretching one
side to match would draw a difference across the whole picture, which is a
wrong answer that looks like an answer.

### The rule browser — `/rules`

Guide: [finding the code to capture](maintaining.md#find-the-code).

Every deciphered rule of one capture, searchable by name, formula, what it
calls and what it reads. Search and filtering happen in the browser: the page
is handed its own data once, so typing does not go to the server.

A table read the rules make — `CustomLists.Research` — is a link to the
repositories built from that section. It links to the *section* and never to
one of its repositories, because a section is not always one repository and
picking one would be a confident wrong answer in the one form a reader goes and
checks.

### The handler browser — `/handlers`

Guide: [naming columns from the code that reads them](maintaining.md#name-and-type-the-columns-from-the-evidence).

What the game does when something happens -- a screen drawn, a purchase made, a
scene set up -- wherever that code reads a shipped table, on the rule browser's
page. Beside the rules and never among them: a handler computes no answer and
no check runs it. Each lists the table columns it reads as `Section[column]`,
`*` for a computed index, and the search covers them, so `TaskShopDesc[*][*][5]`
finds the code that reads that column.

Handlers are not archived. They are re-derived from the archived bundle by
`python -m idleonwikibot logic --version <label> --markdown`, which writes
`generated/exported/<label>/logic/_handlers.json`; the page offers the captures
that have one, and says which command writes it for one that does not.

### The data browser — `/data`

Guide: [finding things](maintaining.md#5-finding-things-find-and-catalogue).

One capture's exported rows, a repository at a time, up to 500 at once with
sticky headers. Beside each repository, the rules that read a section it is
built from.

### The review queue — `/review`

**The only page that writes.** Every name nobody has confirmed, worst first,
with the evidence that produced it beside the score rather than behind a click:
the decision is made on what the routes actually saw, and a number on its own
is not that.

Confirming or rejecting a row writes one line into a hand-maintained TOML under
`overrides/`, and says which file. Nothing else on this page changes anything.

Above the queue is the split per subject, which is the honest shape of the gap.
On 1.20d:

| Subject | Rows | Confirmed | Proposed | Nothing reaches |
| --- | ---: | ---: | ---: | ---: |
| save slot | 2,862 | 0 | 1,952 | 910 |
| section index | 500 | 84 | 347 | 69 |
| slot span | 207 | 3 | 10 | 194 |
| rule input | 600 | 0 | 433 | 167 |
| asset family | 354 | 36 | 28 | 290 |
| dispatch function | 236 | 56 | 0 | 180 |
| unread table | 136 | 0 | 4 | 132 |

**1,942 of 4,895 rows are reached by no route at all.** That column is the
ceiling rather than a silence: it counts the things nothing this project does
can name, and it is printed so nobody mistakes a gap for an answer.

Building the table parses the whole bundle and walks the corpus, which is most
of a minute, so the first request for a label is slow and every later one is
not. A bundle for a label cannot change, so keeping the built table is keeping
a fact rather than caching a guess.

### Update day — `/report`

Guide: [update day](maintaining.md#1-update-day).

One build's update page, and the front page while an update is due (a game is
installed whose build is not captured: **Run update**) or half done (the newest
build has a publish step not ticked).

- **The checklist**: captured, new tables labelled or set aside, facts
  captured, changelog published, subjects published, images uploaded,
  committed. The first four and the last are measured on every draw (the
  archive, `not_yet_read.json`, the fact histories, `git status`); the three
  publishes are ticked by the run that did them, or by hand, and kept in
  `generated/updates/<label>/checklist.json`. A publish that was not needed is
  ticked by hand; until all three are ticked the front page opens here.
- **What broke**: facts that refused or were read before and refuse now
  (linked to `/facts/code`), repositories that failed, repositories with a new
  problem (linked to Data).
- **What's new**: new tables (linked to Label), new columns (Label, and a
  question for the developer), new code-held data (linked to Capture, and to
  `new-fact`).
- **What changed**: the changelog's comparisons, every repository whose rows
  moved (linked to its changelog page), every fact whose value changed in its
  history, and the wiki subjects whose data page differs from the live wiki
  (**Check against the wiki** runs `wiki-publish --batch subjects`).
- **Publish to the wiki**: per batch -- changelog, subjects, images -- Plan,
  Sandbox pass, and Publish. Publish shows each page and the sandbox change
  list, and runs only with the batch typed back; see `wiki-publish` in
  [maintaining](maintaining.md#publishing-from-the-app).

### Capture a fact — `/capture`

Guide: [a fact from the code](maintaining.md#4-a-fact-from-the-code-capture).

A fact held in the game's code, captured by clicking it. Every rule on
`/rules` and handler on `/handlers` has a **capture** link; code in neither is
opened with `/capture?find=<a string it holds>`, which lists every function
holding that string. The body is drawn from its canonical tree -- aliases
resolved, temporaries gone -- so a click lands on one node exactly; the rule
pages' own text is not changed.

Click a piece of the code, or select across it, and the view offers the
shapes that could read it, each read on the build shown:

- **pieces**: the code as a pattern, its numbers holes. Each hole's name is
  suggested from the nearest string the code gives it and its type from its
  value; tick a literal in or out, rename, change a range, and preview again.
  **Add another piece** keeps the pieces before, for a fact whose values sit in
  several places;
- **threshold chain**: where the code is a chain of `number > input` tests, the
  chain run over its input.

An offer whose values a declared fact already holds says so. **Save** writes
`idleonwikibot/facts/<place>/<name>.py` and `tests/test_fact_<name>.py` into
this checkout, refusing a taken name or a file in the way. The bundle is parsed
once per build and kept while the app runs, so only the first click waits.

### Facts — `/facts`

Guide: [keeping facts healthy](maintaining.md#6-keeping-facts-healthy-facts).

Every fact's value on every archived build, as `facts-history` last wrote it:
the builds read, the builds refused after reading, and the builds whose value
changed. A fact's own page shows its builds as runs of one value each.

### Not yet read — `/not-yet-read/tables` and `/not-yet-read/code`

Guide: [working the lists](maintaining.md#2-working-the-not-yet-read-lists).

What a build holds that the bot does not read, from `not_yet_read.json` beside
its export. `update` writes it; `not-yet-read --version <label>` writes it again
after a repository or fact is added. `?new=1` keeps only what is new against
the build before.

- **Tables**: sections no repository reads; columns the game's handlers read in
  a section a repository reads, where no repository reads that column; and
  exported columns whose name is still a proposal. A repository's reads are
  recorded while it builds, so a column read in code counts as much as one
  declared on a model.
- **Code**: literal data in rules and handlers that no fact reads -- arrays,
  packed number strings, threshold chains, constant rules, runs of strings --
  most literals first. A fact has read a structure when its reader sliced the
  literals and its record keeps their values; lists of screen positions are set
  aside and counted.

Each entry links to its section on `/data` and its readers on `/handlers` and
`/rules`, which open already searching for the name.

On 1.22, against 1.21: 115 tables, 15 columns, 25 unnamed columns and 179
code entries, 37 of them new; 93 structures read by a fact and 23 lists of
screen positions set aside. Of the code list's top 20, 5 are not data
(a tutorial's text, sprite names, a skill-name mapping, dialogue, a
character-creation grade).

### Commands — `/commands`

Guide: [running `update`](maintaining.md#run-update).

Every command the CLI has, with a form per command generated from the argument
parser itself. A command added to `cli/` gets a form the day it lands, carrying
the help text `--help` prints — there is no second list to keep in step.

**Every command runs as a job.** A command with nothing to fill in and nothing
to confirm runs straight from its button on `/commands`; the rest open their
form. The form shows the exact `argv` the job runs, so what the app runs is
provably what you would have typed. Anything that reaches `archive/` asks you
to type the capture's own label back, because typing `1.21` is an act about
that capture where clicking OK is an act about nothing. The `wiki-*` commands
are listed under their own heading, and still ask for typed confirmation:
most of them write to the live wiki.

**Three commands are withheld and the page says why rather than hiding them:**
`archive forget` (the archive is the only directory with no second copy),
`release` (it commits to git on `main`), and `app` (it is this server). The
terminal still runs all three.

The rest are tiered by worst-case cost — `reads`, `writes-generated`,
`writes-archive` — in three colours, because the difference between a command
that prints and one that touches `archive/` is the one distinction on that page
that matters.

### The labelling screen — `/label`

Guide: [a game table into a repository](maintaining.md#3-a-game-table-into-a-repository-label).

A game table into a repository, by clicking. `/label` lists every row-shaped
section of a build and which repositories read each, the ones nothing reads
first; `?section=` opens one as a grid, `?repo=` opens an existing repository
already labelled. It reads `generated/sections/<label>/`, which a capture does
not hold, so a build has to be extracted for the screen to open it.

Under each column: its values and their counts, a **suggested type with its
evidence** (*"all 18 values are whole numbers, 4 to 65"*), the repositories
whose keys its values are, and the game's handlers that read it. A suggestion
is applied only by its button. Where nothing settles a type the screen says
why, and the column is marked *asked* for the developer's question list. Links
are suggested only from repositories keyed by names: a column of small numbers
is 100% keys of every repository keyed by position, so those are listed with
their share and not suggested. The handlers come from
`exported/<label>/logic/_handlers.json`, which `logic --markdown` writes.

**Preview** shows every file the save would change as a diff, the rows it
would export and the TypeScript interface. **Save** writes the model, the
repository and a test for a new table; for an existing one it rewrites only
the field lines that changed and keeps a hand-written `build()` as written. A
rename is recorded in `overrides/names/renamed.toml` and follows the field's
`bonus_fields.toml` path; code elsewhere that reads the old name is listed, not
rewritten. Then it checks what it wrote, as a job the page follows, each step
in its own process: `ruff`, `mypy` over the written files and those readers,
the new test, an `export --only` of the repository, and the wiki data pages of
any subject that reads it. The written files are then listed on `/commit`.

### Jobs — `/jobs`

Every long action is a job, run in its own subprocess, one at a time. A job
asked for while another runs **waits in a queue**, and the page says what it
waits behind. **`update` never waits**: it is refused while anything runs or
waits, naming it, because an `update` that started later than it was asked for
could read a Steam install that changed in the meantime.

A job's page shows a **bar** for how far it is -- *stage 3 of 10: exporting,
61 / 150 repositories* -- a **Cancel** button, which ends the command and every
process it started, and its **output** as it arrives. Leaving the page does not
stop the job, and coming back follows it again from its first line; the strip at
the foot of every page shows what is running wherever it was started.

Each job's whole output is kept in `generated/jobs/<YYYYmmdd-HHMMSS>-<title>.log`,
and the **newest 100 logs** are kept; older ones are removed when a job starts.
Each finished job adds a line to `generated/runs.jsonl` naming its log and how
it ended: `done`, `failed` or `cancelled`.

**How a command reports progress.** Through `core.cli.progress`, the one hook:

```python
progress.stages(*STAGES)                 # once: the stages, in order
progress.stage("exporting")              # a declared stage starts
progress.note("no packed asset blob")    # a message; never shown as the stage
count = progress.counter("repositories") # a (done, total, name) callback
```

At a terminal these print what they always printed. Run as a job, each report
also prints one `@@progress {...}` line that the app reads and keeps out of the
log. `update`, `extract`, `export`, `images`, `sprites`, `logic --markdown`,
`facts-history` and `not-yet-read` report through it; a command that does not
shows its output with a bar that moves without claiming a number.

### Commit — `/commit`

What changed in this checkout since the last commit: **every changed file with
its diff**, each ticked except paths under `.claude/`. Opening the page runs
the **touched tests** as a job -- the changed `tests/test_*.py` files and every
test file that names a changed module -- and **Commit** waits for them; if any
failed it asks a second time. Nothing is committed until Commit is pressed,
with the message you write; the commit ends with the line
`Committed-from: app`.

**Push** is a separate button and asks again; it runs as a job. **Undo** takes
back the last commit with `git reset --mixed HEAD~1`, so its changes return to
this page -- only when that commit was made by the app and is on no remote
branch. The page refuses on a detached HEAD or during a merge, rebase or
cherry-pick.

### New subject — `/subjects/new`

A wiki subject drafted from repositories, in the Wiki group's menu. Search the
repositories by name or field and **Add** one: its table arrives as
`new-subject` would draft it -- a column per field, a record opened into its
sub-fields, a list of records one column -- with **rows 0 to 4 beside each
column**. Each column is chosen, ordered, renamed and given a kind and the
kind's options (every kind in [adding-a-wiki-table.md](adding-a-wiki-table.md),
typed by `core/wiki/draft_schema.py`); each table its key and options.

**Save draft** keeps the choices in `generated/subject_drafts/<Subject>.json`,
offered again under *Saved drafts*. **Preview** saves them and runs
`wiki-preview <Subject> --draft ... --render ...` as a job: the tables drawn by
the live `Module:GameTable` through `action=parse` with the draft's data page
swapped in, **nothing saved on the wiki**. When it ends the page shows what the
render shows wrong (an error, `<BAD NUMBER>`, `1 in INF`, a leaked `{{`, a
`<pre>`), the pictures the wiki lacks, and the render itself at 375 px and at
desktop width, with the site's `MediaWiki:Timeless.css` and `Mobile.css`.

**Write the subject** writes what `new-subject <Subject> --draft <file>`
writes, through the same function: the subject's module, its test, its notes
page, its `wiki/_pages.json` entry and its row in
[publishing-to-the-wiki.md](publishing-to-the-wiki.md). A file that exists is a
refusal naming it, and nothing is written. The draft is then removed -- the
module is the subject from here -- and the written test runs as a job.
Publishing is not on this page.

## Every route it answers

Fourteen names, and everything under them.

| Route | Method | What it is |
| --- | --- | --- |
| `/` | GET | The front page. |
| `/changelog` | GET | One patch, as four comparisons. `?old=` and `?new=`. |
| `/changelog/<kind>/<slug>` | GET | One repository's or one function's page of that patch. |
| `/rules` | GET | The rule browser. `?version=`, `?q=` to open it searching |
| `/handlers` | GET | The handler browser. `?version=`, `?q=` to open it searching |
| `/data` | GET | The data browser. `?version=`, `?repo=`, `?section=` |
| `/label` | GET | The labelling screen. `?version=`, and `?section=` or `?repo=`; neither lists the sections. |
| `/review` | GET | The review queue. `?version=` |
| `/find` | GET | ([guide](maintaining.md#a-value-you-saw-in-the-game-find)) Find a value anywhere the game keeps one: section cells, rule and handler literals, exported rows, matched also as the game displays it. `?q=`, `?version=` (builds with a search index) |
| `/catalogue` | GET | ([guide](maintaining.md#where-does-x-live-catalogue)) Every repository and fact, searchable by name and description. `?q=` |
| `/catalogue/<name>` | GET | One repository's page: its source, columns and the code that reads each, its health across builds, the wiki pages that read it, its files. `?version=` |
| `/report` | GET | A build's update page: its checklist, what broke, what is new, what changed, and publishing. `?version=` |
| `/update-checklist` | GET | The checklist `update-checklist` wrote for a build, as it wrote it (`.claude/context/updates/<build>-checklist.md`). `?version=` |
| `/not-yet-read/tables` | GET | Tables no repository reads, columns the game reads that no repository exports, and exported columns still unnamed. `?version=`, `?new=1` for this build's new entries only |
| `/not-yet-read/code` | GET | Literal data in the game's rules and handlers that no fact reads. `?version=`, `?new=1` |
| `/capture` | GET | The capture view: a body drawn to click. `?version=`, and `?rule=`, `?handler=`, or `?find=` a string with `?at=` the function holding it |
| `/facts` | GET | Every fact's value over every archived build, as `facts-history` wrote it. `?fact=` for one |
| `/commands` | GET | Every command, with a button each. |
| `/commands/<name>...` | GET | One command's form. |
| `/jobs` | GET | What runs, what waits, what ran since the app started, and recent runs with their logs. |
| `/jobs/<id>` | GET | One job, followed live; a job from before the app started shows its log. |
| `/jobs/<id>/log` | GET | One job's whole log, as plain text. |
| `/commit` | GET | The commit view. |
| `/subjects/new` | GET | The subject builder. |
| `/subjects/rendered/<Subject>` | GET | The draft's last render with the site's styles, as a page of its own for the builder's frames. |
| `/api/subjects/repos` | GET | Every repository with its model's fields, as JSON; 202 while it is prepared. |
| `/api/subjects/repo` | GET | One repository's first-guess table and rows 0 to 4 of each field, as JSON. `?version=`, `?name=`; 202 while it is prepared |
| `/api/subjects/schema` | GET | Every column kind's and table's options, typed, as JSON. |
| `/api/subjects/draft/<Subject>` | GET | A saved draft, as JSON. |
| `/api/subjects/report/<Subject>` | GET | The last render's report: rows, problems, missing pictures. |
| `/api/find` | GET | A search's hits, as JSON. `?q=`, `?version=` |
| `/api/find-row` | GET | The exported row a search hit names, flattened. `?version=`, `?repo=`, `?key=` |
| `/api/rules/<label>` | GET | That capture's rules, as JSON, for the rule browser's own search. |
| `/api/handlers/<label>` | GET | That capture's handlers, as JSON, from its export; none where they were never written. |
| `/api/data/<label>` | GET | That capture's exported rows, as JSON. |
| `/api/data/<label>/links` | GET | Which rules read each repository's sections, all at once. |
| `/api/jobs` | GET | What runs, what waits, and the jobs this process holds, as JSON. Every page asks every two seconds. |
| `/api/jobs/<id>/events` | GET | One job as server-sent events: its lines and progress as they change, ending when the job does. `?from=` a line index; a reconnect resumes from `Last-Event-ID`. |
| `/api/commit` | GET | The commit view's state: the branch, every changed file with its diff, the touched tests, and the last commit. |
| `/api/capture/marks` | GET | Every span a fact reads on a build, with the fact's name: the capture view tints them. `?version=`; 202 while the facts are traced. |
| `/blob/<digest>.png` | GET | One archived picture, unpacked. |
| `/diff/<old>/<new>.png` | GET | The third pane: the newer picture with every changed pixel painted. 409 for a pair that cannot be aligned. |
| `/run` | POST | Queue a command as a job; answers 202 with the job. |
| `/jobs/cancel` | POST | Cancel a waiting job, or end a running one and every process it started. `job=` |
| `/review/decide` | POST | Confirm or reject one name. |
| `/label/rows` | POST | The rows and column analysis one shape reads from a section, as JSON; or why the section is not that shape. |
| `/label/preview` | POST | What saving these labels would write, as JSON; or every reason it cannot. |
| `/label/save` | POST | Write the labelled table's files, and queue their check as a job. |
| `/capture/offer` | POST | The shapes that could read the selected code, each read on the build, as JSON. |
| `/capture/save` | POST | Read the chosen shape again and write the fact's declaration and its test. |
| `/commit` | POST | Commit the ticked files with a message. `{"message": ..., "files": [...]}` |
| `/commit/undo` | POST | Take back the app's last commit, keeping its changes. `{"confirm": "undo"}` |
| `/commit/push` | POST | Push the branch, as a job. `{"confirm": "push"}` |
| `/commit/tests` | POST | Run the touched tests as a job, once per set of changes. `{"start": true}` |
| `/updates/tick` | POST | Tick or untick a publish step of a build's checklist by hand. `{"label": ..., "step": ..., "done": true}` |
| `/questions/add` | POST | File a question on the developer question list. `{"about", "ask", "known", "underived"}` |
| `/subjects/draft` | POST | Save a draft, refused where it cannot make a subject. The draft's JSON |
| `/subjects/preview` | POST | Save a draft and render it as a job (`wiki-preview --draft`); nothing is written to the wiki. The draft's JSON |
| `/subjects/write` | POST | Write the subject a draft makes, as `new-subject --draft` does, and run its test as a job; 409 naming a file in the way. The draft's JSON |

`GET` is everything except those eleven, because everything else reads. Each
POST refuses an empty body, so nothing reached by following a link can run,
commit, push or save anything.

## Filling in what the game does not say

The game ships numbers. It does not ship what most of them mean, and the gap is
where nearly all of this project's hand work goes.

Everything a person works out by hand lives in `idleonwikibot/overrides/*.toml`,
never in Python. Read
[`overrides/README.md`](../idleonwikibot/overrides/README.md) before adding to
it: **which folder a file sits in says what kind of claim it makes**, and an
entry in `names/` has to be evidenced where an entry in `layout/` cannot have
any evidence at all.

**`confirmed` binds and `proposed` does not.** A tool never writes a binding. It
writes a proposal with its evidence beside it, and a person reading that
evidence decides. A confirmed name is used everywhere; a proposed one is shown,
marked as proposed, and reaches the deciphered rules only behind
`logic --with-proposals`, drawn with a `?` rather than an `=`. The review queue
is that decision made one row at a time.

The reason is not caution. **A plausible answer in the wrong place is worse than
a blank, because it looks like somebody decided**: 3.0 forced a crafting level
through an integer type that returned `-1`, and 82 items silently recorded a
crafting level of -1 for as long as anybody was looking.

**Whether a file may be hand-edited is written in that file's own header, and
the answer differs inside one directory.** Look for `WRITTEN BY CODE:` at the
top before you type into one — all 93 files carry the line, and 69 say yes.

```bash
grep -m1 "WRITTEN BY CODE" idleonwikibot/overrides/sprites/sprite_grids.toml
```

```
# WRITTEN BY CODE: yes, by `sprites --check-grids`, and only where you say
```

`sprites/` is three files and only that one is written; `sprite_groups.toml`
and `sprite_sheets.toml` are hand-written only. So there is no rule about the
folder, and reading the folder's name instead of the file's header would be
wrong about two files in three.

## Where everything lives

| | What it is | If you delete it |
| --- | --- | --- |
| `archive/` | One directory per capture, plus the content-addressed picture store. | **Gone for good.** Steam overwrites the bundle in place, so there is no second copy of an old build anywhere. |
| `generated/` | Extracted sections, exports, the changelog, unpacked pictures, re-derived captures. One folder, the main checkout's; a worktree writes only its overlay under `generated/branches/`. | Rebuilt. `extract` and `export` are the two commands that do it. |
| `idleonwikibot/overrides/` | Everything a person worked out by hand. | Hand work lost. See its README. |
| `idleonwikibot/reports/` | Proposals with their evidence, for a person to read. | Rebuilt by the tool named against each file in its README. |

[`docs/architecture.md`](architecture.md) is how the pieces fit together and
why. [`docs/commands.md`](commands.md) is every command and every argument — it
is generated from the argument parser by `commands --write`, which is the one
page here that cannot go stale.
