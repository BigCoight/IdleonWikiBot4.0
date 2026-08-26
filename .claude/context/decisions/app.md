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
