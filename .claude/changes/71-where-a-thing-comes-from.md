---
task: 71
bump: minor
format: true
renderer: false
---
- Every item's sources are gathered from six more routes, and each source now
  names the repository it was read out of. Items with no source at all:
  **732 -> 574**; genuinely unaccounted, placeholders set aside: **673 -> 527**.
  `SourceRepo` goes from 1,684 rows and 2,771 entries to **1,971 and 6,781**.
- A seventh extraction pass reads the two calls the game hands items over with,
  and a new `CodeGrantRepo` joins them to the item list. It is where the
  purchasable bundles come from -- 24 of them, naming their own contents -- along
  with the pachinko machine, the event boxes and the dungeon's own drops.
  **123 of the 158 items that gained a source came this way.**
- `SourceRepo`'s drop route was reading only a monster's own list, so **98 items
  the project already knew a monster drops carried no drop source**. The shared
  tables are now read as well, with both chances multiplied through.
- Three `SourceKind` values that were declared and never emitted now are:
  `Refinery` for the nine salts, `TaskUnlock` for the task shops. Three are new:
  `Bundle`, `WeeklyShop` and `Code`.
- Every use carries a `UseKind` and every determined drop a `DropRoute` saying
  whether the monster's own list named the item or a shared table did. `UsesRepo`
  gains the five routes it never read -- the refinery, the salt lick, the town
  buildings, the lab chips and the vials.
- Which repositories may be mined at all is written down in
  `overrides/names/item_routes.toml`: **50 name an item id and 25 of them are not
  saying where it comes from**. A repository with no verdict fails the report
  rather than being swept up, and a test refuses a source whose origin is a
  mention.

**How `format` was measured.** The same capture exported with the old code and
the new: **5 of 172 repositories differ** -- `CodeGrantRepo` is new,
`SourceRepo` gains 287 rows and two fields, `UsesRepo` gains 5 rows and a kind,
`DetDropsRepo` gains a route on every entry, and `ItemRepo` changes because it
embeds sources. On the TypeScript side: two new enums (`useKindEnum`,
`dropRouteEnum`), two new models, one new data file, four changed.

**How `renderer` was measured.** Nothing under `core/logic/` is touched, and
re-extracting 1.20d with the new code leaves **every section byte-identical
except the new `_grants.json`** and the manifest that records it. The rules are
derived from those sections, so their text cannot differ.

**Nothing lost a source.** Checked directly against the previous export: of the
items sourced before, none is unsourced now.
