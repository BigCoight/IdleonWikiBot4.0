---
task: 10
bump: minor
format: true
---
- Fifteen repositories now carry the display name the game itself ships for
  their internal ids -- `babaMummy` reads `King Doot`, `TrapBoxSet1` reads
  `Cardboard Traps`. 2,455 of 2,715 rows named; the 260 that cannot be are
  listed in `docs/shipped-names.md` rather than quietly left blank.
- The resolver is scoped to a namespace, because 52 internal ids exist in both
  the monster and item tables and mean different things in each -- `Copper` is a
  mining node and `Copper_Ore`. Six of them are companions, which a single flat
  lookup would have named after gemstones.
- `CompanionRepo` keys `fm_frog` and `fm_goose` again, instead of `fm frog` and
  `fm goose`. The id was typed as display text, which strips underscores, so two
  companions were reported as unnameable when the game names them Abacus Frog
  and Bin Goosey.
- The asset-family review round no longer spends slots on families that are
  already named. Ten of its twenty were, so half a sitting's review was work the
  item route had already done; 270 families are genuinely open, from 330.
- Exported images are written into a directory per asset family --
  `UISkillIcon/` holds all 690 of them -- instead of 17,440 files in one folder.
  A family needs two members to earn a directory, because 2,377 of the game's
  3,284 families have exactly one; those and the 1,945 images with no trailing
  number go to `_loose/`. Filenames are unchanged.
- The game's patch notes move to `generated/exported/<version>/changelog.md`,
  beside the rest of that build's output, and `overrides/` moves inside the
  package. The repository root is down to 11 entries.

The `format` flag is `true`, measured rather than judged: 1.20a exported with
the previous commit's code and with this one, compared key by key across 156
JSON files. Every export is identical once the new `displayName` field is
stripped, apart from the two `CompanionRepo` keys above -- so the shape changed,
and nothing else did. `ItemDetailRepo` and `MonsterRepo` are byte-identical, and
the build still reports 78 repositories, 30,389 rows, 29,751 keyed and 20
problems.
