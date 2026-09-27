# Task A57 — The app is worth reading

**Absorbs Tasks A58 and A59 under decision 94.** Everything the maintainer reported
off the rendered app on 2026-08-31, in one pass, by one worker who ends up
documenting what they built.

Six phases. **Order matters**: 1–2 are corrections that survive any layout, 3 is
the rearrangement, 4–5 decorate the new structure, 6 writes it down.

---

## Phase 1 — What the page says is wrong

- **"read from the report below" is a link, and the link is dead.** It points at
  `/assets` or `/sprites`. **Neither is a route** — the server answers `api`,
  `blob`, `changelog`, `commands`, `data`, `review`, `rules` — so both return not
  found. Nothing is below, and nothing is at the other end. The reports exist as
  files under `reports/`: `asset-families.md`, `sprite-grids.md`,
  `shipped-names.md`, `unnamed-images.md`. **Decide where the link goes** and make
  the answer the same for all three tables.
- **One sentence, two destinations, no reason given.** `behaviors.mbs` and
  `scenes.mbs` point at one report; `resources.mbs` at another. Identical wording.
- **The byte counts are offered as evidence and often are not.** `scene-3.mbs`
  renders *"1,324 bytes before and 1,324 after"* — the same number twice — under a
  sentence saying it changed. **Say the size did not move and the change is
  inside.** A reader who sees one number twice concludes the page is broken.
- **`scenes.mbs` and `scene-3.mbs` are different kinds of thing** and differ by
  three characters. One is the table the scene names come out of; the other is a
  single scene. Distinguish them where the reader meets them.

## Phase 2 — Every version picker is in capture order

The changelog's dropdowns list `… 1.04, … 1.00, 1.20c, 1.20d` — the two newest
builds at the **bottom**, under `1.00`. That is `archive/index.json`'s capture
order: 48 builds were swept in one afternoon and the later ones appended.

**The fix exists and four call sites were missed.** `Archive.in_build_order()`
returns `1.00 … 1.20d` correctly. `views.py:40-55` records this same bug being
fixed for the *default* version and names the picker as still wrong:

> *"This read `reversed(archive.entries())` and therefore defaulted both browsers
> to 1.00 while the picker beside them listed 1.20b first."*

Still on `archive.entries()`: `views.py:404` (changelog), `:561` (rules), `:650`
(data), `:892` (review). `:703` and `:742` already do it right — copy those.

**Do not write a version comparator.** The developer renumbered, so `1.19` is
newer than `2.35`; `in_build_order` reads the recorded order for exactly that
reason. A label sort looks correct only because no `2.x` capture exists today.

## Phase 3 — The changelog is a document, not a transcript

*"I feel like all pages can be formatted better. See how the wiki formats the
diffs."*

**This is not a stylesheet job.** `Comparison.body` is a pre-rendered **string** —
34,077 characters for the data comparison on 1.20b → 1.20d — and the template
prints it. The page never sees structure.

**The structure is beside it, unused.** Every `Comparison` also carries `result`:

```
ExportDiff  -> repos: list[RepoDiff]
RepoDiff     (name, category, added, removed, changed, unchanged, only_in, rows, order)
RowChange    (key, fields: tuple[FieldChange])
FieldChange  (field, before, after)
```

**Render from `result`. Leave `body` to the CLI**, which is what it was written
for — a `changelog` run must come out byte-identical.

What the wiki does, from the maintainer's screenshots — **the specification, not
the markup behind it**:

- **Two columns, CHANGES and NEW.** New and changed are different news.
- **Collapsible titled groups** per type or entity — *Card*, *Glowfish*.
- **Tabs by category** — `RepoDiff.category` already carries it.
- **One line per field, old struck through**: `Drop Chance: ~~2e-07~~ => 1.5e-07`.
- **Nested headings inside one entity** — Glowfish becomes *Map Data*, *Drops*,
  *Details*.
- **A new entry shows no old side**: `Sell Price: => 1`.
- **The file's name is the entry's title**, above its pictures at every width —
  today it is a third column beside them and falls below them when the row wraps,
  where it reads as belonging to the entry above.

**The part that is not presentation.** `FieldChange` stops at the field:

```
FieldChange(field='drops', before={... 9 drops ...}, after={... 9 drops ...})
```

One changed drop reports all nine. The wiki indexes in and shows the two that
moved. **Element-level diffing inside a nested field is new work.** State the
depth limit and the reason — `drops` keyed by index is tractable; recursing into
arbitrary structure renders a wall.

## Phase 4 — The rule extract is not highlighted, and nothing says what a colour means

- **The colour engine runs on one page.** `views.py:556` builds `formula_html`
  for `RuleBrowserContext` only. The changelog's rule extract is plain text, so
  the diff stripe carries the only colour on it — **and the changelog is where a
  rule is read most.**
