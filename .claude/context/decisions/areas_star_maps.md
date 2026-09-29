# The Area templates, the world maps and the Star Signs maps

Read for task W11. Numbers are global across this directory; this file starts at
400 to stay clear of the numbers open on other branches. Measured on the live
wiki and build 1.22, 2026-09-29.

---

## How the game draws its world map

**400. The world map screen draws one background per world page.** The screen
(`_event_Map`, and the draw loop beside `_customEvent_ChangeMapInfo`) attaches
`UImap<w>.png` (811 × 433) at (75, 27) of its actor, `w` being the page counted
from 1. Page `p` holds maps `50·p` to `50·p + 49`. World 7 is one page:
`UImap7.png` paints both halves, and all its nodes fall on it. `UImap8.png` is an
empty frame. On World 4, `UIMap4b.png` (The Rift's island) is attached at
(741, 33) once quest `Rift_Ripper1` is complete.

**401. Each node is a glyph of bitmap font 106**, drawn at `MapDetails[m][2]`
plus an offset: an area `[` (23 × 18) at (x + 4, y + 5), a town `₹` (29 × 24) at
(x + 1, y + 5); a locked area `]`; the map the character is on `'` or `¥`. The
glyphs' rectangles are in `assets/graphics/1x/font-106.fnt`.

**402. A node is drawn when its y is below 800**, and, while its map is locked,
only when `MapDetails[m][2][2]` is 0. Of the maps it draws, the value is 1 on
12, which appear once unlocked: the three sewers, three colosseums, Grandfrog's Backyard and
Gazebo, Grand Owl Perch, The Oasis, The Rift and The Hole. `GrasslandsH` sits at
(300, 900) and is never drawn. 141 nodes are drawn when everything is unlocked.

**403. The wiki's hand-typed x and y are these node centres, moved by hand**
onto an older 808 × 428 picture: Blunder Hills town (562, 167) in the game,
(502, 155) on the wiki; most rows differ by about (−60, −16).

## The world maps: what is drawn

**404. The map is the game's picture, and the module draws the nodes** (the
maintainer's choice, form D). The uploaded file is the game's background
(`UImap<w>`, World 4 composed with `UIMap4b`); `Module:AreaMapDisplay` draws
the game's node glyph and a label for each area from `Module:Area/data.json`.
A new area in a later build then needs a data refresh only, and the world
articles' infoboxes keep a plain map. Chosen over the glyphs baked into the
picture (form C) and over today's coloured circles at the game's positions
(form A).

**405. The nodes are the fully explored screen, with the wiki's two extras.**
Every node the game draws with everything unlocked, including Grandfrog's
Gazebo and the 12 unlock-only nodes. `uAquaB10`, named `fillername`, is left
out: a sentinel is not a name, and the question goes to the developer.
Spike Surprise (587, 229) and Heaty Hole (438, 320), which the game does not
draw, keep their hand-placed markers, stated as the wiki's positions.

**406. The labels are the wiki's IDs, kept on `Data:Area Notes`.** `BT`, `B1`,
`D12` and the rest are the wiki's; the game numbers no area. They move, with
each area's link (Pet Park → Companions) and the wiki's own spellings (Amarok
Arena, Castle Interior, Chillsnap Colosseum, Efaunts Tomb), to TableNote rows
on a new `Data:Area Notes` page, the pattern of `Data:Star Signs Notes`.
`AreaData` is retired once nothing reads it. Chosen over keeping the IDs on the
Worlds page with `AreaData` storing only the wiki's fields, and over numbering
the nodes in game order.

**407. The 11 new World 7 areas are D13 to D23, in game order**: `uAquaB1` Deep
End of the Koipond is D13 and `uAquaB12` Dreadnaught Chamber is D23, skipping
`uAquaB10`. The wiki's D1 to D12 are `uAquaA1` to `uAquaA12` in order.

**408. The label colours are the wiki's, used for contrast** (amended by 420). The game has no colour per world; its
nodes are the gold glyphs. The per-world text and fill colours of
`Module:AreaMapDisplay`'s `WorldImageData` stay, as presentation in the module.

**409. The pictures are new files, `<World> Area Map.png`; nothing is
overwritten** (the maintainer's choice, which replaced new versions of the
existing files). The wiki's `<World> World Map.png`, which the world articles'
infoboxes show, are left as they are. Each map keeps its anchor on Worlds, the
older file's name (`Blunder Hills World Map`), which the jump links use. The
size is the game's 811 × 433.

## The Worlds page

**410. The Worlds page gains a heading and an empty table for each new area.**
The 11 World 7 areas get an `{{AreaSection}}` heading, in game order, with an
empty table for editors. The bot writes no row content.

**411. The Worlds page holds 135 store calls, not 133**: 129 `{{AreaSection}}`
and 6 `{{Worldtable/row}}` with a fourth parameter (the colosseums), all into
`AreaData`.

## Repositories

**412. W11 extends `MapPortalRepo`** (the maintainer's authorisation, as W7
extended `IslandInfoRepo`). `MapInfo` gains the drawn-once-unlocked flag
(`MapDetails[m][2][2]`), and a label at y ≥ 800 is published as not shown. The
glyph offsets and the background's (75, 27) live only in the screen's code, so
they are constants in the renderer, guarded by a test on the bundle's text.

## The Star Signs maps

**413. The star-sign chart is drawn by the Star Chart screen**
(`_customEvent_StarSignStuff`): `SignBG<t>.png` at (6, 37), `StarTitle<t>.png`
at (16, 341), and each sign's `SignStar<state><a|b|c>.png` at its `SSignInfoUI`
x and y, state 0 locked, 1 unlockable, 2 unlocked, 3 equipped. Tab 0 (Chronus)
holds rows 0–33, tab 1 (Hydron) 34–63, tab 2 (Seraph) 64–93. The cosmos sign of
each tab (position 21, 9 and 15) uses the larger `SignStarA/B/C<state>.png`.
The wiki's labels (`1a`, `4b`, `CR`) are column 1 of `Data:Star Signs Notes`.

**414. A constellation is not on the chart: it is in a map.** Entering a map,
the game creates actor type 53 with the animation `StarSign` at
(`x` − 8, `y` − 40) of that map's scene, frame 2i or 2i + 1 once done. 49
constellations sit in worlds 1 to 6; 48 of their maps have a world-map node
(A9's End Of The Road has none).

**415. Part B draws both** (the maintainer's choice): the three star-sign charts,
labelled with the wiki's numbers, and each constellation marked at its map's
node on its world's map. Each is built in two forms, a generated picture and
a picture with a module-drawn overlay, and both are shown on the sandbox side
by side before the maintainer chooses.

**416. What this wiki allows for drawing over a picture** (MediaWiki 1.43,
measured with `action=parse`): raw `<svg>` in wikitext is escaped to text;
absolutely positioned HTML over a `[[File:]]` renders; `<imagemap>` is
installed; SVG otherwise appears only inside SimpleTooltip's data attribute,
drawn by its script, as `Module:Area` uses it.

**418. W11 adds each sign's interface row to `StarSignRepo`** (the maintainer's
authorisation). The chart draws the sign in row 21, 9 or 15 of its tab with the
larger `SignStarA/B/C` icon, and `SSignInfoUI`'s rows are not in the signs'
order (row 8 holds sign 21), so the row is published beside x and y. Each
tab's rows hold the same signs as the index ranges `Module:StarSigns` reads.

**419. The comparison uploads one sample of each form**: the Chronus chart and
World 1's constellations. Form 1 is `Chronus Star Chart.png` and `Blunder Hills
Constellations Map.png`, generated with their labels. Form 2 is `Chronus Star
Chart Background.png`, the raw `SignStar2a.png` and `SignStarA2.png`, and
`Constellation A-1.png` to `A-10.png`, each constellation's own picture: frame
2i + 1 (done) of the `StarSign` animation, 36 × 36 cells of
`sprite-54-41.png`. The rest is built once a form is chosen; the unchosen
form's files are the maintainer's to delete.

**420. A label is white text on its world's dark colour, bordered in the
world's light colour** (the maintainer's choice, for readability): contrast
10.2:1 to 17.1:1, against 3.2:1 to 6.4:1 for the old dark-on-light.

**421. Stage 1 is live (the maintainer's go, 2026-09-29), with the world maps
under new names.** 23 files uploaded, none overwritten; Module:StarSigns/data.json
rewritten with its new fields only; ten pages created (the two data and notes
pages, five /sandbox copies, three user sandboxes). Each read back as sent and
renders with no error. One stray AreaData row (`Area='...'`) is stored from
Module:AreaMapDisplay/sandbox, whose comment named a store template with
braces; its fix, and reading the notes once per page (Module:Area/notes), are
built locally and were not given a go.

**422. The hover map is the full-size picture** (the maintainer's choice). The
wiki's own 400 px thumbnail is 26% smaller (133,553 bytes against 180,449 for
Shimmerfin Deep); one file per world is cached once and serves both the Worlds
page and every hover.

**423. Part B is Form 2 for both** (the maintainer's choice): each star chart
is the game's picture with `Module:StarSigns` placing the icons and the wiki's
numbers, and each world's constellations are placed on its map by
`Module:AreaMapDisplay` (`constellations=1`), each in its own in-game picture.
A new sign or constellation needs a data refresh only. Form 1's two files,
`Chronus Star Chart.png` and `Blunder Hills Constellations Map.png`, are
unused and the maintainer's to delete.

**424. Stage 2 and Part B are live (the maintainer's go, 2026-09-29).**
Module:Area, Module:AreaMapDisplay, Template:AreaSection and
Template:Worldtable/row replaced under revision guards; Module:Area/notes
created; Worlds migrated (129 to 140 area sections, 352 rows unchanged); 344
pages purged. Worlds renders with no error: 7 maps, 142 nodes, 138 labels, Lua
1.02 s. AreaData holds 0 rows, and the maintainer may drop it.
Category:Error Template Area went from 46 pages to 32; the 32 pass names that
are not areas (`Unknown` on 19). Part B: 45 more files; Module:StarSigns gains
`chart`; Star Signs draws its three charts and, per world, its constellations
(3 charts, 48 constellations, 129 labels, no error, no red link). Its first
save met a database error on the wiki and was retried once under the same
guard.

**425. The Worlds contents box sits beside the page (the maintainer's
request, 2026-09-29).** The contents box of Worlds had 136 entries before W11 and
147 after. `Template:AreaMapDisplay/styles.css` (TemplateStyles, loaded by every
map) makes a map scale to the width it has, everything on it placed as a share
of the picture, and lets a world banner sit beside a floated contents box,
showing what fits of its picture. Worlds' clearing line is removed. Worlds and
Star Signs render with no error.

**426. The notes module is `Module:Area/Notes`**, moved from `Module:Area/notes`
with no redirect (the maintainer's go): new titles are Title Case.
`Template:Worldtable/row` is the editors' template, edited once, and is not in
`wiki/_pages.json`.

## Unused pages

**417. For the maintainer to delete, not the bot**: `Template:Area/tooltipbox`
(0 transclusions, tagged `{{rfd}}`), and `Module:AreaConnection` (0
transclusions; its only caller, `Template:Infobox Area/connection`, is itself
unused). `NewMapDEMO` calls `Module:AreaMapDisplay` with the old `WorldImage=`
parameter.
