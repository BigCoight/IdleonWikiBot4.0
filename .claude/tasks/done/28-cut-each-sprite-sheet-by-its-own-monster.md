# Task 28: Cut each sprite sheet by its own monster

**Model:** Sonnet 5.5 · **Effort:** `low` · **Size:** S · **Touches:**
`models/misc/asset.py`, `repos/misc/asset_repo.py`, `core/store/sprites.py`,
`tests/`

## What and why

Reported by the wiki agent on 2026-10-07 and confirmed in code. The wiki agent is
waiting on it to re-upload the corrected GIFs, with the maintainer's go.

`core/store/sprites.py` `sheets()` finds a sheet's monster with
`_monster(monsters, display)`: the **first** `MonsterRepo` row whose name matches
the sheet's display name. Several monsters share a display name, so a sheet can
be cut with another monster's `movingFrame` and `deathFrame`. `AssetRepo`
already knows the exact animation key (`_sheet_animations()` maps
`sprite-2-232` → `PotG` from the resource table), but the export carries only
`displayName`, so the key is lost.

Measured on 1.22 by the wiki agent: of 861 sheets, 7 resolve to another monster,
4 of them with real names.

| Sheet | Name | Animates | Cut as |
|---|---|---|---|
| `sprite-2-232` | Potluck | `PotG` (moving 11, death 22) | `luckEvent2` (4, 13) |
| `sprite-2-124` | Bunny | `Pet6` (6, 14) | `CritterCard7` (4, 13) |
| `sprite-2-132` | Ghost | `pghost` (0, 9) | `ghost` (7, 16) |
| `sprite-2-240` | Trench Fish | `MotherlodeFISH` (1, 2) | `w7b1` (7, 15) |

The wiki's `Potluck_Idle.gif` has 4 frames instead of 11, and its lean-back
frames ended up in Walking. Three sheets named "Error" (Starlight, behemoth,
EfauntArm against BossPart) are not written at all.

**The archive question.** `sprites` reads each capture's **archived**
`data.json` (`version.read(Artefact.DATA)`), written when the build was
captured. A new field on `AssetRepo` reaches new captures only. Archived data is
the only copy, and is never rewritten by hand.

## What to build

1. **`Asset` carries the sheet's monster key**, e.g. `monster: "PotG"`, from
   `_sheet_animations()`, on the rows that sheet naming names. It is `None`
   elsewhere.
2. **`sheets()` uses the key when the data has it.** Where it doesn't, it falls
   back to the display name only when **exactly one** monster has that name. An
   ambiguous name is reported and the sheet skipped: never the first match.
   This guard alone stops a wrong GIF on any capture.
3. **Older captures, 1.22 included, get the key** through the re-derive path
   that already exists: `core/store/rederive.py` `rederive(archive, entry)`
   rebuilds a capture's data with today's code into its cache (the changelog
   uses it). When the archived `AssetRepo` rows have no `monster` field,
   `sprites` reads the re-derived data instead. Don't edit an archived
   `data.json`. Pass `rebuild=True` on a branch, because the cache cannot see
   a model changed today (the docstring explains why).
4. **Re-cut 1.22's sprites** and report each changed sheet: the four above and
   any other. Say what the three "Error" sheets need.

## Acceptance

- The four sheets above are cut by their own monster on 1.22, and a test covers
  a display name shared by two monsters.
- An ambiguous name with no key is skipped and reported, never guessed.
- No archived file is edited by hand. `format: true` measured, since `Asset`
  gains a field.
- The touched tests, `ruff`, and `mypy --strict` on what you touch.
