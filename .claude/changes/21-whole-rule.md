---
task: 21
bump: minor
format: false
---
- A logic rule whose changed terms cannot be sliced cleanly is now shown **whole**, marked line by line, instead of as a fragment. Term-slicing assumes an expression tree; a rule that is a procedure has none, so the matcher cut wherever the text diff landed and produced half an expression -- `RoyalG("StatueBon", 2, 0) / 100) * (1 +)` -- printed in bold as though it were a finding.
- The test is bracket balance: a fragment whose brackets do not close is not a term. Cheap, total, and needs no parse tree.
- Whole means one block, not two: each line is marked `-`, `+` or unchanged, rather than printing the old rule and then the new one. 1,070 rules have a median of one line, but the largest is 200 -- printing that twice is 400 lines to find one change in. Past the limit the unchanged runs collapse to a count, said out loud rather than dropped.

Recovered from a stash: another agent was working in the same checkout during Task 09 and ran `git stash -u`, which swept up its work along with Task 09's.
