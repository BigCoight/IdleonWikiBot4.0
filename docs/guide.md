# Using the commands

What each command is for, when to reach for it, the flags that matter, and one
invocation to copy. Every command is `python -m idleonwikibot <name>`, run from
the repository root; there is no install step.

This page is written by hand. [commands.md](commands.md) is generated from the
argument parser and lists **every** argument of every command with its default;
when the two disagree about a flag, that page is right and this one is stale.

Three conventions hold everywhere:

- **`--version` names a build** the way the archive labels it (`1.22`, `1.20d`).
  Omit it and the newest capture is used. A label the archive does not hold warns
  and falls back to the installed build.
- **A pair of builds is two positionals**, older first: `data-diff 1.21 1.22`.
- **Nothing that writes to the wiki or deletes anything acts without a flag
  saying so** (`--upload`, `--delete`, `--run`). Without it the command prints its
  plan and stops.

For the order these run in on a patch, see [workflow.md](workflow.md).

---

## Capture and compare

### `update`

**Patch day, in one command.** Reads the build Steam has installed, extracts
and exports it, files everything in the archive, names the build, and prints
what changed since the previous capture.

Reach for it whenever the game has patched. Running it on a build already
captured costs a hash check and says which capture it is.

- `--version 1.22` -- name the build yourself. Normally unnecessary: the build
  states its own version, and a hotfix of a captured version takes the next
  unused letter (`1.22a`).
- `--force` -- rebuild and re-capture a build that is already archived.
- `--at-the-time` -- compare with the previous capture as it was recorded,
  rather than re-derived with today's code (see [workflow.md](workflow.md)).
- `--strict` -- exit non-zero when the patch changed anything worth looking at.

It ends by writing the update report, which the app shows at `/report`: the
facts that refused, the repositories that failed or have new problems, what
the build holds that nothing reads yet, and the changelog in a line per
comparison. Read that page and work down it.

```bash
python -m idleonwikibot update
```

### `promote-overlay`

Moves the steps a merged branch already ran on a build out of its overlay and
into the shared `generated/`, wherever the code that ran them is the checkout's
own. Run it on the main checkout after the merge; the next `update` runs only
the rest.

- `--version 1.24` -- one build. Omit it for every build the overlay holds a
  run of.
- `--dry-run` -- say what would move, and move nothing.

```bash
python -m idleonwikibot promote-overlay a-merged-branch --dry-run
```

### `facts-history`

Runs every fact on every archived build and keeps what each read, or why it
refused, per build. Two things want a look in what it prints: a fact that
**refuses after reading** on an earlier build has lost code it once matched,
and a **changed value** is a patch that moved something or a reader now
matching other code. The app shows the history at `/facts`.

Only what is missing is read: a build not seen before, or a fact whose
declaration changed. The first run parses every archived bundle once, 54
builds in about 28 minutes, as many at once as cores and free memory allow;
after editing one fact it reads that fact alone. A change to the shared reading
code (`core/extract`) changes every declaration, so the next run reads them all.

```bash
python -m idleonwikibot facts-history
python -m idleonwikibot facts-history --only tiny_cog_roll anvil_point_costs
```

### `not-yet-read`

Lists what a build holds that the bot does not read: tables no repository
reads, columns the game reads that no repository exports, exported columns
still unnamed, and literal data in the game's code that no fact reads. Each
entry says whether it is new against the build before. The app shows the lists
at `/not-yet-read/tables` and `/not-yet-read/code`.

`update` writes them on every capture. Reach for this after adding a repository
or a fact, to see the lists without a new build. It takes a few minutes: it
parses the bundle, runs every fact and builds every repository.

```bash
python -m idleonwikibot not-yet-read --version 1.22
```

### `update-report`

Writes the update report, `update_report.json` beside the build's export, for a
build already captured: `update` stops at "already captured" and writes nothing.
It reads the build's `not_yet_read.json`, compares the build with the one before
it, and does not capture, extract or write wiki pages.

Reach for it when `/report` says no build has a report. Which repositories
failed to build is not kept after the capture, so it lists none and says so.

```bash
python -m idleonwikibot update-report --version 1.22
```

### `update-checklist`

