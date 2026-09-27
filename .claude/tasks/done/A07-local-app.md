# Task A07 — The local app

**Status: done, 2026-08-26.** Task A01 and Task A05 both landed first. The four
questions from 2026-08-24 are decisions 42–45 in `.claude/context/decisions_log.md`.
This task's own open questions (below) were put to the maintainer on 2026-08-26
and answered; see "Answered 2026-08-26" under each. Number pending -- another
worker was active in the tree at the same time, so these are reported rather than
claimed, per `decisions_log.md`'s own instruction for that case.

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
python -m idleonwikibot app [--port 8000] [--no-browser]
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

Task A05's renderer, served. What changed between two captures — sections, data,
logic, assets — with redrawn art side by side, which the content-addressed blob
store from Task A01 is what makes possible.

Defaults to the last two captures. Any two archived versions can be selected.

### 2. Rule browser

All 997 logic rules, searchable, showing each rule's body, its `Uses`, its `Reads`
and its annotations.

This is the view that pays for itself twice: it is where the residue flagged by
Task A06 decision 41 actually gets looked at. Make the residue filterable — "show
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
  the capture wrote what it read. Task A14 is fixing it, and going through
  `BlobStore.read` is what keeps that fix behind an interface instead of in your
  code. If you write the art view against the raw files you will either produce
  broken images or reimplement Task A14 badly, and the two of you will then
  disagree about the format.

  If an image will not decode while Task A14 is still in flight, that is expected.
  Say so on the page rather than hiding it.
- Templates with `jinja2`, matching the export templates' voice.

## Open questions — asked before building

1. **Does the rule browser need the original minified source alongside the
   rewritten form?** It would make the rewrite checkable at a glance, and Task A06
   is about to change every rule's rendering. It also means archiving something
   the archive does not currently keep.

   **Answered 2026-08-26: no.** Rewritten form only. Nothing new archived for this.

2. **Should the data browser link a row to the logic rules that read its
   section?** The annotation resolvers already know which sections a rule reads,
   so the cross-reference exists. It is the single most useful thing the app could
   do that neither the CLI nor the wiki can, and it is also the most work.

   **Answered 2026-08-26: yes, build it.** `app/crossref.py` -- a rule reads a
   section either through a resolver call (`RuleRecord.calls` intersected with
   `overrides/logic_ids.toml`'s call→section map) or directly as `Section[42]`
   (the same shape `Annotator.annotate_indexes` matches, including its `save.`
   exclusion). Verified against the real 1.19 archive: 34 of 61 repositories
   link to at least one rule.

3. **Found while building, not anticipated by the brief: the archived rule set
   never carried `Uses`/`Reads`/`Inputs`.** `_rules.json` stored only the
   rendered formula (`function.rule -> str`) -- `Deciphered.calls`/`.state`/
   `.params` existed only during the decipher pass and were never saved.
   Reconstructing them from the rendered text alone would have been an
   approximation (`calls` in particular is close to every call in the formula,
   not only cross-references, and nothing marks which are which once rendered
   to text) -- exactly the "plausible-looking value" the first principle rules
   out.

   **Answered 2026-08-26: extend the schema.** `logic.rules.RuleRecord`
   replaces the bare string: `{formula, calls, state, params}`, saved and read
   back whole. `diff.logic.diff_rules` is untouched -- every caller that only
   wants the text extracts `.formula` at the boundary (`diff_logic_versions`,
   `store.report._logic`). Old captures (1.18, 1.19, both predate this) still
   read back as a body-only record rather than failing, so nothing has to be
   re-captured for the app to work today -- `rule_browser_context.detailed`
   says so and the page shows a note rather than silently empty fields.
   Verified against the real 1.19 bundle: `logic --markdown` now writes 740 of
   997 rules with at least one call and 691 with at least one state read.

4. **Found while building: redrawn-art side-by-side needed the asset content
   hashes, which `diff.assets.AssetChange` discarded after classifying an asset
   as redrawn.** Added `old_hash`/`new_hash` (default `None`, so every existing
   caller and test is unaffected) so the app can fetch the actual bytes through
   `BlobStore.read` rather than re-deriving the hash comparison itself.

5. **Found while building: `jinja2` is declared in `requirements.txt` ("Wiki
   output") but was imported nowhere in the tree.** Decisions 31/42's "no new
   dependency" reasoning assumed an existing usage to match voice against; there
   wasn't one. **Answered 2026-08-26: use it anyway** -- it satisfies "no new
   dependency" literally, and the app is simply its first real user.

## Acceptance

- [x] `python -m idleonwikibot app` serves all three views against the existing archive.
      Verified live against the real archive (5 captures, 1.19 installed):
      index, changelog (1.18→1.19: 278 changed rules, 5/61 repos changed,
      matching the CLI's own numbers), rule browser (997 rules), data browser
      (61 repositories, 24,261 rows) all served and exercised in a browser.
- [x] The changelog renderer is called by both the app and the standalone file,
      and the standalone file renders with no server running. Both call
      `store.report.build_changelog`; `app.views.changelog_context` additionally
      calls `diff.assets.diff_assets` directly (the same function
      `store.report._assets` calls) because the flattened `Comparison.body` text
      cannot carry the actual bytes a side-by-side image needs.
- [x] The rule browser can filter to rules flagged as containing residue.
      Verified client-side: "AtomBonuses" + residue-only narrows 997 rules to 5.
- [x] Selecting a different archived version changes what every view shows.
- [x] An uncaptured installed build is reported as such, naming the command to
      run. (Currently reports "captured as 1.19" against the real install,
      which is the other branch of the same check, also verified.)
- [x] No new dependency. `jinja2` (already declared, previously unused --
      question 5 above), `http.server`/`webbrowser`/`mimetypes` (stdlib).
- [x] Tests, ruff, mypy clean. `pyproject.toml`'s mypy `files` list gains `app`.
      475 tests (32 new), clean over 34 files touched or added by this task.

## What was built

`app/` -- `build_status.py` (decision 45's check), `crossref.py` (question 2),
`views.py` (pure context-builders per page, unit-testable without a server),
`server.py` (stdlib `http.server` + jinja2 wiring). `templates/app/` -- one
jinja2 template per page; the rule and data browsers ship the full JSON to the
browser once and search/filter client-side, per the brief's own sizing
argument. `cli.py` gained the `app` subcommand.

`store.archive.Archive.resolve_pair` -- `cli.py`'s private `_two_captures`,
promoted to a method both the CLI's `changelog` command and the app's changelog
view call, rather than importing across the `cli.py` ↔ `app` boundary (which
would have been circular: `cli.py` imports `app.server` for the new
subcommand) or duplicating the label-resolution logic a second time.

## Depends on

- **Task A01**, for the archive and the blob store. Needs at least two captures
  before the changelog view can be checked. (Satisfied: five captures on disk.)
- **Task A05**, for the changelog renderer it calls. (Absorbed into Task A01.)
- **Task A06** is not a hard dependency, but the rule browser is much less useful
  before it, and the residue filter has nothing to filter on. (Landed.)
