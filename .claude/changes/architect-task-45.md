---
task: architect
bump: patch
format: false
---
- Added Task 45. On 1.20b -> 1.20c the changelog produced 12 edit bullets across
  8 logic pages and **not one** of them says where the change is; the diff-fence
  colour path, which already works, fired **0 times**.
- `Sailing.BoatUpgCostQty` reports an edit *"9 times"* where the game made
  **three** changes -- three cost branches, each a ternary the compiler writes
  three times. A number true about the rendering and false about the game.
- Also scoped: `exported/<version>/new/`, somewhere to go and look at what a
  patch brought -- 79 new assets on this one.
