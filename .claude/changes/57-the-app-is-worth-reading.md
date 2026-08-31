---
task: 57
bump: minor
format: false
renderer: false
---

# Task 57 — The app is worth reading

`format: false` and `renderer: false` are measured, not assumed. Nothing here
touches what a capture stores or how a rule is written into it: `changelog
1.20b 1.20d` is **byte-identical** to a run captured before the first commit,
and the archived artefacts are neither read differently nor written at all.
The app renders and writes no export artefact.

---

## What changed

**Phase 1 — the page's own sentences.** The three `.mbs` table links pointed at
`/assets` and `/sprites`, neither of which is a route, so both answered 404 —
and the sentence was wrong a second way nobody had noticed: *"there is no
parser for it"* is false for `resources.mbs` and `scenes.mbs`, and the reports
it would have pointed at are single-capture naming worklists that cannot say
what moved between two builds. Each table now names the section it decodes
into, and the sections comparison at the top of the same page reports it. An
unchanged byte count is no longer offered as evidence.

**Phase 2 — every version picker is in build order.** Four call sites were on
`archive.entries()`, so every picker listed the two newest builds at the bottom
under `1.00`. `views.picker_versions` is the app's one answer, and a test walks
the syntax tree of every module under `core/app/` to refuse a second.

**Phase 3 — the changelog is a document.** The index renders from each
comparison's `result`; `Comparison.body` is untouched and the CLI owns it. A
repository's page is two columns with collapsible entities, nested field
headings and struck-through old values; categories are tabs with no framework.
A nested field is opened three containers deep — measured — so one changed drop
no longer reports all nine. A file's name heads its entry above its pictures at
every width, and no page scrolls sideways.

**Phase 4 — the rule extract is highlighted, and the colours have a key.** By
the same classifier the rule browser uses, on the server. Three colour systems
share the page and they are settled by being three languages: a mark carries no
text colour, so a green token cannot read as an added line. The key is
generated from `Kind` and raises if a member arrives undescribed.

**Phase 5 — a third pane.** `core/diff/pictures.py` and a `/diff` route paint
every changed pixel of a redrawn picture. Both sides go onto the same plate
first, so a transparent pixel's hidden colour is not a change and a real alpha
change still is. A resized pair is refused rather than stretched.

**Phase 6 — `docs/app.md`.** Written last, linked from the README, and its
route table checked against the server in both directions by a test.
`overrides/README.md`'s `WRITTEN BY CODE` table is corrected: it said three
files, and 69 of 93 say yes.

---

## New surface

- `core/diff/pictures.py` — compare two pictures, draw the third pane.
- `GET /diff/<old>/<new>.png` — that pane. 409 for a pair that cannot be
  aligned.
- `views.picker_versions`, `views.colour_key`, `views.marked_rule_html`.
- `diff.changelog.VALUE_DEPTH`, `FieldLine.inside`, `RowLine.groups`,
  `PatchPages.by_category`.
- `docs/app.md`, and `templates/_colour_key.html`.

## Tests added

`tests/test_picture_diff.py` and `tests/test_app_docs.py` are new; the rest
extend `test_app_views.py`, `test_app_server.py` and `test_changelog_pages.py`.
No test was removed and none was weakened.
