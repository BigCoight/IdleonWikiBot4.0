---
task: architect
bump: patch
format: false
---
- Added Task 50, the largest on the board. It **inverts the naming default**:
  every unknown row gets a proposal weighted by evidence, instead of nothing
  being named until proven. **Decision 22 is untouched** — it governs what
  *binds*, and only `confirmed` still does.
- Measured: **1,693 bare numeric subscripts with no name at all**, against **124**
  confirmed index names today. Plus 572 input-parameter sites across five
  letters, 268 asset families, 48 ragged indices, and **179 of 236
  `_customBlock_` functions the corpus does not cover**.
- **`unreachable` is a verdict**, the maintainer's call: `save.TowerInfo[9..17]`
  has one indexed write in the whole bundle and the reference names no `Tower`
  index. Coverage is measured over rows with a *verdict*, not rows with a name.
