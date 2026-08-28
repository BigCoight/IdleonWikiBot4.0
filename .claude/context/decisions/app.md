# The changelog and the local app

Read for the changelog document or the local app.

Decision numbers are global across every file
in this directory, so they never collide and never need renumbering.


31. **The patch-day view is an HTML changelog opened in a browser, read-only.**
    Not tkinter, not a served page, not Textual. It needs no new dependency —
    `jinja2` is already used for the exports — no event loop and no window code,
    and it renders the one thing the terminal cannot: the before and after of a
    redrawn asset, side by side, which decision 30 is what makes possible. It
    stays a view over the archive and calls the same functions the CLI calls.
    Triggering `update` from it was rejected: a long-running job with progress
    reporting is most of the work and none of the value.

42. **A GUI is wanted after all — a local web app on stdlib `http.server`.** This
    revises decision 31, which chose an HTML file and no app. What changed is
    scope: a page opened from `file://` cannot fetch its own JSON, so browsing 997
    rules and 4,683 rows means pre-rendering everything into enormous HTML. A
    local server removes that limit for the cost of one command, stays stdlib, and
    needs no new dependency. Decision 31's actual reasoning — no toolkit, no event
    loop, no window code, no dependency — all still holds; only the delivery
    changed.

43. **Three views: the patch changelog, a rule browser, and a data browser.** No
    asset browser. The rule browser is the one that pays for itself twice, because
    it is how the residue from decision 41 gets looked at.

44. **The app absorbs the changelog page, but the changelog stays renderable as a
    standalone document.** the maintainer: *"we will need to write it to the wiki at some
    point so keep that point open."* So the renderer is a function that produces a
    document, and both the app view and the file on disk call it. Nothing about
    the changelog may assume a server is running, or the wiki export will have to
    be written twice. Wiki publication itself is not built now — the seam is.

45. **The app is read-only, but it hashes the installed bundle and says when a
    build is not yet captured.** Decision 31 rejected triggering `update` because
    background execution and progress reporting are most of the work and none of
    the value; that reasoning is unchanged. Reporting an uncaptured build removes
    most of the reason to want the button.

145. **The changelog is a page per repository and a page per logic function, and
     what a model declares is naming and order -- never whether a change is
     shown.** The maintainer, 2026-08-26, Task 19.

     3.0 made its changelogs readable by giving every model an `intToWiki`
     listing which fields rendered and under what name. Two halves of that come
     across and one does not.

     **Derived by default, declared by exception.** Seventy-eight repositories'
     worth of field lists is 78 places to keep true, most of them restating the
     field name. So a row's title is its `displayName` with the id kept beside it
     (`Green Mushroom Card  (A0)`), a field's label is its own name in sentence
     case, the order is the model's declaration order, and rows keep the game's
     own order -- sorting the keys put `A0, A1, A10, A11` in that order, which is
     nobody's. `Meta.labels` and `Meta.hide` override where the derivation reads
     badly. `hide` ships empty.

     **Filtering does not come across.** `intToWiki` decided what rendered, so a
     field nobody had listed changing was invisible; a changelog that can hide a
     change is not a changelog. `Meta.hide` leaves a field out of the table and
     the row still says how many it left out.

     **`writeWiki` does not come across either**, and the pages are why. A page
     is structure -- `RowLine`, `FieldLine`, `EditLine` -- with three renderers
     over it: text for the terminal, markdown for the written document, and the
     app's templates for HTML. A model that returned `|key=value` could serve
     one of those. Decision 44 said the changelog must stay renderable without a
     server; keeping every format out of the page is what makes that true rather
     than promised.

146. **The written changelog splits the same way the served one does.** The
     maintainer, 2026-08-26, amending decision 116. `changelog.md` is the index
     and `changelog/data/<Repo>.md`, `changelog/logic/<Function>.md` are the
     pages, still beside that build's `repo/`, `list/`, `ts/` and `logic/`.

     The reference is the wiki's own `Changelog/1.19/Items`: a patch page is one
     subject, not a whole build. Splitting only the app would mean the wiki
     export decision 44 keeps open is a re-split rather than a copy.

     **A repository or function that arrived or vanished whole gets a page too**,
     listing what it brought or took away. That is a patch's largest single
     statement and it was its least informative line -- `RoyalG  (63 rules)`, or
     a repository named with nothing under it at all. Sections and assets stay
     whole on the index: sections is a short inventory that belongs at the top,
     and the asset list has no natural per-thing page.

     A page exists exactly when something changed, so a comparison the archive
     could not make contributes no pages rather than an empty one, and asking
     for a page that does not exist is a 404.

