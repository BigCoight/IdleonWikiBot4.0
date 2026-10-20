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
