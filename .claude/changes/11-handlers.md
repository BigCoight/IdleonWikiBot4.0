---
task: 11
bump: minor
format: false
renderer: true
---
- **The game's handlers that read its tables are rendered beside the rules.**
  Every `_event_`, `_customEvent_`, `init` and non-returning `_customBlock_`
  body that reads `CustomLists` and is not already a rule: 462 on 1.22, named
  by behaviour class (`ActorEvents_548.init`). `logic --markdown` and `update`
  write `logic/_handlers.json` and `logic/handlers/`; the app's `/handlers`
  page reads them on the rule browser's template. Each handler lists the table
  columns it reads as `Section[column]`, following a field set from a table in
  straight-line code. The rule corpus, its browser, the logic diff and the
  checks do not see them (decision 257).
- **The statement renderer prints a statement the compiler folded into a
  value as a statement.** Statements in a condition unfold into nested `if`s;
  an assignment used as a value is lifted where it runs first and bracketed
  elsewhere; a callback is a block under its call, a loop capture with its
  captured values; a write through the engine is `save.X`; `var e = this` is
  `this` wherever no callback shadows it; an engine binding nothing reads is
  dropped; `var x;` assigns nothing; `AddChatMessage`'s default-argument guard
  folds to its assignment.
- **The value-naming pass does not cross an effect.** A value is named only as
  a whole operand, never an assignment, a step or a random draw, and never a
  call where the code makes a call for its effect. `RoyalG.OutpostROGbon`
  printed `(1 + X) * 10` for `1 + X * 10`; `AFKfoodsTimeRedux` defined a name
  above the name it reads.
- `rewrite_statements` splits into `rewrite_effects` and `rewrite_returns`,
  byte-identical on the corpus.

`format` measured by exporting 1.22 with `main`'s code (`b368fcd5`) and this
branch's into two directories: 1,444 files, none differing. `renderer`: 165 of
1,722 rules on 1.22 move, each accounted for in `context/state/logic.md`;
rules with a malformed line fall from 50 to 0; `state` gains engine-alias reads
in 23 rules; `calls` and `params` do not move. `logic --markdown` takes about
five minutes longer for the handlers.