147. **A row that says it changed must say what changed.** Task 19, from a bug
     the readable rendering made visible.

     Comparing a capture from before Task 18 against one from after, `AssetRepo`
     reported **18,311 rows changed with nothing underneath them**. The asset
     model had gained a `frames` field: absent on the old side, `None` on the
     new, and `before.get(name) != after.get(name)` reads those as equal. So the
     row differed, no field did, and the report said so twice over.

     A field one side does not have is now its own value, `MISSING`, distinct
     from an empty one, and a row whose every difference is of that kind is
     counted on the page's summary line -- *"18311 changed (17405 of them only in
     fields these two captures did not both have)"*. That is decision 96's
     subject exactly: telling a build's own models moving apart from the game
     changing. It is reported rather than hidden because only a person can say
     which of the two they are looking at.

151. **The app runs commands, and every form is generated from the parser.**
     Task 20, 2026-08-26. This revises decision 45, which said the app is
     read-only.

     Decision 31 rejected triggering `update` because "a long-running job with
     progress reporting is most of the work and none of the value", and decision
     45 kept that. What changed is that the work turned out to be small:
     `ThreadingHTTPServer` was already in use, chunked transfer encoding is
     stdlib, and `run_update` already takes a `progress` callback. The reporting
     is the subprocess's own stdout.

     **87 arguments was the brief's number; the parser actually carries 102,
     across 17 top-level commands and 20 runnable leaves.** That gap is the
     argument in miniature: the brief's count was taken before `sprites`
     landed, and a hand-written form per command would have drifted the same
     way. So `app/commands.py` walks `cli.build_parser()` and generates the
     fields, and a command added to `cli/` gets a form the day it is added,
     carrying the help text `--help` prints.

     This rests on `parser._actions` and `_SubParsersAction.choices`, both
     private. There is no public route: `format_help()` is prose for a person,
     and re-declaring 102 arguments beside the parser is the second declaration
     the module exists to avoid. Said plainly in the module docstring rather
     than dressed up, and pinned by a test that invents a command, registers it
     the way `cli/` does, and asserts a form appears.

     It also found a real gap it was not looking for. `tests/test_cli.py` listed
     sixteen commands by hand and had been missing `sprites` since it landed:
     the test only checked that the names it knew appeared in order, so a
     registered-but-unlisted command passed. That test now asserts the set of
     registered commands equals the stated tuple.

152. **Three commands are withheld, and an unclassified one is treated as
     destructive.** The maintainer, 2026-08-26, asked which destructive commands
     should appear at all.

     Withheld, each for its own reason: **`archive forget`**, because `archive/`
     is the only directory with no second copy and `--inputs` deletes an `N.js`
     Steam overwrites in place; **`release`**, because it commits to git on
     `main` and merging into `main` is the queue of one that decision 95 relies
     on being a queue; **`app`**, because it is the server. The terminal still
     runs all three, and the page lists them with the reason rather than
     pretending they do not exist.

     The other 17 are tiered by what they cost at worst -- reads, writes under
     `generated/`, reaches `archive/` -- and the tier cannot be read off
     argparse, which knows `--force` is a boolean and not that it overwrites a
     capture. So it is declared, and **a command nobody has classified is
     treated as the most dangerous kind**, its form saying so.

     Fail-safe rather than fail-loud, which is a deliberate exception. Refusing
     to serve an unclassified command would make adding one to `cli/` a change
     that breaks the app -- the coupling decision 151 exists to remove -- and
     treating it as harmless would let a new `forget` arrive as a one-click
     button. A round of unnecessary typing, paid once by whoever classifies it,
     is the cheaper mistake.

153. **One run at a time, confirmed by typing the capture's label, and every run
     recorded.** Task 20, 2026-08-26.

     Two concurrent `update` runs would interleave writes into the archive, so
     the lock **refuses** rather than queues, naming what is already running: a
     queued `update` starting twenty minutes later against a Steam install that
     has since changed is worse than one that never started.

     Anything reaching `archive/` asks for **the capture's own label typed
     back**, not an OK button -- typing `1.21` is an act about that capture,
     where clicking OK is an act about nothing. `--force` is never a checkbox
     ticked in passing: it sits in its own block with its consequence stated,
     and ticking it pulls the run up to typed confirmation whatever tier it
     started in.

     Runs go to `generated/runs.jsonl` -- command line, exit code, when, how
     long. Not the archive: losing the log costs the history and nothing else,
     and the archive holds captures. A terminal has scrollback and an app that
     puts these actions one click away has nothing, which is why it needs the
     record more than the terminal does.

     The subprocess is the point, not an implementation detail. `argv_for`
     builds one argv, `display` renders that same argv, and the page shows it
     above the output -- so the app provably runs what you would have typed,
     and there is no second code path into the pipeline for it to drift down.
     `PYTHONUNBUFFERED` goes in the child's environment rather than `-u` in its
     argv, so what is shown stays what a person would type.

