# Current state

**An index. The measurements live in `state/`.**

Split by subject 2026-08-25, for the same reason the decisions log was: a worker
was reading every measurement in the project to find the four that governed its
task.

| File | What it holds |
| --- | --- |
| [`state/overview.md`](state/overview.md) | what works today, and every open loop |
| [`state/archive.md`](state/archive.md) | the archive, as built and measured |
| [`state/assets.md`](state/assets.md) | assets, images and sprites |
| [`state/logic.md`](state/logic.md) | the logic output, measured |
| [`state/port.md`](state/port.md) | the 3.0 port gap |
| [`state/structural.md`](state/structural.md) | structural debt and the layout |
| [`state/findings.md`](state/findings.md) | what past workers found while building |
| [`state/issue-2-part-6.md`](state/issue-2-part-6.md) | the bugs of issue 2, Part 6, traced in the game's code, and which have a wiki note |

Your dispatch prompt names the ones your task needs.

## The rule these files exist under

**Everything here is measured, not estimated. Re-measure before trusting it** —
this project has repeatedly found that plausible assumptions about the game's
data are wrong, and confidently.

## Keep the latest measurement, not the series

A state file accumulates: a number is measured, then measured again a week later,
and both stay. **A series of superseded numbers reads as a set of live ones.**

So when you add a measurement, **replace the one it supersedes** rather than
appending beside it. What survives a replacement:

- the **reason** a number moved, where that is a finding rather than a date
- what was **tried and failed**, so it is not tried again
- a **ceiling** — what no amount of the current method can reach — which is a
  different fact from what nobody has got to yet

`state/port.md` carried five coverage snapshots and `state/assets.md` four naming
tables before this was applied on 2026-08-29.

## Where a measurement goes

To the file whose **subject** it belongs to. `state/findings.md` is for what a
task learned *while building* — a gotcha, a wrong assumption caught, a defect in
somebody else's code — not for the numbers its subject file already holds.
