# Task 57 — The changelog page says what it means

The changelog page in the app is right and reads wrong. Two areas, both reported
by the maintainer from the rendered page on 2026-08-31: the block for files with
no picture in them, and the rule extract, which is the one place the colour
engine built for exactly this is not used.

## Phase 1 — The block for a file with no picture

Five things, measured in `core/app/views.py:317-348` and
`templates/changelog.html:74-101`.

- **"read from the report below" is a link, and the link is dead.** It points at
  `/assets` or `/sprites`. **Neither is a route** — the server answers `api`,
  `blob`, `changelog`, `commands`, `data`, `review`, `rules` — so both return not
  found, as the maintainer reported on 2026-08-31. Nothing is below, and nothing
  is at the other end either.

  The reports themselves exist as files under `reports/`: `asset-families.md`,
  `sprite-grids.md`, `shipped-names.md`, `unnamed-images.md` among them.
  **Decide where the link should go** — a real page, the generated file, or no
  link and a sentence naming the report and the command that writes it — and
  make the answer the same for all three tables.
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
- **The file's name is not its title.** Inside one `.side-by-side` the two
  `<figure>` images precede the `<figure>` holding `preview.change.describe()`,
  so the name is a third column beside the pictures — and on a viewport that
  wraps it falls *below* them, directly beneath the previous entry's text, where
  it reads as belonging to the entry above. The maintainer, 2026-08-31, looking
  at `assets/data/PlatE10.png` set to the right of its own two pictures: *"make
  the image name the title, it's a bit confusing looking at it."*

  **The name heads the entry.** One heading, above the pair, at every width — not
  a caption, not a column. The two `<figcaption>`s under the pictures already say
  which build each side is; the name says which file they are.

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

## Phase 3 — Every version picker is in capture order, and one already knows better

The changelog's `old`/`new` dropdowns list `… 1.04c, 1.04b, 1.04a, 1.04, … 1.00,
1.20c, 1.20d` — the two newest builds at the **bottom**, under `1.00`. That is
`archive/index.json`'s capture order: 48 builds were swept from Steam in one
afternoon, and 1.20c and 1.20d were captured on later days and appended.

**The fix already exists and these four call sites were missed.**
`Archive.in_build_order()` returns `1.00 … 1.20d` correctly and the changelog
report already uses it. `views.py:40-55` records the same bug being fixed for the
*default* version and names the picker as still wrong:

> *"This read `reversed(archive.entries())` and therefore defaulted both browsers
> to 1.00 while the picker beside them listed 1.20b first."*

Still on capture order, all four `versions=archive.entries()`:

| line | context |
| --- | --- |
| `views.py:404` | `ChangelogContext` |
| `views.py:561` | `RuleBrowserContext` |
| `views.py:650` | `DataBrowserContext` |
| `views.py:892` | `ReviewContext` |

`views.py:703` and `:742` already do it right, so copy those rather than invent a
sort.

**Do not write a version comparator.** Build order is not a string sort and not a
semver sort: the developer renumbered, so `1.19` is newer than `2.35`, and
`in_build_order` reads the recorded order out of `overrides/archive/versions.toml`
for exactly that reason. A worker that sorts labels numerically will look correct
today — there are no `2.x` captures — and be wrong the moment one is recovered.

## Phase 4 — A third pane: what actually changed in the picture

Two pictures side by side leave the reader to spot the difference, and on a
sprite a few dozen pixels wide that is not reasonable. The maintainer,
2026-08-31: *"can we add a third row to get some form of diff between the
images?"*

**Measured on 1.20b → 1.20d:** 19 redrawn files have both sides viewable, and
**18 of the 19 are the same dimensions**. The exception is
`assets/graphics/1x/font-734.png`, 970x1274 → 1024x1348.

- **Where the pair is the same size, show what moved.** Pillow is already a
  dependency; nothing new is needed.
- **Where it is not, say so rather than inventing an alignment.** A resized
  picture has no honest per-pixel diff, and stretching one side to match
  fabricates differences everywhere. One case in nineteen, and it must not be the
  one that lies.
- **Transparency is the common case.** These are RGBA sprites cut against a
  transparent background: a diff that treats alpha as white will report every
  transparent pixel as unchanged-but-visible, or every one as changed. Decide how
  alpha is handled and say so.
- **The third pane obeys phase 1's layout and phase 2's colours.** It is a third
  `<figure>` under the same heading, it opens large like the other two, and
  whatever colour marks a changed pixel must not read as the diff green that
  means *added line*.

**Bring this as a rendered example before building it.** How a difference is
drawn — changed pixels highlighted, a heat overlay, old-under-new — is the
maintainer's call and cannot be judged from a description.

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
- **A file's name is the entry's heading, above its pictures, at every width.**
  Say which widths you checked, and include one narrow enough to wrap.
- **The changelog's rule extract is highlighted by the same classifier as the
  rule browser** — one classifier, server-side, no second implementation.
- **A key is reachable from the page**, covering every kind that can appear on
  it, and it is generated from `Kind` rather than typed out, so a new kind cannot
  go missing from it.
- **Every version picker in the app is in build order, newest first** — all four,
  and a test that fails if a fifth appears on `archive.entries()`. Paste the
  changelog dropdown's new order.
- **Every link on the page resolves.** Paste the three table links and where
  they now go; a 404 from the changelog is the defect that started this phase.
- **A third pane shows the difference for all 18 same-size pairs**, and the one
  resized pair says it cannot be aligned rather than showing a fabricated diff.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`core/app/views.py:317-348` for the unrenderable block and `:449-556` for where
highlighting is built; `templates/changelog.html:74-101` for the layout;
`core/logic/highlight.py` for `Kind` and `to_app`;
`core/diff/changelog_render.py` for how the same marks are drawn outside the app.
