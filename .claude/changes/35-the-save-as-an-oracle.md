---
task: 35
bump: minor
format: false
---
- Four real cloud saves and 431 of the game's own recorded answers are committed
  under `outside_data/`, with a README saying what each set can and cannot prove.
- `save/` reads a save through the game's own key table: 775 of the newest
  save's 797 keys placed, and the 22 that are not are named.
- A save is dated by its own clock and tied to a build by the `GameVERSION` that
  build refuses to start against. Across all 49 archived builds those numbers
  rise strictly with the hand-assigned labels, which is an independent check on
  49 labels nothing else could verify.
- `docs/save-slots.md` reports **148 refutations first**: 138 slots the writes
  call flags hold something else, 10 it calls counters hold text. Nothing is
  named from a save value, and nothing is promoted to `confirmed`.
- 742 of the 848 slots the game reads and never writes now have a real value
  beside them, which is the ceiling no code moves.
- A length correlation prints only where the container's name and the section's
  share a word: 6 save slots of 78 size matches, and 3 rows of 46 in
  `docs/unknown-indexes.md`. A number prints in full and a string only by its
  shape, because some of them carry other players' account names.
- The value check runs the rules that are more than one expression:
  **865 of 1,070 rules run on both sides and every one agrees**, from 668.
- `python -m idleonwikibot.tools.oracle` checks our rules against the game's own
  answers: **87 agree, 2 disagree**, and both disagreements rest on save state
  recorded 16 hours before the save was taken.
- `python -m idleonwikibot.tools.absurdity` runs every rule over the real save
  and judges the answer: 1,661 runs judged, 2 flagged.
- `docs/questions-for-the-developer.md` gains a fifth question -- the 11 keys a
  real save carries that the game's own save routine never writes.
