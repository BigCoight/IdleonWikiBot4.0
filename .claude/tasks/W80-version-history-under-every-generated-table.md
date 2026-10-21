# Task W80 — The History section's design (design only)

**Model:** Opus · **Size:** L

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its "Code that lasts" section above all. **Lean**: fewest calls, batched scripts, short reports. This task may change the bot's changelog code, subjects and modules: it fixes both sides.

## Source

The maintainer, 2026-10-21, with two references: Genshin Impact's "Change History" (version → nested bullets) and the Terraria wiki's "History" (per version, one line per change, "Introduced" last). Answers:

- **Where**: a History section on entity pages (an item, enemy, talent, NPC: changes to that one thing) and on system pages (Spelunking, Arcade: its tables' changes, grouped by table). Added automatically through the infobox and `Module:GameTable`, with no article edits.
- **Detail**: every **changed** field, before → after. Not every new field: a new table or new rows are one line ("Table Jade Emporium added", "12 rows added") linking to the changelog page. Long histories need smart compacting, pagination or collapsing so they fit.
- **Introduced**: the first archived build holding the row, as "Introduced"; rows already in the earliest archived build show "Introduced: before 1.00".
- The full changelog (`Changelog/<build>`) is linked for more.

## Scope (the maintainer, 2026-10-22)

**This task designs; it does not build wide or backfill.** Its deliverables are the agreed sandbox mock-ups and a written spec in `.claude/context/decisions/history-design.md`: the History section's look and compacting rule, the per-system slice's data shape (fields, keys, introducing build, split rule), how entities gather rows across systems, and how the drawing loads the slices. Prototype code that draws the mock-ups may be committed as the start of the module. **W84 builds it**: the slices in the changelog writer, the drawing on every page, and the history backfill with the changelog backfill.

**Two layers, so an update or a restructure never re-compares old builds** (the maintainer, 2026-10-22):
- **Stored changes**: each build pair's comparison is saved once, by repository and stable row key, as the raw change (field, before, after, row added or removed). Comparing two builds is the only expensive step and happens once per pair.
- **Drawn history**: the changelog pages and the per-system History files are built from the stored changes by regrouping (places, sibling tables joined by key, labels, compare-whole sentences, player-facing fields). Rebuilding them takes seconds.
- **A new build** adds one comparison and one entry to the systems it changed; nothing older is touched.
- **A restructure** (Arcade Bonus and Arcade Bonus Cost joined into one system, a system moved to another area, a field hidden or renamed, a row renamed) changes only the drawn layer: rebuild it from the stored changes and send the pages that differ (`--changed-only`).
- **A change to what is compared** (a bug in the comparison, a repository that now reads more from old builds) re-compares only the repositories it touches, over the pairs that hold them, and keeps every other stored change.
- A test holds the line: drawing the history twice from the same stored changes gives identical pages, and regrouping never calls the comparison.

The spec in `history-design.md` states this split and the stored change's format.

## The work

1. **Design first, agreed before building wide** (as W79 did): on 1.23's real data, sandbox mock-ups of an item page, a talent page, Arcade and Spelunking (the largest), at 375 px and desktop, with the compacting rule (e.g. newest versions open, older folded; a cap per version with "…and N more"; a table folded per system). The maintainer may redesign; change until agreed.
2. **The slice**: when the bot writes `Module:Changelog/<build>/data.json`, it also writes per-system history pages (`Module:Changelog/history/<area>/<system>/data.json`): every build that changed that system, newest first, rows keyed by the stable row key (W79), with each row's introducing build. Built from the changelog data only, rewritten whole on each update; W84's backfill writes them for every build. Split by row range where one passes the 2 MB cap.
3. **Entities across systems**: an entity page's history gathers its rows from every system that keys rows by it (an item's own row, its recipes, its drops), through the places and keys the repositories declare, never a hand list.
4. **The drawing**: one function in `Module:Changelog` drawing a History section for a page (entity or system), called by the infobox modules and by `Module:GameTable` once per page, loading only the slices the page needs; measured on Spelunking and Alchemy (render time, post-expand bytes) before publishing.
5. Sends with a dry run and the maintainer's go; the infobox and GameTable changes built on their live text.

Runs before or beside W84: W84's backfill fills the same slices for older builds; agree the slice's shape here first so W84 writes it.

## Acceptance (superseded by the scope above: design agreed and spec written)

Agreed design live on the sandbox, then every entity and system page carries its History from the slices, every changed field listed, compacted to fit the include cap on the largest pages, introduced lines from the archive. **CHECK, DON'T RECALL.**
