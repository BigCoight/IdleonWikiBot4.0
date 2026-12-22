# Task L5: changelog drafts from the game's logic

**Model:** Opus · **Effort:** `medium` · **Size:** M. **Needs the logic pages' `formula_parts.py` and `systems.py` on main** (L2, branch `task-W94`). It holds up nothing: it may finish after History is released.

**Read [`.claude/WORKER.md`](../WORKER.md) first**, then the design, [`history-design.md`](../context/decisions/history-design.md): it is signed off and is the spec. This task is section 7's D; section 4, "Drafts from the game's logic", is the spec. **Lean:** fewest calls, batched scripts, short reports.

## The work

- `core/diff/changelog/logic_drafts.py` and a command in `core/cli/logic.py`, using `core/diff/logic.py`, `core/logic/formula_parts.py` and `core/logic/systems.py`.
- One page per pair of builds, `generated/history/logic/<old>__<new>.html`, **on this machine only**: nothing goes to the wiki.
- Under each changed rule, a ready `{{Changelog}}` call as W29 defines it, with `version` and `group` filled in.

## Done when

- Each changed rule of a build has its coloured before and after, and a call that, pasted with words filled in, lands under its system.
- The counts match the design's (13 rules from 1.24 to 1.25, 40 from 1.23b to 1.24), or the difference is explained.