165. **A row a patch added shows what it is, and its empty slots are left out.**
     Task 22, 2026-08-27. Decision 147 said a row that says it changed must say
     what changed; this is the half of that sentence a row that says it
     *arrived* was still missing.

     Measured on 1.19 -> 1.20: **387 rows read `**new**` with empty *Was* and
     *Is now* columns** -- 319 of them assets, and a whole new card whose
     monster, effect, category and order the repository was holding all along.
     "Something appeared" is the one thing the reader could already see from the
     count.

     A new row now shows its fields, the same ones and in the same order a
     changed row would. **Fields it has no value for are left out**, chosen by
     the maintainer over showing every field: `AssetRepo` brings 319 new rows of
     eleven fields to one page, and a new row's nulls are the noise that made
     showing anything at all look unaffordable. Fields the model hides are
     counted the way they already were.

     This is why `RepoDiff` carries the row bodies rather than only the field
     list. Naming a row wanted them too, so the two arrived together.

166. **A field whose value is a container is diffed inside the value.** Task 22,
     2026-08-27.

     A value was flattened to one string and cut at 70 characters, so a list
     that changed past element ten printed **the same prefix in both columns**
     and the reader learned nothing. Measured: on 1.20 -> 1.20a that is **312
     rows of `SpecificItemRepo`**, every one of them `cardData` whose
     `displayName` gained the word "Card"; on 1.19 -> 1.20 it is
     `RandoListRepo.dcredits_to_rank`, 76 elements becoming 87.

     So a list says which index moved and shows that element, a nested object
     names the field path inside it, and a long string is windowed around the
     first difference rather than cut from the start -- the beginning of a
     forty-element list is exactly the part that did not change.

     **A list is matched, not indexed position for position.** "The game inserts
     rows mid-array" is this project's oldest comparison lesson and it holds one
     level down: a value inserted at the front would otherwise report every
     element after it as changed. Every list change in the archive today is
     either a one or two element edit or a bulk append, and the matcher agrees
     with position on all four -- it is there for the fifth.

     Above four changed elements the rest become a count, which is the line
     between an edit worth listing and an append worth counting. That count is a
     `note` on the field line rather than a value pushed through the two
     columns, because `7 more elements changed:  -> ` is what the other way
     printed.

167. **Which field names a row is the model's to declare, and only where it is
     not `display_name`.** Task 22, 2026-08-27, from the maintainer: *"the
     changelog should show the display name, not the internal number, especially
     in TalentRepo."*

     `TalentRepo` printed `**225**` as a heading over a row that said
     `Castle Convene` directly underneath it. Measured on 1.20a: **30
     repositories are keyed by a bare number and 8 of them ship a name** --
     `TalentRepo` (680 rows), `ResearchGridBonusRepo` (240),
     `SteamAchievementRepo` (130, and already working because it calls the field
     `displayName`), and five smaller.

     **Derived by default, declared by exception**, the same shape as
     `Meta.labels`: `display_name` is where a shipped name is stored (decision
     119), so seventy-one repositories needed nothing and seven gained
     `Meta.title = "name"`.

     **It is declared rather than derived because `name` is not reliably a
     name.** Measured: reading any field called `name` would put a title on
     14,995 more rows, 13,059 of them `AssetRepo` rows headed by a file stem --
     and on 5,252 of those the stem *disagrees* with the row's own
     `display_name`. That is decision 22's failure with a plausible answer in
     front of it.

     The number stays beside the name -- `Castle Convene  (225)` -- because the
     game's own logic refers to it, and a rule reading `Talent(1, 225)` has to
     stay findable from the changelog. **The other 22 numeric-keyed
     repositories are left alone**: they have no name to show, and that is a
     naming gap for Task 09's loop rather than a rendering one.

     A consequence worth naming: the title derivation moved out of `diff/data.py`
     into `diff/changelog.py`, because a model declaration is not something the
     model-free comparison layer can see. `RowStyle` carries the field and
     applies decision 22's guard -- a name that is the key spelled back is not
     a name.

## Task 26's decisions, awaiting numbers

Recorded under a heading rather than claimed as numbers, per the hazard note in
`MASTER_STATE.md`. Task 26, 2026-08-28.

**`changelog` writes its pages into the export, and it did not.** The maintainer,
2026-08-28. A plain `changelog 1.19 1.20` touched **zero** pages; the help said
why -- *"so that re-reading an old comparison cannot overwrite a patch's own
report"* -- and that reason had expired.

