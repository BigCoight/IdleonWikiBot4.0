# Not yet read: tables, code, and the update report

The maintainer's answers of 2026-10-06, taken in the question round for the
"Not yet read" pages and the update report. Measurements are 1.22's.

## Which columns a repository reads: recorded, not declared

- Every repository is loaded with sections that record each index read, by
  `(section, depth)`; a row iterated or sliced whole counts as fully read. The
  repository reading is the innermost one the loader is building.
  **Why:** 58 of 424 models declare columns, and a declared `at(N)` does not say
  which section it indexes (`SailingIsland` declares `at(1)`..`at(4)` for
  `IslandInfo`; `IslandInfobox` is read in code). The prototype loads all 424
  repositories in 69 s and sees 173 sections; dict-rooted sections (30) need the
  same recording on mappings.
- Measured: handlers read 1,486 `Section[...]` spellings, 1,006
  `(section, last index)` pairs over 213 sections (the brief's 650 is not
  reproduced by either count). Of those, 246 pairs are in sections no repository
  reads and 13 are columns of read sections no repository reads, e.g.
  `IslandInfobox[*][0]`, `[1]`, `[5]`, `[6]` (SailingIslandRepo reads `[2]`..`[4]`).

## One entry on "Not yet read: code" is a structure, not a body

- Entries are literal arrays of 4 or more, packed number strings
  (`"5 15 25 50 150 5555"`), if/elif chains of 3 or more arms on one subject
  yielding literals, `return <literal>` branches, and runs of string literals;
  ranked by literal count. Identical structures in several bodies are one entry.
  Even-length runs of small integers in handlers (screen coordinates) are
  filtered.
  **Why:** ranking whole bodies by literal count puts drawing handlers first
  (`ActorEvents_741._event_6`, 411 literals, mostly `86400` and screen
  positions); the structure prototype gives 316 structures in 196 bodies with
  about 8 of the top 20 noise, mostly coordinates, before the filter.
- The noise rate is re-measured on the final top 20.

## Code read by a fact is found by tracing the readers

- The facts pass is run with a source that records every byte range a reader
  slices; a structure is read when its literals fall inside those ranges.
  **Why:** 121 of 184 facts read the whole file and declare no location. Example:
  `RunCodeOfType.Costs2TypeAnvilPA` (25-arm chain) ranks second but is read by
  `anvil_point_costs`.
- Measured: tracing body-level touches is too broad -- `companion_legacy_odds`
  slices 4,595 bodies and `button_bonuses` 1,292 while searching -- so the test
  is on the structure's literal nodes, not the enclosing body. 96 of 121
  whole-file facts touch 3 bodies or fewer. Tracing facts one at a time took
  733 s; all facts in one pass keep the shared query cache.

## Repository problems are saved by the export

- `export_all` writes each repository's problems to `problems.json` beside
  `sources.json`; the report compares it with the previous build's.
  **Why:** `Version.problem()` keeps unattributed warnings in memory only, so a
  previous build's problems are otherwise unknown. Existing exported files keep
  their shape.

## Measured facts for the build filter

- Handlers: 458 on 1.21, 462 on 1.22; 4 new, 78 changed, 0 removed.
- Fact refusals on 1.22: none (the manifest's `_customblocks` entry is
  `extracted`, 126 records).
- Sections: 311 extracted on 1.22, 196 read by a declared repository, 115 read
  by none.
