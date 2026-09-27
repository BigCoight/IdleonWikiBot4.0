# Task W2 — Bring Sailing and Changelog 0.1.20 under the include limit, and split The Caverns

**Model:** Opus · **Size:** M · **Touches:** `wiki/`, the three articles, nine store modules

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.**

## 1. Two pages over the include limit

[Category:Pages where template include size is exceeded](https://idleon.wiki/index.php?title=Category:Pages_where_template_include_size_is_exceeded)
holds two pages. Both reach the 2,097,152-byte post-expand cap and stop
rendering the templates after it. Measured 2026-09-27:

| Page | Text | Calls | Template argument size |
| --- | --- | --- | --- |
| Sailing | 83,404 bytes | 302 `Sailing/shipsrow`, 90 `Icons`, 38 `Numdisplay` | 122,341 |
| Changelog/0.1.20/Items | 100,153 bytes | 2,026 `patchnote`, 335 `patchnote/item`, 284 `ItemDisplay` | 343,151 |

Each expanded template counts toward the cap once per call. Draw a repeated row
from **one module call over data**, not one template call per row. The ships
table on Sailing is a candidate for game data (`SailingMapPaths` and the boat
tables). The changelog page is a record of one old patch; splitting it or
rendering it through a module are both options.

## 2. The Caverns into subpages

[The Caverns](https://idleon.wiki/wiki/The_Caverns) is 140,825 bytes in nine
top-level sections: five villagers (Polonai, Kaipu, Cosmo, Minau, Bolaia) and
four biomes (Shallow Caverns, Glowshroom Tunnels, Underground Overgrowth,
Sentinel Passages). Split it into subpages the way W3 splits events, and move
any table whose data the game holds onto a generated template.

## 3. Blank rows from nine store modules

`ItemData`, `ItemSourceData`, `Companions`, `ArcadeShop`, `AutolinkTerms`,
`SpelunkingRocks`, `SpelunkingTunnels`, `Talents`, `TalentTabs` and `Tome` each
name `{{XStore}}` in a Lua comment, which Cargo takes as a call when it
re-parses the module, storing a blank row. The fix removes the braces in
comments only, built on live, then re-parses. It waits on the maintainer's go.

## Open questions

1. **Caverns layout:** one subpage per villager and one per biome, with the hub
   keeping an overview? Subpage titles such as `The Caverns/Polonai`?
2. **Changelog 0.1.20:** split it into pages, or render its rows through a
   module and keep one page?

## Acceptance

- **Every number drawn through `{{Numdisplay}}` and every chance through
  `{{Chancedisplay}}`**, chosen per field as the guide's Numbers section says;
  an exact price written in full. A render shows no `<BAD NUMBER>` and no
  `1 in INF`.
- The include-size category is empty, and both pages render every row.
- The Caverns hub and its subpages render with no errors, and every link to a
  moved section still resolves: count the links before and after.
- The nine modules store no blank row: count each table's empty rows before and
  after.