It was written when a page was a flat file named for the label. Decision 146
moved the pages to `generated/exported/<new version>/changelog/`, keyed by the
capture being reported, so re-reading 1.19 against 1.20 now writes exactly
1.20's own page -- the page it should write. `write_markdown` already unlinks
last run's pages first, so a re-run is a replacement rather than a merge. The
guard outlived the layout it guarded and nobody noticed, because `update` still
wrote one on capture.

`--markdown DIR` sends the pages elsewhere and `--no-markdown` suppresses them.

**`update` refreshes `exported/latest/`, and it is a copy.** Nothing kept the
one committed directory under `generated/` current; the architect copied it in
by hand on 2026-08-28 and it would have gone stale at the next capture.

Three rules, each of them something that has gone wrong. **A real copy**, never
a junction or a symlink -- one junction into `archive/` was followed by
`git worktree remove --force` and destroyed seven captures. **Replace, do not
merge**, or the folder becomes the union of every build and its diff stops
meaning anything. **`images/` stays out**: 15,000 PNGs that delta badly, already
gitignored inside `latest/`, so writing them would be silent waste.

Measured on 1.20b: 712 files and 54 MB, **0.6s to copy and 0.17s to clear**,
against an `update` that takes minutes -- which is why it is a step and not a
flag. And the export is byte-deterministic: re-exporting 1.20b and diffing
against the committed tree gives **zero differing files**, so a refresh produces
a reviewable diff rather than 712 files touched for nothing.

**The changelog goes into `latest/` too.** The maintainer, 2026-08-28, choosing
this over data only. Eight more small files, and the committed diff of
`latest/changelog.md` is then the patch report itself, in git, replaced whole
each capture. Decision 116 kept the game's patch notes out of git when they were
flat files at the root; `latest/` is the deliberate exception the rest of
`generated/` already makes for this build's data.

**Capture order stopped being build order, so build order is the version
table's.** `archive/index.json` runs `1.20b, 1.20, 1.20a, 1.19b ... 1.00` since
48 builds were recovered from Steam on 2026-08-28 and re-captured in one
afternoon, newest first. A bare `changelog` therefore reported **`1.00a ->
1.00`**, and `update` would have compared the next patch against the oldest
capture in the archive.

The labels are not an order either -- `1.19` is newer than `2.35`, because the
game was renumbered. But `overrides/versions.toml` is written oldest first,
`record` appends, and it is already the hand-maintained file that says what a
build is called: **its file order is the build order**. `Archive.in_build_order`
reads it; `resolve_pair`, `last` and `update`'s comparison use it. A capture the
table has never named sorts after everything it has, because it has no place in
the sequence until somebody gives it one. Naming both labels stays exact and is
what the backfill used.

## Task 33's decisions, awaiting numbers

Recorded under a heading rather than claimed as numbers, per the hazard note in
`MASTER_STATE.md`. Task 33, 2026-08-28.

**Many rows saying one thing are said once, and counted.** The maintainer,
2026-08-28. `SlabItemSortRepo` reported **1,514 changed rows** on 1.19 -> 1.20
and every one of them is `Order` rising by 1, 4, 5, 13 or 14 -- fourteen items
inserted into the ordering, and every later item shifted. `ItemRepo` is 1,509 of
1,518 the same way.

This is this project's oldest comparison lesson one level down. Rows match by
key and not by position, because the game inserts mid-array; here the *value* is
a position, and inserting shifts every value after it.

**One line per constant, not one for the field.** Five constants is five places
rows went in, and that is worth seeing:

    **1505 rows changed only in `Order`.** It rose by 14 on 741, by 5 on 413,
    by 1 on 253 and by 4 on 98.

**Ten rows before a shift collapses.** The maintainer, shown `TomeRepo` both
ways: eleven rows of one sentence is already a wall and the row that really
changed sits in the middle of them. A shift covering nine rows is still listed.

**A row the note stands in for leaves the table, and the note carries its own
count**, so the summary line's arithmetic still closes over a page that no
longer lists them. That is what decision 147 asks of anything a changelog does
not spell out: `ItemRepo` goes from 820 lines to 127 and `SlabItemSortRepo` from
818 to 82, and no reader has to wonder where 1,500 rows went.

**A field another comparison answers better is declared, counted, and pointed
at.** `Meta.reported_by = {"size": ...}` on the asset model. 157 of
`AssetRepo`'s 171 changed rows were a picture's byte length, and **every one of
them is among the 175 the assets comparison reports as redrawn, which finds 18
more** -- art repainted at the same size. The data page was a weaker restatement
of section four.

Declared rather than derived, the same shape as `Meta.hide` and `Meta.title`:
which comparison answers a field better is not something the field's name says.
And counted rather than hidden -- decision 147 forbids a changelog that can hide
a change, and naming where a change *is* reported is not hiding it. `Meta`'s key
list refuses an unknown name, so the declaration cannot be a typo that silently
does nothing.
