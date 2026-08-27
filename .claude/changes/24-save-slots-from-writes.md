---
task: 24
bump: minor
format: false
---
- The numbered save slots can be named again. `extract/writes.py` collects every
  write to a `save.<attribute>[n]` as an AST node -- the assignment, its
  right-hand side and the function it sits in -- and `tools/save_slots.py` ranks
  what that is worth into `docs/save-slots.md`. **8,077 writes across 949 slots,
  595 of them proposed**, against the 22 writes the deciphered rules corpus holds.
- The ceiling is reported rather than implied: **368 slots are written only with
  constants** (282 of those only ever 0 or 1) and cannot be named this way, and
  **648 more are read and never written**, which this method cannot touch at all.
- The cloud save's key table is extracted as a new section, `_savekeys.json`:
  **175 entries across 174 keys**, read out of the game's own serialiser. This is
  what says `OptLacc` is `OptionsListAccount`, and it is measured rather than
  inferred -- the game states it.
- **135 save-slot names transcribed by hand from `idleon-efficiency`**, each
  citing the file and line it came from. 110 of them are also reached by a write
  here, which is two independent routes to one answer; 15 name something the
  writes do not, and are listed for review rather than resolved.
- Confirmed names are printed inside formulas --
  `save.OptionsListAccount[369 = Emperor kills]`. Nothing is confirmed yet, so no
  formula has changed; `overrides/save_indexes.toml` is where a person turns a
  proposal into a name.

`format: false`, measured: capture 1.20a exported with the old code and the new
gives byte-identical `repo/`, `list/` and `ts/` -- 150 repositories, 652 files,
32 problems either side. Nothing downstream reads the new section, and with no
confirmed name the annotator returns its input unchanged.
