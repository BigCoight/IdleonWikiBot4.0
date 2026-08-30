---
task: architect
bump: patch
format: false
---
- **A published rule says something the game does not do.**
  `ArbitraryCode.CardChanceDaily` renders `while e < len(s[save.AFKtarget])` and
  then reassigns `s` on the next line, so the bound changes every iteration. The
  game binds `t` once before the loop and the bound is fixed.
- The inliner substituted a value whose base is reassigned inside the scope it
  landed in — Task 29's family, and a member of it that survived because 29's
  fix was scoped to statement position.
- **Nothing in the project can see this.** Every check is a *drop* check or a
  *value* check: `against_bare` counts calls, reads and strings and a compiler
  temporary is none of them; the value check cannot run the rule; and
  `rules_against_the_game` needs a `_customBlock_` counterpart it has not got.
  Task 51's first deliverable is **how many rules are checked by nothing.**
