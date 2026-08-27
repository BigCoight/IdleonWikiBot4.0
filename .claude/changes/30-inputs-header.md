---
task: 30
bump: patch
format: false
---
- **A rule's `inputs:` header lists what that rule reads.** The parameters come
  from the enclosing dispatch function, so every branch of
  `_customBlock_Breeding(e, t, i, s)` inherited all of them whether it touched
  them or not: measured, **1,303 of 1,947 declared names never appear in their
  rule at all**. The header now lists **594**, and **493 of the 975 rules print
  no `inputs:` line** rather than an empty one.
- A name the rule writes before ever reading was never the caller's argument and
  goes silently -- `Breeding.ShinyBonusS` showed `t` as an input and as
  `for t in range(4)`, and its real input is `i`. A name read as the input and
  *then* reused stays and says so: `inputs: t (read, then reused as a counter)`,
  33 of them, because `DungeonCalc.RNGdropID` branches five ways on `t` before
  turning it into a counter.
- **The suite's shared decipherer was annotating today's bundle with the
  previous build's tables** -- the mismatch `cli/logic.py` refuses at the
  command line, running unremarked in `tests/conftest.py`. It surfaced as 17
  tests skipping with "game bundle not available" while the bundle loaded fine.
  Measured before repointing: all 17 pass against the archive's newest capture
  and not one asserts a 1.19 value. **1,681 passed with 17 skipped becomes
  1,698 with none.**

Presentation-layer throughout: `Deciphered.reused` is not written to
`_rules.json`, whose shape the archive and the logic diff depend on. No formula
changed and no export did -- `repo/` and `ts/` are untouched by any of it.