Read-only. Run it straight after `update`: it reads the build, the one before it
and the live wiki, and prints what a worker acts on, in this order: sections,
columns, rules and code the build gained that no repository reads, and the
sections whose row width changed (with the models that read fewer columns than
the section now holds); the facts that read on the previous build and fail on this
one, with the code nearest to them and the pages that read each; every repository
whose rows fall to zero, error or halve, and those whose section grew while their
rows did not; each hidden cap (`Module:HiddenCaps/data.json`) the game has fixed,
moved, reworded or added since the build before; each data page that would change, table by table, with flags for a
change nothing it reads explains; the rows the game renamed and the page moves
they need; the pictures the changed rows name that the wiki lacks, matched to the
build's sprites, with the `wiki-files` call for them; the notes that match no row
on the new build; and, with `--patch-notes`, each line of the pasted notes beside
the words the changelog holds and lacks. The text is also written to
`.claude/context/updates/<build>-checklist.md` and shown in the app at
`/update-checklist?version=<build>`.

- `--offline` -- leave out the parts that read the wiki.
- `--patch-notes FILE` -- the notes, one per line.
- `--json`, `--no-file` -- the findings as JSON; do not write the file.

```bash
python -m idleonwikibot update-checklist --version 1.23 --patch-notes notes.txt
```

### `changelog`

The full report between two captures, read out of the archive: the sections
the bundle gained or lost, the rows and fields that moved, the rules that
changed, the art that was redrawn. Writes the report's pages into the newer
build's export.

Reach for it to rerun a patch's report, or to compare any two captures.

- `--no-markdown` -- print the report and write nothing.
- `--at-the-time` / `--rebuild` -- compare the captures as recorded, or force
  both sides to be re-derived even if a cached re-derivation exists.
- `--no-map-pictures` -- skip drawing the maps that changed, the slow part.

```bash
python -m idleonwikibot changelog 1.21 1.22
```

### `data-diff`

Which rows and fields changed between two builds' exports. Reads the live
`generated/exported/` trees, so both builds must be exported on this machine.

- `--only Sneaking` -- just the repositories whose name contains the text.
- `--names-only` -- rows without their field values.

```bash
python -m idleonwikibot data-diff 1.21 1.22 --only Spelunking
```

### `output-compare`

Proves a restructure: builds a commit's export and `wiki-data` pages in a
detached worktree of its own, beside another commit's (default `main`), and lists
every exported file and data page that differs. Writes only under
`generated/compare/<hash>/<build>/`, and reuses a commit's output on the next run.
The code paths and hashes in `wiki/_reads.json` are not compared. Exits 1 on a
difference.

- `--before <commit>` -- what to compare against.
- `--facts` -- read the build's code facts as each commit declares them first, for a
  change to `facts/` or `core/extract`: from their histories where they hold the
  declaration, the bundle only for the rest.
- `--subject <Name>` -- build only the data pages whose title names it, without the
  export: one subject's proof.

```bash
python -m idleonwikibot output-compare HEAD --before HEAD~1 --version 1.24
python -m idleonwikibot output-compare --subject Caverns
```

### `check`

The worker's loop after a piece of work: ruff and mypy on the files changed since
`main` (or those named), then one pytest run holding the guard suite and only the
test files that import a changed module, naming the five slowest. Each step says how
long it took (about 20 seconds for a change reaching a few test files). Never the
whole suite.

The loop, every task: `check` after each piece; `output-compare --subject <Name>` once
per subject a change reaches; the touched tests once, at READY. Start each in the
background and go on with the next piece.

```bash
python -m idleonwikibot check
python -m idleonwikibot check idleonwikibot/repos/world_5/the_caverns/fountain/fountain_price_repo.py
```

### `review-measure`

The functions the package holds twice: every group of functions with one syntax
tree, names and docstrings aside. Each is a helper the library should hold once;
the merge review reads it. Read-only.

```bash
python -m idleonwikibot review-measure
```

### `library`

Writes `docs/library.md`: every shared function and class by the need it answers, one line each. A worker searches it before writing a helper; a test fails when the file is out of date. Writes that one file.

```bash
python -m idleonwikibot library
```

### `health`

Prints every number the ratchets hold beside its limit: files over 400 lines, functions over 60, `Any` per folder, identical-function groups, private imports, layer breaks, pending constants, ported formulas, hand-written fact readers (a fact read by a function, or a one-off shape handing its work to a private reader), known failures on `main`, subject shortcuts and repositories running a rule by hand (`core/tools/checks/shortcuts.py`). Exits 1 when a number is over its limit. Paste its output in every ready message, before and after.

