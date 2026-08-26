---
task: 18
bump: patch
format: false
---
- A monster's sprite sheet and its animations are filed by one rule in one
  place, asked in order: a named group (`Rift` 5, `Miniboss` 4), then the world
  `MapDataRepo` gives (112), then `Companion` (68), then `_other` (30). Each
  sheet is written once, which matters because **94 of 219 are both a world
  monster and a companion**.
- **`CompanionRepo` is the companion roster**, and the folder is derived from it
  rather than hand-listed. Checked name by name against `idleon.wiki/wiki/Pets`:
  all 65 companions that page names are in the table, none missing. The 104 it
  holds beyond the wiki are ones that page, last updated four months ago, has
  not caught up on.
- Fixed a silent bug that cost every sprite sheet its folder: the sprite branch
  reassigned the loop variable holding the asset's **path** to the monster's
  registration key, so 219 categories were filed under `mushG` rather than under
  a picture. Nothing failed and the export still reported success.

Recorded so nobody looks again: **no titan and no world boss has a sprite
sheet.** `TitanRepo`'s 35 names appear nowhere in `MonsterDefinitions`, and none
of `BossDetailRepo`'s 18 keys has a sheet in sprite 2.

`format: false`: this changes where files are written, not the shape of any
exported data. No model, no repository and no key was touched.
