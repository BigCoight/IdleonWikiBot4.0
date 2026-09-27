# Task A58 — The app explains itself

**The app is undocumented.** `docs/` holds `commands.md`, `architecture.md`,
`adding-a-data-type.md` and `steam-manifests.md`, and none of them describe it.
The README, now a front door, does not mention it. `app --help` is three flags —
`--port`, `--no-browser`, `--archive-root` — and says nothing about what the
thing does once it opens.

The maintainer, 2026-08-31: *"add an app documentation file, how to get it to
work, what it can do, etc. How to populate the fields, where everything is."*

## What to build

`docs/app.md`, and whatever the answers below require.

**1. How to get it working.** What must exist before it is useful — at minimum a
capture in `archive/`, because every page reads from one. What a first run looks
like from a fresh clone, and what each page shows when the archive is empty.

**2. What each page is for.** Seven of them, and a reader cannot guess from the
nav which answers their question:

| route | |
| --- | --- |
| `/changelog` | the four comparisons for a pair of builds |
| `/rules` | the rule browser |
| `/data` | the data browser |
| `/review` | confirm or reject a proposed name — **the only page that writes** |
| `/commands` | every command, and the one place a POST can run `update` |
| `/blob/<hash>` | a picture out of the frozen store |
| `/api/...` | what the pages fetch |

**3. How to populate the fields, and where everything is.** This is the half with
no documentation at all today.

- **`overrides/` is five folders and only two have a README.**
  `names/save_indexes/` and `names/section_indexes/` explain themselves;
  `tables/` (15 files), `sprites/` (3), `layout/` (3) and `archive/` (1) do not,
  and neither does `names/` at its own level. `overrides/README.md` says what
  each folder *claims*, which is the right level and is not the same as saying
  how to add an entry to one.
- **Which files a person may edit.** 94 of 93 TOML files carry a
  `WRITTEN BY CODE:` header — every one declares itself — and the answer differs
  per file. A reader needs to know that before typing, not after.
- **The review view is the supported way to set a verdict**, and it writes one
  entry at a time into these files. Say which subjects it can write
  (`naming/store.py:61`) and what happens to the ones it cannot.
- **`confirmed` binds and `proposed` does not.** That single rule explains most
  of what a reader will find confusing, and it is decision 22 wearing everyday
  clothes.

**4. Where everything is.** A short map: `archive/` never regenerable,
`generated/` deletable, `overrides/` hand-maintained, `reports/` generated.
Point at `docs/architecture.md` rather than restating it.

## Already decided

Decisions 22 and 102 stand. **`docs/commands.md` is generated from the argument
parser and must not be restated here** — link it. Task A52 settled that the README
is a front door and that a doc which needs every task to update it is the failure
mode; **this page is written to survive the same way.**

## Acceptance

- **`docs/app.md` exists, is linked from the README**, and every command line and
  route in it was run.
- **Every route the server answers is described, and no route is described that
  it does not answer.** Both directions checked against `app/server.py`.
- **A reader can add an entry to any of the five `overrides/` folders** from this
  page plus the folder's own README, and the page says which folders lack one.
- **It says which files a person may edit and which the code rewrites**, and the
  count is measured, not asserted.
- Screenshots or transcripts are from a real run on the current build.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`core/app/server.py` for the routes; `core/app/views.py` for what each page is
built from; `core/naming/store.py:61` for what the review view can write;
`idleonwikibot/overrides/README.md` for the tone to match — it is the best
document in the repository and it stayed true because it explains what a folder
claims rather than listing what it holds.
