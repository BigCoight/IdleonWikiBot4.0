# File uploads, sandbox deletion, and the generated Sailing map

Read for task W7. Numbers are global across this directory; this file starts at
320 to stay clear of the numbers open on other branches. Measured on the live
wiki and build 1.22, 2026-09-28.

---

## The Sailing map

**320. The map is composed the way the game's Sailing screen draws it**
(`ActorEvents_229`, the `_UIinventory13` layers):
- The background is `Map_ui.png` (944 × 460), attached at (9, 8) of the actor.
  The live `File:Sailing Map.png` is this image with 15 hand-drawn badges.
- The two newest islands are separate sprites, attached once the island is
  discovered (`Sailing[0][i] == -1`): `SailingNewIsle0.png` at (648, 380) for
  island 16 (World's End) and `SailingNewIsle1.png` at (817, 161) for island 17
  (The Maw).
- An island's centre is `IslandInfobox` columns 3 and 4, the point the game
  tests the mouse against (within 51 px). The two sprite centres agree with it
  to within 5 px.
- `IslandInfo` column 7 is not a position for the map: it is `0,0` for island 1
  and a copied `764,426` for islands 15-17.
- Routes (`SailingMapPaths`) are not drawn: the screen has no line drawing, and
  the paths move the boats. A dock marker, `MapPoint.png`, is attached at each
  discovered island's route end, offset (-20, -15).
- Everything drawn in actor coordinates is shifted by (-9, -8) onto the map.
- The game's screen, supplied by the maintainer, agrees by eye: both new-island
  sprites and all fifteen baked-in islands sit where the composite puts them.

**321. What is drawn: the fully explored screen plus numbers.** `Map_ui`, both
new-island sprites, a `MapPoint` dock at every route end, and each island's
number centred on its `IslandInfobox` centre in the game's own outlined white
digits (`0_wB` … `9_wB`, 1 px apart). The maintainer's choice (option E) over
numbers alone, gold digits, or the hand-made badge. No routes, names or info
boxes.

**322. The number is the island's position in `IslandInfo`, counted from 1.**
The Sailing page's table (`{{#invoke:SailingShips|islands}}`) lists the same 17
islands in the same order, #17 The Maw.

**323. The size is the game's: 944 × 460**, which is `Map_ui.png`'s size and the
current file's.

**324. The map reaches the wiki as a new version of `File:Sailing Map.png`.**
The maintainer's choice. The Sailing page (its only user) keeps its link, and the
hand-made image stays in the file history. The file was uploaded by another
editor; the old and new images were shown side by side before the choice.

**325. The map's data comes from `IslandInfoRepo`.** The model gains `map_x`,
`map_y` (`IslandInfobox` columns 3-4) and `dock_x`, `dock_y` (the last point of
the island's `SailingMapPaths` route). The maintainer authorised W7 to extend
the repository rather than route it to a separate task. The placement literals
that live only in the draw code (the (9, 8) offset, the two new-island sprites
and their positions, the dock offset) are constants in the renderer, guarded by a
test on the bundle's own text.

## Uploads

**326. A file's description page carries one source line**, naming the bot, the
build and the game assets it was made from. No category. Of the last 500
uploads, 362 read `File uploaded with MsUpload` and 138 are empty. A new version
does not change the description page, so the map's source line is a separate
page edit.

**327. A red file link is matched to an asset by exact name, otherwise by a
mapping file.** A link matches when its file name equals exactly one asset's
exported name (`Caviar.png` ← `Item/Monster Drop/Caviar.png`) or internal name
(`SailProg3.png` ← `assets/data/SailProg3.png`). Anything else comes from
`--map`. An unmatched or ambiguous name is listed and never uploaded.

**328. Embargoes are kept by hand in `overrides/wiki/embargoes.toml`**, one entry
per live `IdleOn:Embargoes/*` subpage, with asset-name patterns or `lifted`. The
upload command reads the live subpages and refuses to run while any subpage has
no entry. The companion embargo is `w7b*` (15 catalogued assets, 13 not on the
wiki).

## Deletion

**329. The bot deletes only subpages of its own account's
`User:<account>/sandbox/`.** The account is the one the credentials log in as,
read from `meta=userinfo`; the title is normalised by the wiki before the check.
The sandbox root is never deleted.

**330. Revisions by `imported>` + the account's own name count as the account's
own.** Five sandbox pages carry them (the root, `/droptables`, `/enemies`,
`/items`, `/quests`). The plan marks them; they are not refused for it.

**331. The deletion reason is fixed**: `Unused sandbox page, deleted by the
maintainer's choice (IdleonWikiBot)`, overridden per run with `--reason`.

**332. Measured sandbox, 2026-09-28:** 233 pages (the root and 232 subpages).
Refused: `/quests` (Kiokurashi edited it); Catching, Choppin, Fishing and
Mining (linked from `User:Wekhter/sandbox`). `/Fishing` stores 14 rows in
`NormalDropTables`.

**333. The bot password holds no `delete` right.** The account is sysop, but the
session holds 36 rights without `delete`. The grant "Delete pages, revisions, and
log entries" must be added on Special:BotPasswords before any deletion; the
command reports the missing right rather than attempting a deletion.
