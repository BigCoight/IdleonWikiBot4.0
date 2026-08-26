---
task: 18
bump: minor
format: false
---
- The 631 "missing" sprite atlases were never missing: they are exported under
  the names the game's own resource table gives them, so `background-228-0.png`
  is `Beach.png`. `images/_index.json` now records where every one of the 17,440
  catalogued images went, or why it did not, and the export refuses to finish
  unless those reconcile **by file**. A count that reconciled by arithmetic
  while 631 files were unfindable was measuring the wrong thing.
- The repository decides the folder, and everything else goes to `_other/`.
  `images/` is **8 top-level entries, from 309**: `Item/Helmet/`,
  `Cards/Blunder Hills/`, `Enemies/`, and `_other/` for the 11,256 -- 75% -- no
  repository accounts for. Items are filed by their own `Type`, which turns
  2,119 files in one folder into 111 readable ones.
- `CardsA0.png` is the Green Mushroom card. A display name that is the id
  spelled back, or the game's own `DONTFILL`, no longer counts as a name, which
  is what let the thirteen new card bindings be reached; 273 pictures gained a
  real name and 20 became honestly unnamed.
- Three cards were published under a gemstone's name -- `Magma Geode Card`,
  `Spirit Diamond Card`, `Gem to W7 Card` -- because a hand-written table of
  three crystal ids went stale when the game added three more. A card's
  namespace now comes from `MonsterDefinitions.Type`, so the copper vein's card
  is still `Copper Ore Card` and `Crystal6` is `Crystal Cuttlefish Card`.
- The `Cards*` families are the 1x copies of `2Cards*` under a different
  spelling, so 282 second copies leave the export and stay in the catalogue.
- `docs/unnamed-images.md` ranks the 10,933 pictures with no name and says what
  each group would need. **3,409 have no family to count through at all**, and
  that is the ceiling no binding moves.

The `format` flag was measured, not judged. Exporting 1.20a with the old code
and the new gives 78 files either way, no file added or removed, and identical
key sets throughout; three files differ in **values** only -- `CardRepo`,
`SpecificItemRepo` and `AssetRepo`. The 15 files that gained a `displayName`
key did so under Task 10's decision 118, which had landed in code but never
been re-exported, and none of them is touched by this task.

Phase 4 was measured and deliberately not built, on the maintainer's call, and
no dependency was taken. `resources.mbs` carries the monster-to-sprite-sheet map
that `IdleonSprite` hardcodes: the sprite record for resource 2 holds its
animation names in order and they are monster registration keys, reproducing all
135 of that tool's hand-written entries with no mismatches. The evidence and the
caveats are in `context/state/assets.md`.
