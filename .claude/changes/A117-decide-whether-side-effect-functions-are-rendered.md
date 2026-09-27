---
task: A117
bump: patch
format: false
renderer: false
---
- **The corpus's boundary is now a decision rather than an accident of what the
  scan happens to find.** 697 functions in the game return no value of their own
  -- 66 marked blocks, 463 `_event_*` and 168 `_customEvent_*` -- and 14 are
  already rendered because they hold a string chain, which is a separate test
  and has never been about returning anything. **The other 683 stay out**, and
  `dispatch.py` now says so and why: the value check runs a rule against the
  game's own answer and needs a return, and the changelog reports arithmetic
  that changed. Two tests pin the property against the bundle rather than the
  count, so a new game build cannot fail them by adding a handler.
- **The three measurements that settle it, all taken rather than argued.** The
  cross-link that carried the whole-function mode -- 49 unrendered functions
  called from **908 sites**, reached by 356 rules -- is **17 of the 683 from 39
  sites** here, reached by 24 of the 1,678. All 683 render cleanly in 189 seconds, to
  **5,908,816 characters against the corpus's 906,771**. And **498 of them carry
  the compiler's temporaries raw** while **271 lines across 40 print an
  assignment inside a comparison**, so two thirds of the output would state the
  minifier's plumbing as though it were the game's.
- **The name is not the unit, and the walk that fixes it is recorded rather than
  left to be found twice.** 631 handler names are **1,391 definitions** --
  `_event_Updating` is written 37 times with 36 different bodies -- so keying on
  the name would render one arbitrary body and drop 928 silently. Matching each
  handler's prototype object against its class's own `__name__` resolves **all
  1,391 across 212 classes with no collisions**, which makes the honest volume
  1,443 documents and 9,147,826 characters of source: **7.0 times the 1,298,372
  the whole corpus is cut from**.

`format` and `renderer` are both measured false the short way: nothing outside
`.claude/` changed but one module docstring and one test file, so no exported key
and no rule's text can differ.

The brief's `6,200,986` reproduces, and it is the **largest** definition of each
repeated name; the pipeline's own rule keeps the **first**, which is `5,687,019`.
The brief's rendering of `ResourceGather` puts its second `if` at the top level
and the source is `A && (B, C && D)`, so it is nested.

`ArbitraryCode.AddChatMessage` prints `if null == r = temp = e = 0:` six times in
the shipped corpus -- an assignment used as an expression, rendered without its
parentheses and with a hoisted name leaked into it. It is written down in
`.claude/tasks/render-an-assignment-used-as-an-expression-with-its-parentheses.md`
rather than fixed here: it is one of the two reasons the boundary sits where it
does, and the same shape is 271 lines of the 683.
