---
task: 29
bump: patch
format: false
---
- **A span now sits on the loop it describes, not on the read.** Task 27
  resolved a computed index to the slots a loop walks and wrote it onto the
  read, so `save.TowerInfo[9..17]` claimed a line reads nine slots when at one
  iteration it reads one. Measured: **all 24 span sites are inside a loop body
  and none outside**, so the read was the only place a span could appear and the
  only place it was wrong. The read is left as the compiler wrote it and the
  loop header carries `# walks save.TowerInfo[9..17]` -- 24 sites become 11
  notes across 10 rules. `#` appears nowhere else in the 1,070 rules.
