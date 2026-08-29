---
task: 37
bump: minor
format: false
---
- The page-against-bundle value check runs **973 of 1,070 rules**, up from 865,
  and all 973 agree; **0 disagreed at any point**. Eight read-spelling
  conventions the two sides did not share: the `str(x)` cast (24 rules), a
  method call keeping its receiver (24), the engine's own class registrations
  (22), `x.indexOf(y) != -1` as `y in x` (14), five smaller ones together (11),
  `while cond:` (6), a counted loop's span note (6) and `e++` (1).
- A loop the range idiom cannot count now says `while cond:` instead of
  `for (cond):`, which named no variable and walked no sequence on a page that
  is otherwise Python-shaped. 31 rules. No construct is added to the statement
  runner -- a `while` becomes the same loop a `for … in range` already becomes.
- `!x` is rendered `not x` and a counter step alone on a line is rendered
  `e += 1`, so the page uses one spelling for each idea rather than the
  compiler's alongside its own. 4 and 17 rules.
- An index annotation no longer carries a character that ends an argument, so
  `Talent(1, 289 = WOAH, THAT WAS FAST!)` stays inside the argument it
  annotates.
- Our rules against the game's own functions: **1,530 agree, 14 differ**, up
  from 1,527 agree.
- The 97 rules the check still cannot run are named and grouped rather than
  counted: 32 name different reads on the two sides, 32 build an object and push
  onto it, 21 render an assignment or a comma effect inside a condition, 5 never
  return, 4 spend the statement budget and 3 fail on a real value.

`format: false` measured, not judged: `_rules.json` for 1.20b was regenerated
and compared against the committed artefact. **The key set is identical and so
is every record's field set** -- 1,070 rules, `formula`/`calls`/`state`/`params`
throughout. 133 formulas changed *text*, which is the point of the task. The 20
rules whose `params` differ are stale in the committed artefact rather than
changed here: nothing in this branch touches `logic/inputs.py` or the dispatch.

The `logic.residue` `uncounted-loop` flag looks for `while` instead of `for (`,
and `post-increment` no longer fires on the 11 rules whose only step was a bare
`e++` -- in both cases because the thing the flag counts has genuinely stopped
happening, not because the flag was loosened.
