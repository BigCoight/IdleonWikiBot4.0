---
task: W7
bump: minor
format: true
renderer: false
---
- **The wiki client uploads files and deletes pages in its own sandbox only.**
  `Wiki.upload` refuses bytes the wiki already holds under any name (asked by
  SHA-1), an existing file without `new_version`, and a new version of a file
  that does not exist. `Wiki.delete` refuses any title that is not a subpage of
  `User:<account>/sandbox/` as the wiki normalises it, the account being the
  one `meta=userinfo` names at login; the root; a page another account or an
  IP edited; a page linked or transcluded from outside the sandbox; and a
  session without the `delete` right. Revisions by `imported>` + the account's
  name are the account's own. The client is split into `client.py`,
  `files_client.py`, `sandbox_client.py` and `errors.py` to stay under the
  file cap; `Wiki` keeps every method.
- **`wiki-files`** plans uploads from the `images` export: a named file, a name
  matched to the one asset carrying it (exported or internal name), red file
  links on named pages, or a generated file's manifest. It skips embargoed
  assets, duplicates by SHA-1 and existing files not named with
  `--new-version`, and sends nothing without `--upload`. Embargoes are
  `overrides/wiki/embargoes.toml`, one entry per live `IdleOn:Embargoes/*`
  subpage plus the companion `w7b*`; the command refuses to run while a live
  subpage has no entry.
- **`wiki-sandbox`** lists every page under the sandbox with size, last edit,
  Cargo rows and refusals, and deletes only the pages named, with `--delete`.
  Live dry run, 2026-09-28: 233 pages; the root; 5 refused (`/quests`, edited
  by Kiokurashi; Catching, Choppin, Fishing and Mining, linked from
  `User:Wekhter/sandbox`); 227 deletable; `/Fishing` stores 14
  `NormalDropTables` rows. No page was deleted: the bot password lacks the
  delete grant, and the maintainer left deletions for later.
- **`wiki-sailing-map`** draws the map as the Sailing screen does: `Map_ui.png`
  at (9, 8), `SailingNewIsle0.png` at (648, 380) and `SailingNewIsle1.png` at
  (817, 161) for islands 16 and 17, a `MapPoint.png` dock at each route end
  offset (-20, -15), and each island's number (its `IslandInfo` position from
  1) in the `0_wB`-`9_wB` digits at its `IslandInfobox` columns 3-4. A slow
  test compares the placements with the bundle's text. Two runs on 1.22 give
  the same 144,685 bytes (sha1 `c65905983a6b0abf878c70b1b19655c023e00922`).
- **`IslandInfo` gains `map_x`, `map_y` (`IslandInfobox` 3-4) and `dock_x`,
  `dock_y` (the last point of the island's `SailingMapPaths` route)**; the
  repository reads `SailingMapPaths`.

**Published, with the maintainer's go:** `File:Sailing Map.png` new version
(uploaded by the bot 2026-09-28T11:12:36Z; the 2022 version stays in the
history), and its description page, `File uploaded with MsUpload` replaced by
the source line (revid 98232, guarded on 98231, the upload's own null
revision). Sailing purged: it renders the image at 944 × 460, 0
`class="error"`, 0 `scribunto-error`, 0 red file links.

`format: true`: `export --only IslandInfoRepo` on 1.22 with `main`'s model and
repository and with this branch's: 17 rows each; the new export adds `mapX`,
`mapY`, `dockX`, `dockY` and removes nothing; the TypeScript model gains the
same four optional fields. `renderer: false`.

**Suite.** Run in the worktree `wt-W7`, which has no `generated/`: 3,763
passed, 244 skipped (missing builds), 1 failed:
`test_wiki_titles.py::test_a_new_page_is_named_in_title_case` on
`Template:CompanionTable/price`, the failure W9 recorded on `main`.
`ruff check idleonwikibot tests`: 1 finding, `repos/item/uses_repo.py:35`, as
on `main`. `mypy`: 80 errors in 7 files, as on `main`. None is in a file this
task touched. `docs/commands.md` is not regenerated: on `main` it already
lacks two arguments of other commands.
