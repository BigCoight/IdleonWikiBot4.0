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
