---
task: nobisect-blessing-calculator
bump: minor
format: true
renderer: false
---
- Nobisect's Blessing on the Divinity tables carries its formula: the game's `BlesssBonus` rule for the scaled god is read into the gadget's formula language (`L × 50 × min(1.8, max(0.1, …))`) over six page fields (All Skill Efficiency, the Mining and Choppin Efficiency bubbles, STR, AGI, WIS). The published curve keeps today's value (5 a level, the factor's low bound) and gains `formula`; the gadget computes from it, so the value follows the fields. The blessings and divines tables publish the boxes' names and labels (`values.inputs`), drawn once above a table by `{{#invoke:Divinity|blessingInputs}}`.
- New rules fact `divinity_blessing_rule` (`Divinity.BlesssBonus`). `level_formula` reads a run of assignments (`e = DNSM, s = max(…), e.h.Held = s, …`): an assigned name is the formula it was given, and a name assigned only a game attribute stands for it.
- The formula is checked at build against the rule run for three characters (no efficiency, a middling one, a high one); a build where they differ refuses the page.
- Exported data: a curve may hold `formula` (`format: true`: the Divinity blessing curve of the scaled god gains one key).
- Measured on the newest build: formula equals the rule at s = 1 (90 a level), s ≈ 45 (mid, 9.4 a level) and s = 100 (5 a level). Tests ran in a worktree without `generated/`; `test_fact_invariants` needs `facts-history` (about an hour) for the new fact and was not run.
- Wiki files changed locally, not saved: `Module:PerLevel` (curve field `formula`), `Module:Divinity` (`blessingInputs`), the calculator gadget (a curve with `formula` is computed from it).
