---
task: W11
bump: minor
format: true
renderer: false
---
- **The world maps are drawn from the game.** The world map screen attaches
  `UImap<w>.png` at (75, 27) and writes each node as a glyph of bitmap font 106
  (`[` an area, `₹` a town) at `MapDetails[m][2]` + (4, 5) / (1, 5); a node is
  drawn only below y 800, and one flagged in `MapDetails[m][2][2]` only once
  unlocked. World 7 is one page. World 4 adds The Rift's island, `UIMap4b.png`,
  at (741, 33).
- **`MapPortalRepo`** publishes the drawn-once-unlocked flag
  (`world_map_unlock_only`, 12 drawn maps) and treats a node at y ≥ 800 as not
  shown (The Royal Castle's (300, 900)). **`StarSignRepo`** keeps each sign's
  `SSignInfoUI` row (`interface_row`), where the star chart draws it.
- **`Module:Area/data.json`** (`subjects/area.py`): 153 named maps, 140 with
  their node's glyph and top-left on the picture, 12 unlock-only, 49 with their
  constellation (`A-1`, the game's name). **`Module:StarSigns/data.json`** gains
  each sign's row and place on its chart and the three charts' rows, cosmos row,
  picture, icons and sizes.
- **`wiki-world-maps`** writes the seven `<World> Area Map.png` (six are the
  game's `UImap` files byte for byte) and the two node glyphs;
  **`wiki-star-maps`** writes the star charts and constellation maps in either
  form. Placements are constants guarded by tests on the bundle's text and the
  font's metrics.
- **Wiki (the maintainer's go, per stage):** 68 files uploaded, none
  overwritten; Module:Area, Module:AreaMapDisplay, Template:AreaSection and
  Template:Worldtable/row replaced; Module:Area/Notes and Data:Area Notes (141
  notes, carried word for word from Worlds, D13-D23 added) created; Worlds
  migrated (129 to 140 area sections, 352 rows unchanged); Module:StarSigns
  gains `chart`; Star Signs draws its three charts and each world's
  constellations. 344 pages purged. Worlds and Star Signs render with no error;
  AreaData holds 0 rows; Category:Error Template Area went from 46 to 32 pages.
  The maps scale to the width they have (Template:AreaMapDisplay/styles.css),
  and the Worlds contents box sits beside the page. Decisions 400-426 in
  `context/decisions/areas_star_maps.md`.
- **Left for the maintainer to delete** (the bot deletes only in its user
  sandbox, and holds no delete right): the sandboxes Module:Area/sandbox,
  Module:AreaMapDisplay/sandbox, Module:StarSigns/sandbox,
  Template:AreaSection/sandbox, Template:Worldtable/row/sandbox and the three
  `User:BigCoight/sandbox/W11 ...` pages (the first now errors: it read
  Module:Area/notes, since moved); Form 1's `Chronus Star Chart.png` and
  `Blunder Hills Constellations Map.png`; the unused Template:Area/tooltipbox,
  Module:AreaConnection and Template:Infobox Area/connection. The Cargo table
  AreaData is empty and read by nothing: drop it.

`format: true`: `export --only MapPortalRepo` and `--only StarSignRepo` on 1.22
with `main`'s code and this branch's: 327 and 94 rows each; the new exports add
`worldMapUnlockOnly` and `interfaceRow` and remove nothing. MapPortalRepo's map
43 now has no label position (it had (300, 900)). `renderer: false`.

**Suite.** Run in the worktree `wt-W11` with 1.22 extracted into its own
`generated/`: 4,166 passed, 121 skipped (builds 1.04c, 1.20a, 1.20d, 1.21 not
held), 2 failed, neither caused by this task:
`test_docs.py::test_the_commands_page_is_what_the_parser_renders` (the
`--server-archive` help embeds the checkout's path; filed as its own task) and
`test_wiki_titles.py::test_a_new_page_is_named_in_title_case` on
`Template:CompanionTable/price`, as on `main`. After the last wiki changes,
`test_wiki_titles.py` and `test_docs.py` were run again with the same two
results. `ruff check idleonwikibot tests`: clean. `mypy`: 82 errors in 8 files,
as on `main`; none in a file this task touched.
