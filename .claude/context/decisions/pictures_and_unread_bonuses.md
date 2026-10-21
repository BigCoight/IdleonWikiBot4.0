# Hand picture names, shop cuts, unread bonuses and bonus-list fixes

The maintainer's answers of 2026-10-21, taken in the question round. Measurements are 1.23's.

1. **Every NPC sheet uploads as its NPC's wiki name; the Scenery names stay by hand.**
   - `animation_files.toml` held 154 names; 112 were an NPC sheet under its own name (`Bandit Bob.gif` =
     `Npc/Sprites/Bandit Bob.gif`, `Dog Bone (NPC).gif` = `Dog Bone.gif`, which `wiki_names()` spells).
     The manifest now derives them, minus `[left]`, and the new manifest equals the old one on all 154.
   - The 42 Scenery lines stay with a reason per group: the game names a scenery sprite (`Furnace`), never the
     wiki's page for it (`Forge`), and nothing in the game joins a character the wiki names to the scenery
     sprite the map draws it with.
   - An NPC the game adds shows as a new file in the plan; `--unmapped` is gone.
   *Reason*: the sheet's name is the game's, so a typed copy of it can only fall behind.
2. **A shop's wiki file is its town's name in the game and `Vendor.gif`; two boxes are the keeper's own extent.**
   - 8 of 9 shops: `MapRepo` name + ` Vendor.gif` (`Faraway Piers`, `Magma Rivertown`). Two files stay named:
     `Blunder Hills Vend.gif` (the wiki's word) and `Yum Yum Grotto Vendor.gif` (the game writes `YumYum Grotto`).
   - Faraway Piers and Magma Rivertown name no box: the shop is its keeper, cut to what it draws. Faraway Piers is
     byte-identical to the old cut; Magma Rivertown's is 1 px smaller each side (126x95 to 124x93).
   - The 7 other boxes stay typed: the building is painted into the ground, which the game holds as one picture
     and does not mark; the keeper's drawn box sits inside it by 36 to 152 px.
   - The cuts are written under their wiki file name, so the manifest lists the folder.
3. **Unread bonuses are read by what the code applies.** Sources the bonus terms lack are added (the Crucible
   dispatch `PetArenaCrucBonus` first); each other real case is searched in the code and sourced or recorded as
   applied nowhere; placeholders are listed in one override with the check they rest on.
4. **The animation tests read the newest build with a sprites export** and skip with `run sprites --version N`
   when none has one; no test names a build.
5. **A bonus the code reads is not also a hand row, and the Crucible's bonuses are read from their list.**
   - Breeding's `PetArenaCrucBonus` dispatch reads the Crucible's bonuses (ranks 16 to 31 of the arena list); it gets
     a source (`key_offset` = the first Crucible rank, which a test checks on every extracted build). The two Crucible
     bonuses the wiki had named by hand (`Crucible Bonus 5` and `15`, the Lumi Gains ones) are the game's rows 20 and
     30 now, and the hand names and their sources are gone: +15 bonuses and -2 on the data page, 5 stats gain rows
     (Class EXP, Cooking Speed, Lumi Gains, Research EXP, Spelunking POW).
   - A person judges the other rows once, in `overrides/names/unread_bonuses.toml`, by kind (placeholder, unlock,
     not applied) with a reason; a verdict rests on the row's text and is reported stale when a call starts to read
     the row or the text changes. On 1.23: 126 rows, 94 placeholder, 21 unlock, 11 not applied; 0 unjudged. The update
     checklist lists only unjudged rows and stale verdicts.
   - The 11 the code does not keep: Clamworks promotion 2 (`KrukBubblesDaily` has no Clamworks term), companion
     `w6a2` (the Summoning EXP formula reads `Companions(121)`, a placeholder row), the Burger arcade bonus (Burger is
     only list text), ballot 0, card set bonus 8, event shop 6 Star Cardifiers, fractal island 0, two guild bonuses,
     Sneaking Mastery Loot and Crucible bonus 9.
6. **A system names its own files, and tries several in order.** The Artifacts system's picture is
   `{name} (Sailing).png|{name}.png`: the first file the wiki holds is drawn, so an artifact named like a drop
   (Genie Lamp) keeps its own picture. The Sailing page reads the same entry; its hand-kept one-name table is gone.
   *Reason*: a picture found by a name match across systems draws the other system's file.
7. **A hand row for a bonus the data draws is found by a check.** `More coral` (Data:Coral Reef Notes) was kept
   beside `More Coral` (Gem Shop) because `Module:Bonuses` adds a note's row when its name is not exactly a bonus the
   list has, and the earlier sweeps compared names exactly. `wiki-check bonus-notes` compares them without case or
   punctuation and is part of the update checklist; on the live wiki it finds that one row.
8. **Wiki writes, with the maintainer's go (2026-10-21).** `Module:Bonuses/data.json` sent from 1.23 (58 entries
   changed, 39 articles purged); `Data:Coral Reef Notes` lost its `More coral` row (the saved text is in
   `wiki/Data_Coral_Reef_Notes.wiki`); `Template:Skillingbonus/Sneaking` gained the Jade list. Re-rendered after the
   writes: 10 pages, 0 errors, 0 leaked braces, `<pre` counts as before; More Coral drawn once, the Jade list once,
   two `HOURLY LUMI GAINS` rows in Lumi Gains, no `Crucible Bonus`.
9. **The Compass system sits in the World 6 family** (the maintainer, 2026-10-21): Wind Walker is World 6's Master
   class. The family is a heading chosen in `bonus_systems.toml`; the game's rows carry no world. 147 bonuses change
   family and nothing else.
