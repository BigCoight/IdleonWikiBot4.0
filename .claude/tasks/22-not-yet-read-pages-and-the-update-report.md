# Task 22: The "Not yet read" pages and the update report

**Model:** Opus · **Effort:** `medium` · **Size:** M · **Depends on:** Task 21
(source stamps, declarations) · **Touches:** `core/app/` (new pages),
`core/store/update.py`, a coverage module, `tests/`

Part 2 of the maintainability series (21–25), scoped by the maintainer on
2026-10-06.

## What and why

The maintainer wants the bot easy to maintain. After an update, the question is
"what does this build hold that the bot doesn't read?", and today answering it
means hunting. The maintainer asked for two lists, working names "Unrepod" and
"Unfacted". Their page titles are **"Not yet read: tables"** and **"Not yet read:
code"**, so a future maintainer reads them without our vocabulary.

Most of the data exists already:
- `tests/test_unread_sections.py` finds the sections no repository reads.
- Task 11's handler export lists each handler's `Section[column]` reads:
  650 pairs on 1.22, 431 of them read only outside the rule functions.
- Columns still unnamed carry `asked=True`.

## What to build

1. **"Not yet read: tables"** lists:
   - sections no repository reads;
   - **columns the game reads but no repository exports**, from Task 11's lists
     against the repositories' columns;
   - exported columns still unnamed.

   Each entry shows its size and the code that reads it, linked.
2. **"Not yet read: code"** lists handlers and rules holding literal data that
   no fact or rule reads:
   - threshold chains, literal arrays, `_customBlock_` branches returning
     constants, and runs of string literals;
   - ranked by how many literals they hold.

   The heuristic is the question round's to settle. Show its top 20 on 1.22 and
   say how many are noise.
3. **Both filter to "new in this build"** against the previous capture: new
   sections, new columns, and new or changed handlers (Task 11 counted 78 changed
   between 1.21 and 1.22).
4. **The update report.** `update` ends by writing one report page, linked from
   the app's index:
   - **what broke:** facts that refused, and repositories with new problems;
   - **what's new:** both lists, filtered to this build;
   - **what changed:** the changelog's summary.

   An update becomes: run one command, read one page, work down the list.
5. **Each entry links to where it would be done**: the labelling screen
   (Task 23) or the capture view (Task 25). Until those exist, it links to the
   section on `/data` and the handler on `/handlers`.

## Acceptance

- Both pages render on 1.22 with counts. The "new in this build" filter is shown
  on 1.21 → 1.22.
- The "Not yet read: code" heuristic has its noise rate measured on its top 20.
- `update` on 1.22 writes the report page, and it lists every refusing fact.
- The touched tests, `ruff`, and `mypy --strict` on what you touch.
