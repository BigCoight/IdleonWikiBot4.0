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
- **The atlas records that two routes reached the same slot.** Task 24's write
  inference and its transcription agree on **106 of the 143 recorded slots**,
  disagree on 11, and 26 are never written at all -- computed on every report
  run and written down nowhere. Each entry now carries `corroborated_by`,
  `write_evidence` and `unmatched`, and `source` stays unblended because a name
  transcribed from another project is a different kind of claim from one read
  off the game's own code.
- **No new name was written in, and the measurement is why.** Of the write
  inference's 813 proposals, **508 have no name at all** and of the 305 that do,
  every English phrase comes from the transcription: the write route's own 162
  names are the *container the value was read from*, so `save.UserInfo[0]` --
  the player's username -- would have been printed `?OptionsList`.
- `overrides/save_indexes.toml` stopped claiming a proposed entry "never reaches
  the deciphered logic". Task 25 made that untrue; the header now says behind
  the flag only, marked only, and never in a capture.
- **One rule's temporaries no longer leak into the next.** The rewriter cleared
  its inline map with the assignment that filled it, so every candidate value
  was rendered through the *previous* rule's map: **19 of the 57 logic functions
  changed what a later rule said**. The corpus is now order-independent -- 0
  rules differ between two decipher orders, from 2 before.
- **A value is never substituted into an assignment's target**, which is a place
  and not a value. That is what printed
  `cache.DNSM.GrimoireTotLV + save.Grimoire[r] = …` -- an assignment to a sum.
  In statement position such a line is dead and goes; in expression position it
  stays, because there its value is what the expression evaluates to.
- **The inliner no longer inlines a value that steps a counter.** `h = t[u++]`
  and `_ = h` chain onto one increment, so substituting stepped it twice.
- Together: **55 of 1,070 rules change**, and `Summoning.GrimoireUpgTotal` --
  which rendered one way from the CLI and another in `_rules.json`, the second
  reading perfectly while saying the loop counter steps twice per iteration --
  now reads `for r in range(len(CustomLists.GrimoireUpg)):` with
  `+= save.Grimoire[r]` under it.

`format: false`, measured: `export --version 1.20a` with the new code into a
separate root gives 150 repositories, 42,071 rows, 41,260 keyed, 32 problems,
and `repo/` and `ts/` are byte-identical to the trees the pre-task code wrote.
`repos/overrides.py` gained three optional fields on `SaveIndex`, but no
repository reads that table.

`_rules.json`'s content moves, as two rendering fixes must: 64 of 1,070 rules
across the task. `logic-diff` over the same bundle before and after reports 0
added, 0 removed, 0 functions moved, and of 183 term edits not one has a number
on either side.
