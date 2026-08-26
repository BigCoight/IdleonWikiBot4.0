---
task: 18
bump: minor
format: false
---
- **Every sprite sheet on 1.20a is now cut.** The maintainer worked through all
  76 grids the audit was unsure about, and with them written down the export
  goes from 143 sheets and 407 animations to **219 sheets and 610 animations**,
  with nothing withheld and nothing unresolved.
- The detector was right about **75 of the 76**. The one it had wrong is
  `Dreadnaught Captain`, cut 5 x 6 where the sheet is 7 x 6.
- The grid report stops calling a vouched-for cut withheld. The same sheets stay
  listed -- the audit goes on measuring a hand-written grid even though it no
  longer overrules one, which is how a stale entry stays visible -- but a page of
  written animations no longer says they are not written.

The `format` flag was measured, not judged: 1.20a extracted and exported at
`3733291` in a worktree and again here, key sets identical across all 352 files.

**One thing the corrected grid exposed, and it is not fixed here.**
`Dreadnaught Captain`'s sheet holds **40 frames** on its 7 x 6 grid, and the
resource record claims 29, so its death animation is cut eleven frames short.
The 29 is not its own: its record is one of the two that carry a second name
where the count belongs, and 29 is the count of the sheet next to it -- `Boomy
Mine`, whose picture has exactly 29 cells drawn in. So the pair's single count
belongs to the *first* name, and the second name has no readable count at all.
Nothing else on 1.20a is affected: the only other such pair is
`MotherlodeFISH`/`slimeB`, and that sheet is blank.