- **There is no key anywhere.** `Kind` has **17** members: keyword, ours,
  invented, save, cache, table, call, number, string, annotation, proposal,
  marker, span, comment, operator, punctuation, plain. Three of them exist
  because the maintainer asked for `save`/`cache`/table reads to be told apart.
- **Three colour systems now share the page**: diff colour says what moved,
  syntax colour says what a token is, and phase 5 adds a changed pixel. A green
  token must not read as an added line. Settle this and say so.

**Do not build a second classifier.** `views.py:449` records why: a JavaScript one
would disagree with the Python one about what a token is, and nothing would fail
when it did.

## Phase 5 — A third pane: what actually changed in the picture

*"Can we add a third row to get some form of diff between the images?"*

**Measured on 1.20b → 1.20d:** 19 redrawn files have both sides viewable and
**18 of the 19 are the same dimensions**. The exception is
`assets/graphics/1x/font-734.png`, 970x1274 → 1024x1348.

- Same size: show what moved. Pillow is already a dependency.
- **Different size: say so.** Stretching one side to match fabricates differences
  across the whole picture. One case in nineteen, and it must not be the one that
  lies.
- **Transparency is the common case** — RGBA sprites cut against nothing. Decide
  how alpha is handled and say so.

## Phase 6 — The app explains itself, written last

`docs/` holds four pages and none describe the app; the README does not mention
it; `app --help` is three flags. Write `docs/app.md` **after** phases 1–5, so it
describes what exists rather than what is about to change.

- **How to get it working**, and what each page shows with an empty archive.
- **What each of the seven routes is for**, including that `/review` is the only
  page that writes and `/commands` can run `update`.
- **How to populate the fields.** `overrides/` is five folders and **only two have
  a README** — `tables/` (15 files), `sprites/` (3), `layout/` (3) have none.
  Every TOML declares `WRITTEN BY CODE:` in **its own header**, and the answer
  differs inside one directory, so **do not generalise per folder.**
- **`confirmed` binds and `proposed` does not** — decision 22 in everyday clothes,
  and it explains most of what a reader finds confusing.
- **Where everything is**: `archive/` never regenerable, `generated/` deletable,
  `overrides/` hand-maintained, `reports/` generated. Link
  `docs/architecture.md`; do not restate it. **Link `docs/commands.md`** — it is
  generated from the argument parser precisely so it cannot go stale.

## Already decided

Decisions 22, 94 and 102 stand. Task A49's colour kinds are not reopened — the
maintainer has ruled that the `?blah` proposal colour stays and the comment lines
are fine. **Do not change what any comparison computes**: this renders the same
facts. **Do not fetch the wiki** — the screenshots are the specification, and
opening those pages crashed the app.

## Acceptance

- **Every link on the page resolves.** Paste the three table links and where they
  go.
- **An unchanged byte count is never printed twice as though it explained
  something.** Paste `scene-3.mbs` before and after.
- **All four version pickers are in build order, newest first**, and a test fails
  if a fifth appears on `archive.entries()`.
- **The page renders from `result`, not `body`**, and `changelog 1.20b 1.20d` is
  **byte-identical** to a run captured before you started. Paste the diff result.
- **16 of 165 repositories on 1.20b → 1.20d, before and after.** The rendering
  changes; the facts do not.
- **A nested field diffs element by element.** Paste the `Glowfish`/`drops` case,
  and state the depth limit with its reason.
- **A file's name is its title, above its pictures, at every width** — name the
  widths, including one narrow enough to wrap.
- **The rule extract is highlighted by the same classifier as the rule browser**,
  and **a key generated from `Kind`** is reachable from the page: add a member and
  the key gains it, or a test fails.
- **The third pane renders for all 18 same-size pairs**, and the resized pair says
  it cannot be aligned rather than showing a fabricated diff.
- **`docs/app.md` exists and is linked from the README.** Every route the server
  answers is described and no route is described that it does not answer — both
  directions checked. Every command line in it was run.
- No page scrolls sideways; every group collapses cleanly with 165 repositories.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`core/app/views.py:40-55` (ordering), `:317-348` (the unrenderable block),
`:449-556` (highlighting, and why it is server-side);
`core/diff/data.py` for `ExportDiff` and friends; `templates/changelog.html`;
`core/logic/highlight.py` for `Kind`; `core/diff/changelog_render.py` for the CLI
renderer that must keep working; `core/store/archive.py:399` for
`in_build_order`; `idleonwikibot/overrides/README.md` for phase 6's tone — it is
the best document in the repository and it stayed true because it says what a
folder *claims* rather than listing what it holds.
