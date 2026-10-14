---
task: fact-in-code
bump: minor
format: false
renderer: false
---
- New page `/facts/code?fact=<name>&version=<build>`: a fact drawn on the code it reads, each matched piece outlined, each hole labelled with the value it read, a chain's thresholds and keys marked with what they give, a refusal's nearest candidate marked. Linked from `/facts?fact=` and the catalogue.
- Shape readers (`Pieces`) report each hole's span; `Chain`, `Keyed` and `Fills` expose the nodes they read (`find_chain`, `limit_nodes`, `keyed_arms`, `Fills.arms`). Exported data is unchanged.
