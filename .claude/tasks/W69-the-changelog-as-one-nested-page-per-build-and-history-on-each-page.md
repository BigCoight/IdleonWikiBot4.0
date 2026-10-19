# Task W69 — The changelog as one nested page per build, and history on each page

**Model:** Opus · **Size:** L · **Touches:** the changelog data (`core/diff`, `wiki-changes`), a new `Module:Changelog` and its data pages, subjects' data pages (a `history` field), the update-day checklist and order, `docs/workflow.md`, the guide

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.** **Lean**: fewest calls, batched scripts, short reports.

## What the maintainer chose (2026-10-20)

Today `wiki-changes` writes one page per changed repository (`Changelog/1.22/Arcade Bonus`, ...), each drawn by a `{{patchnote|...}}` call per field. For 1.23 that was 88 pages, most of them plumbing, code facts or server history, and three repositories that had broken on 1.23 would have published false changes. The maintainer chose, from a mock-up built on the real 1.23 changes (`.claude/context/changelog-mockup-nested.html` and `.jpg`):

### A. One page per build: `Changelog/<build>`

- **Drawn by one module call** (`{{#invoke:Changelog|build|1.23}}`) from a data page the bot writes (`Module:Changelog/1.23/data.json`), never a template per row: the page must stay clear of the 2 MB include cap and parse fast.
- **The nested structure of the old pages, kept**: a picker of area cards with counts at the top; then, each foldable: **area** (World 7, Arcade, Items...) → **system** (Sailing Artifact) → **Changed** and **New** side by side → **row** (Moai Head) → **field** (Click height 58 → 98) → **sub-field** (a bonus curve's Kind and Per). Removed rows struck through.
- **Bounded**: each system shows a set number of rows (about 25), then "…and N more".
- **Readable**: the wiki's names for fields and rows (not `Cost mantissa` or a game text as a row name), the game's `{`/`}` placeholders filled as the subject pages fill them, a field and its quantity merged ("Tier 7: +750% faster", not "bonus" and "bonus qty" apart).
- **Gameplay only**: each repository is marked once as gameplay or plumbing (with a test that every repository is marked); code facts and server history are never published. On 1.23 that is about 41 systems.

### B. History on each thing's own page

Rows that changed carry a short `history` field in their subject's existing data page (the last few builds); the module that already draws the row adds a folded "History" line ("1.23: Tier 7 added"). No new template and no new call on the page (W67 already keeps the Arcade's history by rotation this way).

### C. Guards, so 1.23 does not repeat

- A repository that builds no rows on the new build, or logged a problem, gets no changelog entry: it is listed on the update-day checklist as a break (1.23: Statue Flair, Cooking Meal Level Cost and Minehead Opponent Fight broke; the first two were fixed by W67/W66, Minehead on `main` 8f5062bd).
- The changelog is the last publish step on update day, after every fix is merged and facts regenerated (`docs/workflow.md`, the guide, `.claude/prompts/standing-update-day.md`).
- A formula reading a save value the bot has never bound uses a new account's value and is listed on the checklist, instead of refusing the whole repository (three repositories broke this way on 1.23). If this belongs in the rule evaluator (the Master Architect's), message it the change rather than building it.

## How it runs

1. **A short round**: the gameplay/plumbing marking (a list on real repositories), the row cap, the area grouping; then the module on the sandbox with 1.23's data, at 375 px and desktop, for the maintainer's go.
2. **Build and test** the data format, `Module:Changelog`, the history fields, the guards.
3. **Publish 1.23**: `Changelog/1.23` and its data page, with the maintainer's go. The old per-repository pages for 1.20 to 1.22 stay as they are unless the maintainer asks otherwise.

## Acceptance

`Changelog/1.23` renders from one call, nested as above, no error at 375 px or desktop, under the include cap; history lines on the changed rows' pages; the three guards in place and tested. **CHECK, DON'T RECALL.**
