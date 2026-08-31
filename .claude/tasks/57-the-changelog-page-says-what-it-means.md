# Task 57 — The changelog page says what it means

The changelog page in the app is right and reads wrong. Two areas, both reported
by the maintainer from the rendered page on 2026-08-31: the block for files with
no picture in them, and the rule extract, which is the one place the colour
engine built for exactly this is not used.

## Phase 1 — The block for a file with no picture

Five things, measured in `core/app/views.py:317-348` and
`templates/changelog.html:74-101`.

- **"read from the report below" is a link to another page.** It goes to
  `/assets` or `/sprites`. Nothing is below.
- **One sentence, two destinations, no reason given.** `behaviors.mbs` and
  `scenes.mbs` point at `/assets`; `resources.mbs` points at `/sprites`. The
  wording is identical, so the reader cannot tell why one differs, or which of
  the two would answer their question.
- **The byte counts are offered as evidence and are often not.**
  `scene-3.mbs` renders *"1,324 bytes before and 1,324 after"* — the same number
  twice, under a sentence that says it changed. **Say the size did not move and
  the change is inside**; a reader who sees one number twice concludes the page
  is broken.
- **`scenes.mbs` and `scene-3.mbs` sit next to each other and are different
  kinds of thing.** One is the table the scene names come out of; the other is a
  single scene. They differ by three characters and get two unrelated
  explanations. **Distinguish them where the reader meets them**, not only in the
  code.
- **The filename comes after its own pictures.** Inside one `.side-by-side` the
  two `<figure>` images precede the `<figure>` holding
  `preview.change.describe()`. On a viewport that wraps, a picture pair sits
  above its own name and directly beneath the previous entry's text, so it reads
  as belonging to the entry above.

## Phase 2 — The rule extract is not highlighted, and nothing says what a colour means

- **The colour engine is used on one page only.** `views.py:556` builds
  `formula_html` for `RuleBrowserContext`. The changelog's rule extract is plain
  text: the diff stripe carries the only colour on it, which is why a reader
  seeing green there reads *added*, and reads every other token as unclassified.
  **The changelog is where a rule is read most often.**
- **There is no key, anywhere in the app.** `Kind` has **17 members** — keyword,
  ours, invented, save, cache, table, call, number, string, annotation, proposal,
  marker, span, comment, operator, punctuation, plain. Three of them (`save`,
  `cache`, `table`) exist because the maintainer asked for those reads to be
  told apart, and nothing on the page says which colour is which.
- **The two colour systems must stay apart.** Diff colour says *what moved*;
  syntax colour says *what a token is*. On a highlighted extract both are present
  at once, and a green token must not be mistakable for an added one. Decide how
  they coexist and say so — this is the substance of the phase, not a detail.

**Do not build a second classifier.** `views.py:449` already records why
`formula_html` is built server-side: *"a second classifier written in JavaScript
would disagree with this one about what a token is, and nothing would fail when
it did."*

## Already decided

Decisions 22 and 94 stand. The colour engine's kinds and their meanings are Task
49's and are not reopened — **this is about where they are shown and whether a
reader can tell what they mean.** The maintainer has already ruled on two of
them: the `?blah` proposal colour stays, and the comment lines are fine as they
are.

## Acceptance

- **No sentence on the page points "below" at something that is a link
  elsewhere.** Paste the new wording for all three tables.
- **A reader can tell why `resources.mbs` goes somewhere different** from
  `behaviors.mbs` and `scenes.mbs`.
- **An unchanged byte count is never printed twice as though it explained
  something.** Paste the `scene-3.mbs` case before and after.
- **A file's name appears before its pictures**, at every width. Say which widths
  you checked.
- **The changelog's rule extract is highlighted by the same classifier as the
  rule browser** — one classifier, server-side, no second implementation.
- **A key is reachable from the page**, covering every kind that can appear on
  it, and it is generated from `Kind` rather than typed out, so a new kind cannot
  go missing from it.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`core/app/views.py:317-348` for the unrenderable block and `:449-556` for where
highlighting is built; `templates/changelog.html:74-101` for the layout;
`core/logic/highlight.py` for `Kind` and `to_app`;
`core/diff/changelog_render.py` for how the same marks are drawn outside the app.
