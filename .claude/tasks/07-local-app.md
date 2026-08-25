# Task 07 — The local app

**Status: blocked on Task 05 only.** Task 01 landed 2026-08-25. The four open
questions were answered on
2026-08-24; they are decisions 42–45 in `.claude/context/decisions_log.md`. Do not
reopen them.

## What it is

The maintainer: *"I think some form of GUI would go a long way with this project, and tie
nicely into the changelog HTML page."*

A local web app, served by stdlib `http.server`, opened in a browser with one
command. Three views: the patch changelog, a rule browser, and a data browser.
Read-only.

This revises decision 31, which chose a single HTML file and no app. What changed
is scope, not taste. A page opened from `file://` cannot fetch its own JSON, so
browsing 997 rules and 24,261 rows from a static file means pre-rendering
everything into enormous HTML. A local server removes that limit for the cost of
one command. Decision 31's actual reasoning — no toolkit, no event loop, no window
code, **no new dependency** — all still holds. `jinja2` is already in the tree and
`http.server` is stdlib.

```bash
python -m cli app [--port 8000] [--no-browser]
```

## The constraint that shapes everything

**The app is a view over the archive, not a second implementation.** It calls the
same functions the CLI calls and reads the same `archive/`. If it needs data the
CLI cannot produce, the CLI gains a command first.

And, per decision 44 and the maintainer directly — *"we will need to write it to the wiki at
some point so keep that point open"* — **the changelog must stay renderable as a
standalone document**. The renderer is a function that returns a document; the app
view and the file on disk both call it. Nothing in the changelog path may assume a
server is running, or the eventual wiki export will have to be written twice.

Wiki publication is **not** built here. The seam is.

## Views

### 1. Changelog

Task 05's renderer, served. What changed between two captures — sections, data,
logic, assets — with redrawn art side by side, which the content-addressed blob
store from Task 01 is what makes possible.

Defaults to the last two captures. Any two archived versions can be selected.

### 2. Rule browser

All 997 logic rules, searchable, showing each rule's body, its `Uses`, its `Reads`
and its annotations.

This is the view that pays for itself twice: it is where the residue flagged by
Task 06 decision 41 actually gets looked at. Make the residue filterable — "show
me the rules that still contain engine garbage" is the query that drives the next
round of simplification.

### 3. Data browser

The 61 repositories and 24,261 exported rows -- 17,936 of them `AssetRepo` --
keyed and searchable. Reads the archived
`data.json` for whichever version is selected.

**No asset browser.** the maintainer considered and did not pick it. Do not add one; the 325
unidentified asset families are tracked in `docs/` and are not part of this job.

## Build status (decision 45)

The app hashes the installed bundle and compares it against `index.json`. If the
hash is not there, it says so — "new build, not yet captured" — and tells you the
command to run.

It does **not** run `update`. Background execution, progress streaming and
handling a run that dies halfway are most of the work and none of the value, which
was decision 31's reasoning and is unchanged. Reporting the uncaptured build
removes most of the reason to want the button.

## Serving

- Stdlib `http.server` only. Bind to localhost. This is a single-user tool on a
  developer's machine; do not build authentication, and do not bind to `0.0.0.0`.
- Serve the archive JSON as JSON and let the page search client-side. `data.json`
  is 4.7 MB and `_rules.json` is 495 KB — both fine to hand to a browser, neither
  fine to pre-render into HTML.
- **Images come through `Archive.blobs.read(digest, suffix)`, never by reaching
  into `archive/blobs/` yourself.** The store is sharded two hex characters deep,
  and that is the least of it.

  **What is in those files today is not what their name says.** All 16,232 are
  gzip streams saved as `.png` -- `default.pak` stores its assets compressed and
  the capture wrote what it read. Task 14 is fixing it, and going through
  `BlobStore.read` is what keeps that fix behind an interface instead of in your
  code. If you write the art view against the raw files you will either produce
  broken images or reimplement Task 14 badly, and the two of you will then
  disagree about the format.

  If an image will not decode while Task 14 is still in flight, that is expected.
  Say so on the page rather than hiding it.
- Templates with `jinja2`, matching the export templates' voice.

## Open questions — ask before building

1. **Does the rule browser need the original minified source alongside the
   rewritten form?** It would make the rewrite checkable at a glance, and Task 06
   is about to change every rule's rendering. It also means archiving something
   the archive does not currently keep.
2. **Should the data browser link a row to the logic rules that read its
   section?** The annotation resolvers already know which sections a rule reads,
   so the cross-reference exists. It is the single most useful thing the app could
   do that neither the CLI nor the wiki can, and it is also the most work.

## Acceptance

- `python -m cli app` serves all three views against the existing archive.
- The changelog renderer is called by both the app and the standalone file, and
  the standalone file renders with no server running.
- The rule browser can filter to rules flagged as containing residue.
- Selecting a different archived version changes what every view shows.
- An uncaptured installed build is reported as such, naming the command to run.
- No new dependency.
- Tests, ruff, mypy clean. `pyproject.toml`'s mypy `files` list gains the package.

## Depends on

- **Task 01**, for the archive and the blob store. Needs at least two captures
  before the changelog view can be checked.
- **Task 05**, for the changelog renderer it calls.
- **Task 06** is not a hard dependency, but the rule browser is much less useful
  before it, and the residue filter has nothing to filter on.
