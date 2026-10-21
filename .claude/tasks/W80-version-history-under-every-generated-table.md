# Task W80 — Version history under every generated table

**Model:** Sonnet 5.5 · **Size:** M

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its "Code that lasts" section above all. **Lean**: fewest calls, batched scripts, short reports.

## Source

The maintainer, 2026-10-21: version history on each page, drawn from the changelog data pages the bot makes (`Module:Changelog/<build>/data.json`), the last 5 builds shown. Starts after W79 has put the stable row key in the data.

## The work

1. **A `Module:GameTable` option**: under a generated table, a collapsed "Version history" box, newest first: for each of the last 5 builds that changed the table's system, its rows' changes (field before → after, new rows, removed rows struck through), matched by place system and row key; older builds as links to `Changelog/<build>#<system anchor>`. Every bot table gets it from its subject's place, with no article edit.
2. **Read the changelog pages, no new data**: the box loads the last 5 builds' data pages (1.23's is 210 KB). Measure first on sandbox copies of Spelunking and Alchemy (render time, post-expand bytes). If too slow, the bot writes a small per-system index beside each changelog page from the same data, and the box reads that; agree on the numbers with the maintainer.
3. The fold carries the ▾/▸ arrow as GameTable's sections draw it; checked at 375 px and desktop.

## Acceptance

Every generated table's box shows its system's last 5 changes, renders under the include cap on the largest pages, and needs no article edit. **CHECK, DON'T RECALL.**
