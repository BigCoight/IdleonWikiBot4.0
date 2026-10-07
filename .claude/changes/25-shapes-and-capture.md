---
task: 25-shapes-and-capture
bump: minor
format: false
renderer: false
---
- Facts can be declared as shapes: a JavaScript pattern with typed `$holes`, anchored on a string, block or name, matched exactly once on a canonical tree that resolves aliases, flips comparisons, sorts commutative operands and removes temporaries. `Pieces` reads several patterns into one record; `Chain` runs a threshold chain instead of matching it. A refusal names the missing hole and the nearest candidate in the code.
- 33 fact readers are declared as shapes. Each reads what its old reader read on every archived build it read; seven now also read older builds (`gaming_layout`, `jar_collectible_pages`, `jewel_rules`, `palette_rules`, `sneaking_charm_rule`, `windwalker_rules`, `zenith_market_cost`), so 1.00 exports six more repositories.
- `companion_legacy_odds` finds its code by its bytes rather than walking the bundle: 18 s to 0.02 s on 1.22.
- New command `facts-history`, writing each fact's value per archived build to `generated/facts/history/`, and an app page `/facts` listing the values that changed. The update report lists the facts whose value changed since the previous build.
- New app page `/capture`, opened from each body on `/rules` and `/handlers` or by a string: click parts of the drawn code to offer a shape, read it on the newest build, and save its declaration and test.
