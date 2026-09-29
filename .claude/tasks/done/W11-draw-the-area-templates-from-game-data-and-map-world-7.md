# Task W11 — Draw the Area templates, the world maps and the Star Signs map from game data

**Model:** Opus · **Size:** L · **Touches:** `Template:Area*`, `Module:Area*`, the Worlds page, `core/wiki/subjects/`, the world map images, Star Signs and its images

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.**

## What and why

The maintainer asked to polish every Area and Areas template and module so that
it draws from the game's data and map images, and to generate new images for
World 7's missing map locations.

## What there is, measured 2026-09-29

| Page | Size | Last edited | Transcluded on |
| --- | ---: | --- | ---: |
| `Template:Area` | 267 B | 2024-10-16 | 327 |
| `Template:Areas` | 189 B | 2024-07-27 | 123 |
| `Template:AreaSection` | 2,307 B | 2025-12-17 | 1 (Worlds) |
| `Template:AreaMapDisplay` | 202 B | 2024-08-24 | 1 |
| `Template:Area/tooltipbox` | 22 B | 2024-08-24 | **0** |
| `Module:Area` | 5,778 B | 2025-05-25 | 335 |
| `Module:AreaMapDisplay` | 5,130 B | 2026-01-22 | 339 |
| `Module:Areas` | 917 B | 2024-07-27 | 123 |
| `Module:AreaConnection` | 3,075 B | 2024-07-23 | **0** |

**The data is hand-kept.** `Template:AreaSection`, called 133 times on the Worlds
page, declares and stores the Cargo table `AreaData`: 135 rows of `Area`,
`World`, `ID`, `x`, `y`, `Size`, `color_text`, `color_fill`. The x and y are map
positions placed by hand. Per world: 30, 19, 19, 16, 16, 16, 13, and 6 rows with
no world. `Module:Area` and `Module:AreaMapDisplay` read it with
`cargo.query` and draw an SVG over the world's map image.

**The world images are hard-coded**: `Module:AreaMapDisplay`'s `WorldImageData`
names seven files, `<World> World Map.png`, each 808 × 428, with a text and a
fill colour per world. Shimmerfin Deep's is dated 2025-12-20, and the others
2024.

**World 7 is half mapped.** `MapNameRepo` names 27 World 7 slots (`uAqua…`).
`AreaData` holds the 13 of the first half (`uAquaA1`–`A12` and the town). **11
areas of the second half are missing**: Deep End of the Koipond, Minefield,
Pirate Upper Deck, Sushi Perimeter, Jellofish Fields, Where the Kelp Meets
Trench, Trench Precipice, The Glowing Underbelly, Ancient Fissure, Pirate Mess
Hall and Dreadnaught Chamber. The slots `uAquaA13`, `uAquaA14` (`Unused`) and
`uAquaB10` (`fillername`) are not areas.

## What to build

1. **Find how the game draws its world map screens**: the background of each
   world, where each area's node sits, and whether World 7's second half is a
   second map page. Read it from the drawing code, as W7 did for the Sailing
   screen. No asset in the bundle's image list is named for a world map, so the
   images may be sprite sheets or map-file layers: say which.
2. **Repositories first.** Area positions, world membership and anything else
   the pages draw come through a repository. Data no repository holds goes to
   the Master Architect first, and this task waits for it.
3. **`Module:Area/data.json`** from its own subject module, read by
   `Module:Area`, `Module:AreaMapDisplay` and `Module:Areas` with
   `mw.loadJsonData`. It replaces the hand-typed x and y and the hard-coded
   `WorldImageData`. `AreaData` is kept only if a reader other than these needs
   Cargo: list every reader of `AreaData` and of the table `Module:Areas`
   queries (`Areas HOLDS LIKE`) first.
4. **The world map images** generated from the game's assets, as W7 generated
   the Sailing map, and uploaded through `wiki-files` with the maintainer's go.
   This includes an image that shows World 7's second half with its 11 areas.
5. **The Worlds page**: its 133 `{{AreaSection}}` tables become calls over the
   data, and every fact only the wiki holds is carried word for word. This page
   is W11's, not W6's; W6 has touched none of these pages (its worker,
   2026-09-29).
6. **The unused pages**: `Template:Area/tooltipbox` and `Module:AreaConnection`
   have no transclusions. List them for the maintainer; the bot deletes only in
   its own sandbox.

## Open questions

1. **World 7's second half**: a second map image for it, or one image for the
   whole world? That follows how the game draws it (step 1).
2. **`AreaData`**: retire it once the modules read JSON, or keep it for the 6
   world-less rows and any other reader?
3. **The colours** per world: the game's, if its map screen has them, or the
   wiki's current ones?

## Acceptance

- Every area link (`{{Area}}`, 327 pages) and every map (`Module:AreaMapDisplay`,
  339 pages) draws from the data page. A sample of 20 renders with no errors, and
  the positions are compared with the game's screen side by side.
- The 11 World 7 areas are on the map, numbered or labelled as the others are.
- No module reads a raw section; no hand-typed position is left in a module.
- Each world image regenerates to the same bytes from the same build.

## Part B: the Star Signs constellation map (was W12)

Merged into W11 on 2026-09-29: both read a game screen's drawing code and
draw its map from data. The finding and the technique chosen for the world
maps serve the star chart too.

### What and why

The maintainer's request, as given:

> On Star Signs (https://idleon.wiki/wiki/Star_Signs), automatically generate
> images using game assets and data to label each constellation location,
> similar to how Claude generated the Sailing islands image previously.
> Potentially explore using SVGs and canvas to dynamically provide data to form
> the image so that it's easier to update with new content in the future,
> instead of having to regenerate the images in their entirety.

**The pattern is W7's Sailing map**: `wiki-sailing-map` draws the map as the
game's screen does, from the screen's assets and the repositories' positions,
and gives the same bytes on every run. The images are uploaded with
`wiki-files`, with the maintainer's go.

### What there is, measured 2026-09-29

- `Star Signs`: 9,344 bytes, 11 file links, 3 `#invoke` calls, no typed table.
- Repositories: `StarSignRepo`, `StarChartConstellationRepo`. Task 8 corrected
  the constellation's columns: `x1 -> x`, `x -> y`, `y -> requirementMin`.

### What to build

1. **Find how the game draws its star chart**: the background, where each
   constellation sits, and the labels. Read it from the drawing code, as W7
   did.
2. **Two forms to compare**, and then the maintainer chooses:
   - **a generated image**, W7's way;
   - **a drawn-in-page map**: the background image once, with an SVG overlay
     whose points and labels come from a data page, drawn by a module, as
     `Module:AreaMapDisplay` does for areas. A new constellation then needs
     only a data refresh. Measure what MediaWiki allows: inline SVG in
     wikitext is limited, and the module may have to emit an `<svg>` through
     an extension tag, or position HTML labels over an image. Say which works
     on this wiki, shown on the sandbox.
3. Every position and label comes through a repository. Data no repository
   holds goes to the Master Architect first.

### Open questions

1. **The image or the overlay**, once both are shown on the sandbox?
2. **What is labelled**: the constellation names, their numbers, or the
   requirement?

### Acceptance

- Every constellation is at the position the game draws it, compared side by
  side with the game's screen.
- The chosen form regenerates, or re-renders, from data alone for a new build.
- Uploads and page edits only with the maintainer's go.
