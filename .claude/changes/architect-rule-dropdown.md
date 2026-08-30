---
task: architect
bump: patch
format: false
---
- Task 50 gains the rule browser's dropdown. **The unit is the logic function,
  not the rule**: 57 functions against the 1,069 rules, and against the **165**
  repositories the data browser's dropdown already carries — so the shape is
  proven at more than twice the size.
- **The dropdown and the search compose.** Narrow to a function, filter within
  it, with `residue only` working alongside both, and an **all functions** entry
  that keeps today's whole-corpus search reachable.
- `docs/commands.md` regenerated: it recorded 141 arguments and the parser now
  carries 143.
