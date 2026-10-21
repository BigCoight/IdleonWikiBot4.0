# One picture index for every published row

The maintainer's answers of 2026-10-21, taken in the question round. Measurements are 1.23's against the live wiki
the same day.

Measured before the answers:

- The 1.23 changelog draws a picture on 141 of 456 rows; `Module:Bonuses/data.json` has no `picture`, `item` or
  `icon` on 1,551 of 5,506 bonuses.
- The wiki holds 9,429 files (9,245 distinct SHA-1). Of the 15,436 game assets the images export writes, 4,446 are
  byte-identical to a wiki file; 85 of those match several wiki files.
- Byte matches show the wiki's own naming per sprite family: `MenaIconO0` is `Menagerie Unlock 1.png`,
  `PachiShopICON56` is `Gold Ball Shop 57.png`, `CaveElix0` is `Spelunking Elixir 1.png`. `PetTerritory*` and
  `aLiquid*` match no wiki file.

1. **Each repository's picture rule lives in `overrides/wiki/row_pictures.toml`, keyed by repository.**
   - Fields: `asset` (the game's sprite for a row, `MenaIconO{#i}`), `picture` (the wiki's naming,
     `Menagerie Unlock {#n}.png`), `item` (drawn as the item it names), or `none` (the reason the game draws no
     picture).
   - Every `asset` pattern is checked on every build: each row finds exactly one asset, or the build reports it.
   - `bonus_systems.toml`'s `picture` and `icon` move into it; `bonus_pictures.toml` goes.
   *Reason*: the changelog publishes repositories that are not bonus systems (Alchemy Liquid Shop Cost, Cooking
   Meal Level Cost, Breeding Infinite Territory); one rule file serves both readers.
2. **A byte-identical wiki file wins; failing that, the file the naming rule names, if the wiki holds it.**
   - Where several wiki files hold the asset's bytes, the one the naming rule names is used, else the first by
     name, and the choice is reported.
   - A name-only match (Arcade's `PachiShopICON0` against the live `Gold Ball Shop 1.png`, different bytes) is
     used and listed on the checklist; it is not re-uploaded without a go per file.
   *Reason*: the bytes identify the picture without trusting a name; a wiki copy in another size or crop is still
   the right picture.
3. **A step of a pictured thing takes that thing's picture; a step with no owner records a reason.**
   - `A PAIR OF GEMS, purchase 1` (Alchemy Liquid Shop Cost) draws `A Pair of Gems.png`; a territory step draws its
     territory's sprite where the code draws one.
   - `Level 160` (Cooking Meal Level Cost) and `Rank 0` (Menagerie Rank) record: a step of a cost table; the game
     draws no picture.
   *Reason*: a row is pictured by what the reader recognises; a bare level has nothing to show.
4. **The index is a file per build**: a command reads the wiki's file list with SHA-1 (read-only) and writes
   `generated/exported/<v>/pictures.json`, keyed `Repository|row key`, each entry a file, an item, or none with
   its reason, and how it matched. `wiki-changes` and `wiki-data` read it; a missing index stops them and names the
   command to run.
   *Reason*: the wiki's file list is read once per build, and the two readers cannot disagree.

Not asked, the default: a picture the wiki lacks is uploaded under the system's naming rule; a system with no rule
takes the one its existing byte matches follow (`MenaIconO{i}` → `Menagerie Unlock {i+1}.png`), shown in the
upload plan.
