# Extract the script definitions from a Z.js bundle

**Model:** Opus · **Effort:** `high` · **Size:** L · **Touches:**
`core/extract/`

## What and why

Builds up to 2023 ship their game script as `distBuild/static/game/Z.js`, from
an older Stencyl exporter; later builds ship `N.js` (the maintainer, 2026-10-01).
Task 12 reads `Z.js` and captures those builds, but the extractor only reads
part of it.

**Measured on 2026-10-01**, extracting with Task 12's code:

| Build | Bundle | Sections |
| --- | --- | ---: |
| 2 April 2021, manifest `4098331884424432140` | `Z.js`, `5ed9f38993a6` | 129 |
| 19 January 2023, manifest `6382980732280806718` | `Z.js`, `155b0924eed0` | 186 |
| 1.00, 6 November 2025 | `N.js` | 297 |

What comes through: the custom lists (`ItemToCraftNAME`, `CardStuff`,
`RANDOlist`). What does not: the script definitions
(`scripts.ItemDefinitions`, `MonsterDrops`). A list access reads
`S.h.RANDOlist` in `Z.js` where `N.js` reads `RANDOlist[81]` directly; the
definition registrations differ in the same way.

## What to build

Read the definitions the old exporter writes, so a `Z.js` capture carries its
items, monsters and drops. Then re-derive the `Z.js` captures from their
archived bundles; nothing needs fetching again.

## Acceptance

- `scripts.ItemDefinitions` and `MonsterDrops` extract from both builds above.
- Section counts for both, before and after, in the report.
- The `Z.js` captures in `archive/` re-derived, and `N.js` extraction unchanged
  on 1.22 (byte-identical sections).
