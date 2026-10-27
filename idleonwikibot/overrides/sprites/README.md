# `overrides/sprites/`

A file here claims which sheet is which monster, and how it is cut.

3 files. Generated from each file's header by `python -m idleonwikibot.core.tools.reports.override_readmes`; edit the header, not this table.

| File | What it controls | Read by | Written by code | Check |
| --- | --- | --- | --- | --- |
| `sprite_grids.toml` | How a monster's sprite sheet is divided into frames, where the automatic answer is wrong or where there is none. | `core/tools/assets/grid_check.py`, `repos/_core/overrides/sprites.py` | yes | CHECKED BY: `sprites --check-grids`: each grid against the sheet's size and frame count the build ships. |
| `sprite_groups.toml` | Which folder under `images/Enemies/Sprites/` a monster's animations go in, for the groups the game's own tables do not already give. | `core/wiki/override_claims.py`, `repos/_core/overrides/sprites.py` | no | CHECKED BY: `core.wiki.override_claims.table_claims` on every update: each monster named is a monster of the build. |
| `sprite_sheets.toml` | Which numbered picture a monster is drawn on, where the derived answer cannot reach it. | `repos/_core/overrides/sprites.py` | no | CHECKED BY: `tests/test_sprites.py`: the file stays empty while the game states every sheet's id. |
