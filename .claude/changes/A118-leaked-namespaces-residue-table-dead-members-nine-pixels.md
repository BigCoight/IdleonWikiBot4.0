---
task: A118
bump: patch
format: false
renderer: false
---
- **`main` is green again, and the engine-namespace bound is two numbers rather
  than one.** All 28 leaked namespaces were read: the 22 task A114 placed are
  unchanged, and the 6 new ones are all whole-function rules task A115 added, with
  every receiver either the function's own parameter -- `IsPointInPolygon(e, t)`
  splits both strings it was handed -- or a local the body assigns above the
  call. So a branch rule's bound stays **22** and a whole function's is **6**,
  counted apart because they move for different reasons: one when a dispatching
  function gains arms, the other when the corpus takes in another function. One
  number over both reported the corpus growing as this category leaking.
- **A run that did not check the real corpus now says so.** It prints
  `THE REAL CORPUS WAS NOT CHECKED` with the count, and the skip that caused it
  no longer lies: a checkout with the game installed and no extracted sections
  used to skip with "game bundle not available", which was untrue in both halves.
  Task A115 shipped a red `main` on `3346 passed, 90 skipped`, and the two checks
  that would have caught it were among the ninety.
- **The residue table in the logic state note is re-taken: 297 of 1,678 rules
  carry residue, against the 215 of 1,070 it claimed.** Every figure had moved
  and one had moved to zero -- `engine-cast` said 136 and the category has been
  closed since, so a reader took the largest source of residue in the corpus to
  be still there. It is now split into branch rules and whole functions, dated,
  and says which single command re-takes it.
- **The sky is not nine pixels out, and the nine was the window's title bar.**
  Re-measured across all seven towns: four have their sky in view and all four
  land **exactly** on the handler's own arithmetic -- `zDesertaTown`,
  `wLavaaTown`, `vSpiritaTown` and `uAquaaTown`, spanning three `_YinitialBG`
  values and three cameras. Every screenshot carries a 32-pixel title bar, so the
  scene row at image row 0 is 32 above the engine's `getScreenY()`; that cancels
  everywhere an actor is drawn at `y - camera`, and survives here because the
  camera is an argument to a formula -- `32 * 135 / (height - 540)`, which is
  **8.9 pixels on a map 1024 tall**. Nothing was added to cancel it and the
  handler's formula was right as shipped.
- Two members of the questions tool that nothing read are gone:
  `question_renderers._section_block`, the long form `unnamed_column_question`
  superseded when the public document stopped printing sampled values, and
  `question_finders.ROOT`, `paths.REPO_ROOT` under a second name. Both generated
  documents are byte-identical across the removal.

**Where the suite was run.** `../wt-118`, a worktree, with
`generated/sections/1.20d` and `1.21` copied into it -- 27 MB -- so that nothing
skipped for a missing corpus. **3,459 passed, 13 skipped**, no failures, and the
new banner stayed silent, which is what says the corpus was checked. Ten of the
thirteen are one build, `1.20a`, that this checkout does not hold. Tests
collected 3,471 -> **3,472**: one test function added against `main`, none
removed.

The main checkout was not used because another task owns it -- 106 of its source
files were mid-edit while this ran. **An archive is not what a worktree lacks**:
`archive/` is tracked and comes with one, paks and all. What it lacks is
`generated/sections`, which is 14 MB a build and is why `TestTheRealCorpus`
skipped for task A115.

`format` and `renderer` are measured by what can reach either artefact. Importing
every command's module pulls in **425** of the package's modules, and of the
three non-test source files this branch changes, **two are not among them**:
`question_finders.py` and `question_renderers.py` are reached by the questions
tool and by nothing else, so neither artefact can see them. The third,
`map_picture.py`, is reachable and its change is a docstring -- parsing the file
before and after and comparing the syntax trees with every docstring removed
gives the same tree, so no statement of it moved. Both flags are therefore
`false` by what the code can do rather than by reading the diff.

Task A117 landed on `main` while this ran and this branch is rebased onto it. It
changes `core/logic/dispatch.py`, so the corpus was re-measured after the rebase
and has not moved: 1,678 rules, 100 of them whole functions, 297 with residue,
and the engine-namespace split still 22 and 6.

The two towns whose sky an image-background layer covers entirely
(`GrasslandaTown`, `ySnowaTown`) and the one whose sky search does not settle
(`xSpaceaaTown`) are named in `context/decisions/identification.md` rather than
counted as disagreements.
