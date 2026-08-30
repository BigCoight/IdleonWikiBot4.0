---
task: 47
bump: minor
format: true
---
- Fifteen repositories for thirteen tables the game ships that nothing read:
  ninja equipment, the Fountain and Cosmo upgrades, the Emperor's bonuses, the
  Rift's tasks, rewards and monster ladder, the Death Note, the talent
  enhancements, the arcade reward tables, the stamp bonus vocabulary, the
  carry-capacity bags, the obol enums and seven items' extra descriptions.
  **576 rows.** Tables nothing reads goes **149 to 136 of 310**, and tables a
  repository reads **161 to 174**.
- Where the game's own rules name a column, the column is named from that.
  `Cost_FountainUPG` gives the cost curve, `CanWeAfford` gives the currency,
  `Fountain_UpgUnlocked` gives the prerequisite, `RiftCompleted` pairs each rift
  task with its requirement, and `DNSM.EmperorBon[e] += EmperorBon[1][e]` pairs
  each Emperor bonus with the 48 positions that grant it.
- `NjEQ`'s four columns that mean different things from one kind of gear to the
  next keep neutral names and reach `questions-for-the-developer.md`, with
  `HoleFountUPG`'s unread column beside them.
- The save-slot atlas goes **143 entries across 5 containers to 227 across 22**,
  swept key by key through `idleon-efficiency` and cited to file and line.
  Agreement with this project's own write inference: **144 of 227 reached
  independently, 83 never written at all, 13 disagreeing.** Nothing is confirmed;
  every entry is still a proposal.
- `Spelunk[13]` was named "Epilogue unlocks" from a read of `spelunk[13][2]` -- a
  name for one cell put on the whole row. The row is the Coral Reef upgrade
  levels; both names are now recorded at the depth each is true of.
- An asset family with more files than its table is printed as a question rather
  than as the game's own answer. `ChestB` is 10 files for `ColosseumRepo`'s 6 and
  read as settled; four families -- `Sushi`, `SushiUpg`, `RGres`,
  `HoleUIbuildUpg` -- have one file per row and are ready to confirm.
- `reports/questions-for-the-developer.md` regenerated against **1.20c**. It
  opened "All measurements are from build `1.19`" and every count in it was
  1.19's.

**How `format` was measured.** Every one of the 15 repositories is a new file in
`repo/`, `list/` and `ts/`, so the export holds 30 JSON files and their
interfaces that it did not hold before -- `165 repositories -> 711 files` against
150. No existing model gained, lost or renamed a field: outside the new files
this branch touches only `core/tools/assets/`, which is a report generator and
not part of the export, and two tests. The export's problem list is byte-identical
at 32, and the keyed row count moves 41,354 to 41,919, all of it in the new files.

**What did not finish, and why.** None of the three loops is done and none was
expected to be. 136 tables are still unread, and 19 of them are translations of
tables already published while most of the rest is OpenFL runtime scaffolding.
The families loop stopped where the evidence did: four are answered outright and
the maintainer confirms them, which this branch does not do. The save sweep
covered 22 of the reference's 23 literal-index keys; the twenty-third,
`Territory`, is read as a column of every row and no literal path can express it.