```bash
python -m idleonwikibot health
```

### `known-failures`

Reads a JUnit report of one full run (`pytest -q --junitxml=<file>`) and prints the failures whose test file `tests/KNOWN_FAILURES.md` does not name; exits 1 when there are any. The list itself is kept by hand, grouped by cause with the task that fixes each group, and `health` counts its Count column. A worker never re-runs `main` to compare against a listed failure.

```bash
python -m idleonwikibot known-failures junit.xml
```

### `guards`

Runs the guard suite: the test files marked `guard`, the static checks that need no generated data (the scan cache `.guard_cache/` is keyed on file contents and ignored by git). The `guards` workflow runs the same command. The commit hook runs it without the guards marked `lists` (a list or limit to lower, a page to rewrite) or `scan` (a whole-package rule no one file's change shows), so a commit stays under 30 seconds; `check` runs them all.

```bash
python -m idleonwikibot guards
```

### `install-hooks`

Points git at `.githooks/`, once per clone. Every commit then runs `precommit`: ruff and mypy on the staged Python files, then the guard suite. A commit that breaks a guard is refused.

```bash
python -m idleonwikibot install-hooks
```

### `precommit`

What the git hook runs; the same gate by hand on the staged files.

```bash
python -m idleonwikibot precommit
```

### `move-places`

Puts every repository, model and subject module under its place in `places.toml`:
`repos/world_5/the_caverns/the_bell/`, the place's folder in snake case. A repository
sits at its place, a model at the place of the repositories that make it, a subject
at the place it declares; a module none of these place sits with the modules
importing it, or in `_core`. **A folder that would hold one module is folded into its
parent** (beside its `__init__.py`, with no sub-folder; a place's generated `index.py`
aside), so a place's folder exists only when it holds two modules or more; `health`
counts the folders still to fold, and the count only falls. Without `--apply` it lists
the moves.

- `--area` -- only the moves into one area (`World 5`, `Items`, `_core`).
- `--apply` -- move the files and rewrite every name of their paths: imports,
  patch strings, `constants.toml`'s keys, file paths in tests and the manual.
- `--reads` -- rewrite a reads trace (`generated/exported/<v>/wiki/_reads.json`) to
  where each module now is, so the next `--changed-only` run builds only what changed.

```bash
python -m idleonwikibot move-places --area "World 5" --apply
```

### `logic-diff`

Which of the game's rules changed between two builds, with the changed parts of
each rewritten formula marked.

- `--names-only` -- list the changed rules only.
- `--full` -- print the whole rule either side of the change.

```bash
python -m idleonwikibot logic-diff 1.21 1.22 --names-only
```

### `sections-diff`

Which sections of the bundle appeared, vanished or stopped evaluating between
two builds. A section that appeared is data the project is not reading yet, so
this is the first thing to look at after a patch.

```bash
python -m idleonwikibot sections-diff 1.21 1.22
```

### `assets-diff`

Which pictures a patch added, removed or redrew.

```bash
python -m idleonwikibot assets-diff 1.21 1.22
```

---

## Extract and export

### `extract`

Reads a bundle and writes one JSON file per data section under
`generated/sections/<version>/`. The first stage of everything else.

- `--facts-only` -- re-read only the facts the game keeps in its code rather
  than in a table (`_customblocks.json`) into an existing extraction, leaving
  every other section as it is. Reach for it after a change to how those facts
  are read, instead of a whole re-extraction. With `--only <fact>` it rereads
  that one fact and merges it into the file, in seconds.
- `--bundle PATH` / `--pak PATH` -- read an explicit file rather than the one the
  archive or the install holds.

```bash
python -m idleonwikibot extract --version 1.22
```

### `export`

Builds every repository from a build's extracted sections and writes the JSON
and TypeScript exports under `generated/exported/<version>/`. See
[export.md](export.md) for what it writes.

- `--only SpelunkingUpgradeRepo` -- one repository, by class name.
- `--no-typescript` -- JSON only.
- `--strict` -- raise on a bad value instead of warning; for verification runs.
- `--latest` -- mirror the build onto `exported/latest/` afterwards, as `update` does.

```bash
python -m idleonwikibot export --version 1.22
```

### `logic`

Rewrites the game's compiled rules into readable formulas. Without a function
name it lists them; with one it prints that function's rules.

- `ArbitraryCode CrystalSpawn` -- one rule of one function.
- `--markdown` -- write every rule to `exported/<version>/logic/` instead.
- `--with-proposals` -- also show names nobody has confirmed, each marked `?`.

```bash
python -m idleonwikibot logic --version 1.22 Spelunk ShopUpgCost
```

### `images`

Writes the game's pictures under readable names, from the archived pack file.

```bash
python -m idleonwikibot images --version 1.22
```

### `sprites`

Cuts each monster's sprite sheet into its idle, walking and death animations.
Separate from `images` because cutting every sheet takes minutes.

- `--report` -- also write `reports/sprite-grids.md`.
- `--include-suspect` -- also write cuts that do not look right.

```bash
python -m idleonwikibot sprites --version 1.22
```

### `new-repo`

Writes a first draft of a model, a repository and a test for one extracted
section, with the section's first row beside each column. The start of
[adding-a-data-type.md](adding-a-data-type.md).

- `--section` -- the section it reads (required).
- `--area world7` -- the folder under `models/` and `repos/`.
- `--place "Zenith Market"` -- its system in `overrides/layout/places.toml`, which also says where the export files it.

```bash
python -m idleonwikibot new-repo ZenithMarketUpgrade --section ZenithMarket --area world7 --place "Zenith Market"
```

### `new-fact`

Writes a first draft of a fact no shape fits, from a string the code holds
once: its declaration with the record's model, a one-row repository and a test.
The draft reads the code around the string as one field, `code`, to be
replaced by the values the game holds there. A string held twice is refused,
each place listed. See [maintaining.md](maintaining.md#when-a-shape-does-not-fit).

- `--string` -- the string, as the game writes it, without quotes (required).
- `--place Construction` -- the system whose code it reads, as `overrides/layout/places.toml` lists it (`The Caverns / The Bell` for a subsystem); the fact and its one-row repository go in that place's folder (required).
- `--about` -- what it is, in one line.

```bash
python -m idleonwikibot new-fact killroy_weekly_ball_limit --string "balls..._Come_back_next_week!" --place Killroy --version 1.22
```

### `new-subject`

Writes a first draft of a wiki subject: its module, with one table per
repository and one column per model field carrying row 0's value, a test, its
notes page's first text, and its row in
[publishing-to-the-wiki.md](publishing-to-the-wiki.md). The start of
[adding-a-wiki-table.md](adding-a-wiki-table.md).

- `--repo` -- the repositories its tables draw, separated by commas.
- `--section` -- start from a section instead, writing its model and repository
  first, as `new-repo` does (`--model`, `--area`, `--place` as there).

```bash
python -m idleonwikibot new-subject ZenithMarket --repo ZenithMarketUpgradeRepo
```

---

## Inspect

### `game`

Where Steam has the game installed, which bundle it holds, and whether that
build is already captured. The quickest check that a patch has arrived.

- `--stated` -- also read the version the build states about itself (a parse of
  the whole bundle).

```bash
python -m idleonwikibot game
```

### `sections`

What one extraction found: every section and its entry count.

- `--match jade` -- only names containing the text.
- `--failed` -- what could not be evaluated instead.

```bash
python -m idleonwikibot sections --version 1.22 --match Spelunk
```

### `naming`

What is named, what is proposed, and what no route reaches: save slots, section
indices, rule inputs, pictures, functions. The one command that reports what
the project does **not** know.

- `--subject "save slot"` -- one subject.
- `--report` -- write the whole table to `reports/naming.md`.

```bash
python -m idleonwikibot naming --version 1.22
```

### `commands`

The whole command surface in one listing, generated from the parser.

- `archive capture` -- one command in full.
- `--write` -- rewrite [commands.md](commands.md). Run it after adding or
  changing a command; a test fails until you do.

```bash
python -m idleonwikibot commands --write
```

### `validate`

Compares this project's export with a 3.0 export of the same game version.
Only useful with a 3.0 export at hand.

```bash
python -m idleonwikibot validate --version 1.20d --reference ../IdleonWikiBot3.0-master/exported
```

### `archive list`

Every capture: its label, bundle hash, Steam build, when it was captured, its
format version, and what it holds.

```bash
python -m idleonwikibot archive list
```

---

## Maintain

### `app`

The local web app over the archive: the changelog, the rule browser, the data
browser, the review queue for unconfirmed names, and a form per command. See
[app.md](app.md).

```bash
python -m idleonwikibot app
```

### `archive capture`

Files an extracted build in the archive. `update` does this itself; reach for
this when a build was extracted by hand -- a recovered one, usually.

- `--from 1a45d0b87905` -- the extraction to file, when it is named otherwise.
- `--no-label` -- file under the bundle hash, for a build nobody can name yet.
- `--inputs` -- also archive the bundle and pack file.
- `--manifest` -- the Steam depot manifest it came from.

```bash
python -m idleonwikibot archive capture --version 1.22 --inputs
```

### `archive relabel`

Renames a capture -- a hotfix taken for the wrong letter, or a capture filed
under its bundle hash. A label is one line of `overrides/archive/versions.toml`;
no archived file is touched.

```bash
python -m idleonwikibot archive relabel 1.22a 1.22b
```

### `archive rederived`

Lists the cache of re-derived captures, and with `--prune` removes the entries
this code can no longer use.

```bash
python -m idleonwikibot archive rederived --prune
```

### `archive forget`

Removes a capture from the register. **Not offered in the app.** With
`--inputs` it also deletes the archived bundle and pack file, which Steam cannot
give back.

```bash
python -m idleonwikibot archive forget --version 1.22b
```

### `archive event-shop`

Writes the event shop edition -- the upgrades on sale, at that build's prices --
into every capture that has none, from its archived bundle. A capture filed by
`archive capture` or `update` gets its edition when it is filed; this is for the
captures filed before that, and leaves any capture with an edition untouched.
`EventShopHistoryRepo` reads the history in `exported/history/event_shop.json`
(`archive history`), not these files.

```bash
python -m idleonwikibot archive event-shop
```

### `archive history`

Adds every capture that `exported/history/` lacks: what each build sold of the
game's time-limited content, one record per capture -- the Gem Shop's Limited
Specials (`limited_specials.json`), the event shop's edition
(`event_shop.json`), and each event box's table with the live minigame's prizes
(`event_prizes.json`, a box unchanged from the record before written as the
same). Each capture's archived bundle is read once for all three, from
`archive-old/` first, where this checkout has it, then `archive/`; a record
already held is never re-derived. The folder is committed: it is the only copy
git holds of what the builds before the renumbering sold. A capture filed by
`archive capture` or `update` is added when it is filed.
`LimitedSpecialsHistoryRepo`, `EventShopHistoryRepo` and `TimelySourceRepo`
read it. A bundle takes fifteen seconds or more, so `--workers` reads several at
once.

```bash
python -m idleonwikibot archive history --workers 6
```

### `server fetch`

Reads the game-wide values the game's server holds -- server variables and the
companion tournament -- and keeps them as a snapshot in `archive-server/`. The
next extraction reads the newest snapshot into two sections. Needs the bot's
server account; see *Credentials* in [workflow.md](workflow.md).

- `--anonymous` -- read without signing in. The server variables answer; the
  tournament is refused, and the refusal is kept.

```bash
python -m idleonwikibot server fetch
```

### `server record`

Signs in and adds the tournament shop's current shop day to
`archive-server/tournament-history.jsonl`, unless that day is already there. It also adds a line to
`archive-server/leaderboard-history.jsonl` for each tournament division and raid
tier whose top three changed. Those named results are recorded by the
maintainer's choice. It needs no game install; the daily GitHub Actions run uses it. Setup (the
`IDLEON_REFRESH_TOKEN` secret, the first run, what a failed run means) is in
*The daily tournament record* in [workflow.md](workflow.md).

```bash
python -m idleonwikibot server record
```

### `server show`

Describes the newest server snapshot, or the one named.

```bash
python -m idleonwikibot server show
```

### `wiki`

Writes a build's entity pages as MediaWiki templates under the export, for
`wiki-upload` to send.

- `--only AlchemyBubbleRepo` -- one repository's pages.

```bash
python -m idleonwikibot wiki --version 1.22
```

### `wiki-changes`

Writes a pair of builds' changes as the wiki's changelog pages, one page per
repository, for `wiki-upload --tree changes`.

```bash
python -m idleonwikibot wiki-changes 1.21 1.22
```

### `wiki-pictures`

Indexes every row's picture for one build: the wiki file holding its sprite
(by SHA-1, then by name), the file its naming gives, its item, or why it has
none. Reads the wiki; sends nothing. The changelog, the bonus lists and every
subject read a row's picture from this index.

```bash
python -m idleonwikibot wiki-pictures --version 1.24
```

### `wiki-build-names`

Moves each early build's changelog page, with its subpages, from the name it was
captured under (`Changelog/EA2.35`) to the build's `0.x` name, leaving a
redirect. A new name already held by a page is left and listed. Prints the plan
unless `--upload` is given.

```bash
python -m idleonwikibot wiki-build-names
```

### `wiki-history-calls`

Adds the History footer's call to the foot of each article the History index
names, one call per article. Prints every call and every page left with why;
saves only with `--upload`. `--kind` keeps one kind's calls.

```bash
python -m idleonwikibot wiki-history-calls 1.24 --kind item
```

### `wiki-upload`

Puts written pages on the wiki. Without `--upload` it prints the plan: which
pages are new, which change, which it will not touch.

- `--tree repo` / `--tree changes` -- the entity pages or the changelog pages.
- `--only Items` -- one directory, file or page.
- `--diff` -- the full wikitext difference for every page that changes.
- `--adopt` -- also overwrite pages this project did not write. Off by default.

```bash
python -m idleonwikibot wiki-upload --tree changes --version 1.22 --diff
```

### `wiki-update`

The one command after `update` for the wiki's data pages (`Module:*/data.json`).
It builds all of them, compares each with the live page, and prints the plan.
With `--upload` it sends only the pages that changed, re-stores only their Cargo
tables, purges the articles that show them and parses those for errors. A page
last saved by an editor stops the run, named. See
[publishing-to-the-wiki.md](publishing-to-the-wiki.md).

- `--only Spelunking` -- just the pages whose title mentions the text; only those are built.
- `--changed-only` -- build only the pages that read a repository, section or fact that
  changed since the previous build, or whose code changed (the reads a full run records).
- `--skip`, `--take-over`, `--include`, `--accept-missing-facts` -- page titles, separated by commas.
- `--scan-all` -- parse every reader afterwards, not only those a changed row reaches.

Every changed page's diff is printed table by table before the go, flagged where
nothing it reads changed. A page that cannot be built is refused and named while the
others go on. A page that read a code fact the build lacks is held, naming the fact.

```bash
python -m idleonwikibot wiki-update
python -m idleonwikibot wiki-update --upload
```

### `wiki-publish`

An update's changelog, changed subjects and images, sandbox first. Without a
flag it prints each batch's plan and sends nothing. `--sandbox` writes the
changed pages under `User:<account>/sandbox/<build>/` with one red-and-green
`Changes` page per batch. `--upload` runs `wiki-upload --tree changes`,
`wiki-update` and `wiki-files` in that order, each only if its sandbox pass is
what would be sent now, stopping at the first that fails. See
[maintaining.md](maintaining.md#publishing-from-the-app).

- `--batch changelog,subjects` -- which batches. Defaults to all three.
- `--sandbox`, `--upload` -- the sandbox pass, or the publish.

```bash
python -m idleonwikibot wiki-publish --version 1.22 --batch subjects --sandbox
```

### `wiki-preview`

One declared subject's tables on a sandbox page. It checks every picture the
tables name is on the wiki, plans the subject's data page as `wiki-update`
would and a page under the account's sandbox holding one
`{{#invoke:GameTable|table|<Subject>|<table>}}` per table, and prints the plan.
With `--upload` it sends both and prints the sandbox page's link. The data page
keeps every key the subject's own module still reads, so publishing it first
changes no live table.

- `--module GameTable/sandbox` -- draw through a draft of the generic module.

```bash
python -m idleonwikibot wiki-preview Divinity
python -m idleonwikibot wiki-preview Divinity --upload
```

### `wiki-data`

Builds the same pages into `generated/exported/<build>/wiki/` and sends nothing.

### `wiki-module`

Writes a subject's Lua module, its first version, with one table layout per
table the subject publishes. Sends nothing; the module is then the wiki's.

- `--tables` -- only these tables' layouts, to add to a module that is kept.
- `--out` -- write to a file instead of printing.

```bash
python -m idleonwikibot wiki-module Breeding --out Module_Breeding.lua
```

### `wiki-pages`

Creates the presentation pages a subject needs -- templates, modules, notes
pages -- once. After the first write a page belongs to the wiki's editors.

- `--subject Caverns` -- one subject's pages.
- `--overwrite` -- also rewrite pages that exist, while a page is being designed.

```bash
python -m idleonwikibot wiki-pages --subject Caverns --diff
```

### `wiki-prose`

Reads the wiki's own prose for the pages this project writes, and keeps the
current version, so the next write carries it. Never edits the wiki.

- `--only item` -- one kind of page: `enemy`, `item` or `npc`.
- `--report-only` -- print what changed and write nothing.

```bash
python -m idleonwikibot wiki-prose --only npc --report-only
```

### `wiki-diff`

Compares the pages `wiki` wrote with a 3.0 wikitext export of the same build,
and classifies each difference.

- `--settle` -- ask the archive which side is right for every unexplained line.

```bash
python -m idleonwikibot wiki-diff --version 1.20d --reference ../IdleonWikiBot3.0-master/exported/wikitext
```

### `wiki-edit-once`

Edits one article, once, to point it at a generated table. Shows the difference
and stops unless `--upload` is given.

```bash
python -m idleonwikibot wiki-edit-once --page "Sigils" --file sigils.wiki --summary "Table from the bot's data"
```

### `wiki-item-migrate`

Rewrites item articles to call the generated item blocks, a tranche at a time
(20 by default).

- `--pages titles.txt` -- limit the run to these titles.
- `--create` -- also create an article for an item that has none.

```bash
python -m idleonwikibot wiki-item-migrate --limit 20 --diff
```

### `wiki-files`

Plans uploading the game's pictures to the wiki under the names the wiki uses,
and with `--upload` sends them.

- `--red-links-from "Sneaking"` -- upload every file a page links to and lacks.
- `--file NAME` or `--file NAME=ASSET` -- one file, matched to its exported asset.
- `--new-version NAME` -- replace an existing file; the old one stays in its history.

```bash
python -m idleonwikibot wiki-files --red-links-from "Sneaking"
```

### `wiki-animations`

Compares every animated picture the export writes (NPCs, scenery, `Coins.gif`,
the shops and Killroy) with its wiki file by SHA-1, and with `--upload` sends
the ones that changed and the new ones. Which wiki file each goes to is
`overrides/wiki/animation_files.toml` and `overrides/wiki/shop_cuts.toml`. Every
NPC sheet goes to its NPC's wiki name without a line (the sheets under `[left]`
excepted), so an NPC the game adds shows as a new file in the plan.

- `--only NAME ...` -- look at these wiki files only.

```bash
python -m idleonwikibot wiki-animations --version 1.23
```

### `unread-bonuses`

Lists the bonus rows a build shows but whose number no call in its code asks
for: text that promises an effect nothing applies. Each is a row to check and,
where the game is wrong, to report. Systems the game reads with a computed
number are not judged. Writes nothing. The update checklist lists the ones new
on a build as part 3b.

```bash
python -m idleonwikibot unread-bonuses --version 1.23
```

### `bonus-evidence`

Writes, for every bonus the stat formulas read, its words, its values, the
stats it reaches and the code around each read: one page a repository under
`evidence/` in the build's export, with the bonuses that have no words or no
code found listed apart. It is what a reader judges a bonus's text against.
Needs the build's `export` and `logic`.

```bash
python -m idleonwikibot bonus-evidence --version 1.23
```

### `bonus-sweep`

Runs bonuses at each of their levels on an account that owns nothing else, and
prints each one's value and the stats that read it beside the figure its text
gives. A row is flagged where the effect stops growing, moves only at some
levels, or is not the text's figure: a question to check against the code.
`--repository` writes a whole system's tables under `sweep/` in the build's
export; `--every` takes hours. Needs the build's `export` and `logic`.

```bash
python -m idleonwikibot bonus-sweep --version 1.23 --only "SailingArtifactRepo|Ender Pearl"
```

### `try-rule`

Runs one of the game's rules with the numbers given, one term changed at a
time. Everything not set reads `--rest` (0), and is listed under the table.

```bash
python -m idleonwikibot try-rule AFKgainrates.Research --version 1.23 --vary "Sailing[3][36]=0..7"
```

### `wiki-sailing-map`

Draws the Sailing map from a build's own pictures, numbered, into the export.
Sends nothing; `wiki-files --generated` uploads what it writes.

```bash
python -m idleonwikibot wiki-sailing-map --version 1.22
```

### `wiki-world-maps`

Writes the seven world maps (the game's own pictures, World 4 with The Rift's
island on) and the two node glyphs the world map writes its areas in, into the
export. Sends nothing; `wiki-files --generated` uploads what it writes.

```bash
python -m idleonwikibot wiki-world-maps --version 1.22
```

### `wiki-glyphs`

Writes the pictures of the game's icon glyphs (the characters its text writes
as icons, such as Sushi Station's flame) into the export, each cut from its
font as `overrides/wiki/glyphs.toml` names it. Stops if a rule names a glyph
the build's fonts lack. Sends nothing; `wiki-files --generated` uploads what
it writes.

```bash
python -m idleonwikibot wiki-glyphs --version 1.22
```

### `wiki-star-maps`

Writes the star charts and the constellation maps into the export, in either
form: `generated` draws each chart with every sign labelled with the wiki's
number (read from `Data:Star Signs Notes`) and each world's map with its
constellations; `overlay` writes each chart's background, the sign icons and
each constellation's own picture, for the modules to place. Sends nothing.

```bash
python -m idleonwikibot wiki-star-maps --version 1.22 --form overlay --chart Chronus --world 1
```

### `wiki-lab-board`

Writes the Laboratory mainframe board's pictures into the export: the
background (the screen's two layers repeated across the board), the Prism,
each node in its frame and each jewel. `Module:Laboratory`'s `board` places
them from the data page. Sends nothing; `wiki-files --generated` uploads what
it writes.

```bash
python -m idleonwikibot wiki-lab-board --version 1.22
```

### `wiki-sandbox`

Lists the bot account's sandbox pages, and with `--delete` deletes the ones
named. With `--write`, `--page "<sub title>=<file>"` lists local files as pages
under `User:<account>/sandbox/` (size, new or replaced) and `--upload` saves
them.

```bash
python -m idleonwikibot wiki-sandbox --page Spelunking --delete --reason "Draft published"
python -m idleonwikibot wiki-sandbox --write --page "Pet Mart=Pet_Mart.wiki" --upload
```

### `wiki-purge`

Purges every page that transcludes a template; `--null-edit` saves each page's
own text instead (stores Cargo rows and a page's search image), `--namespace 0`
keeps articles, `--missing-rows TABLE` keeps pages with no row in a Cargo table.
Prints the count and sends nothing without `--upload`.

```bash
python -m idleonwikibot wiki-purge --embedding "Template:ItemInfobox" --namespace 0 --null-edit
```

### `wiki-check`

Read-only checks of the live wiki: `cards` renders the pages drawn through
`Module:GameTable` and reports leaked markup, empty fields and untitled tables;
`help` compares the `Help:Bot Data` pages in `wiki/` with the live templates;
`bonus-notes` reports a note row on a bonus list's notes page that draws a bonus
the list already draws from the game (spelled with another case or punctuation),
and exits 1 when there is one.

```bash
python -m idleonwikibot wiki-check cards --page Pets
```

### `wiki-help-index`

Prints the notes-pages index of `Help:Bot Data/Notes`; `--write` rewrites it in
`wiki/Help_Bot_Data_Notes.wiki`.

```bash
python -m idleonwikibot wiki-help-index
```

### `recover`

Lists the Steam depot manifests that can bring a lost build back, and with
`--manifest ID --run` fetches one with steamcmd. See
[steam-manifests.md](steam-manifests.md).

```bash
python -m idleonwikibot recover --days 90
```

### `sweep`

Fetches the depot's history build by build, captures each, then names them.
Hours of work, built to be stopped and resumed. **Not offered in the app.**

A build is named by what it states: `1.20`, then `1.20a`. One published before
the renumbering of 6 November 2025 takes an `O`: `O1.91`. One stating no
version takes its publication date: `2021-04-02`, then `2021-04-02a`.

- `--dry-run` -- say what is in range and stop. Run it first.
- `--names-only` -- name what the archive already holds.
- `--version-table` -- the label table to write, when the code and the archive
  are in different checkouts.

Builds before 1.00 are a local copy in `archive-old/`, which git ignores and no
test reads; it keeps its own `index.json` and `versions.toml`. The sweep files a
build there when it was published before 6 November 2025, and skips a manifest
either archive holds.

```bash
python -m idleonwikibot sweep --dry-run
```

### `release`

Assigns the next version number from the change fragments in
`.claude/changes/`, writes the release notes and commits. Run on `main` after a
merge. **Not offered in the app.**

```bash
python -m idleonwikibot release --no-commit
```
