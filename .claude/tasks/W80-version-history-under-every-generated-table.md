# Task W80 — Version history under every generated table

**Model:** Sonnet 5.5 · **Size:** M

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its "Code that lasts" section above all. **Lean**: fewest calls, batched scripts, short reports.

## Source

The maintainer, 2026-10-21: version history on each page, the **whole** history, drawn from the changelog the bot makes, as a per-system slice (the changelog transposed: one page per system across every build). Starts after W79 has put the stable row key in the changelog data and backfilled the builds.

## The work

1. **The slice**: when the bot writes `Module:Changelog/<build>/data.json`, it also writes one history page per system, `Module:Changelog/history/<area>/<system>/data.json`: every build that changed that system, newest first, each with its rows' changes keyed by row. Built from the same changelog data (no second diff), rewritten whole on each update; the backfill writes them for every build. Measure the largest system's page against the 2 MB cap; one that would pass it is split by row range.
2. **A `Module:GameTable` option**: under a generated table, a collapsed "Version history" box listing every build that changed the table's system, newest first; each build folds to its rows' changes (field before → after, new rows, removed rows struck through), matched by row key, with a link to `Changelog/<build>#<system anchor>`. A page loads only the slices of the systems it draws. Every bot table gets it from its subject's place, with no article edit.
3. Measured on Spelunking and Alchemy (render time, post-expand bytes) before publishing; the fold carries the ▾/▸ arrow as GameTable's sections draw it; checked at 375 px and desktop.

## Acceptance

Every generated table's box shows its system's whole history, renders under the include cap on the largest pages, and needs no article edit; the slices are rewritten by the update from the changelog data alone. **CHECK, DON'T RECALL.**
