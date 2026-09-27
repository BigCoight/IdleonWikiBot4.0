# Task A83 — A curve and its arguments are one thing

The maintainer, 2026-09-05, to Task A79:

> *"Write a note for the architect to take a look through ALL models to see if
> we can make them scalings. Its not your task but the Architect should write it
> as one."*

**The evidence is `.claude/notes/curves-across-the-models.md`**, measured
2026-09-05 against `generated/exported/latest/repo`, 165 repositories. It is a
survey, not a plan, and it is deliberately not restated here — **read it first.**
Re-take its numbers; everything below is the shape of the work.

## The argument, in one line

**Coefficients cannot be named apart from the function beside them.**
`x1=2, x2=50, decayMulti` is *a multiplier approaching 3x, half of it at level
50*; `x1=23.5, x2=1.5, bigBase` is *23.5 base plus 1.5 per level*. `x2` is a
rate under `add` and an interval under `intervalAdd`. Split into columns, they
invite exactly the invented label this project refuses to write — decision 22.

Task A79 did this once, for `Bubble`, and moved `Scaling` into
`models/common/scaling.py` so anything can hold it.

## What to build

**Group A — six repositories, 326 rows**, each curve one `formula.is_known`
reads. The note has the table; use its row counts as the check that nothing was
lost. `BubbleRepo` is the seventh and is already done.

Two of the six need a decision rather than a substitution, and the note says
what each is: **`StampData`'s second, cost-shaped curve**, and
**`ChapterBonus`'s `x3`–`x6`**, which are not the curve and stay where they are.

**`Scaling` and `formula.Bonus` are the same idea twice.** `Bonus`'s own
docstring claims exactly this generality — *"attaches to any model carrying
`func`/`x1`/`x2`"* — and **nothing imports it but its own tests.** Only a
`Model` can be a field, be diffed, be presented and be exported. Decide which
survives: `Scaling` absorbing `at`, `description`, `render` and `sample`, or
`Scaling` growing a `bonus` property. One of them, not both.

**`Meta.leaf` is undeclared on `Scaling`**, so a changed curve decomposes into
up to three changelog lines instead of one sentence. `formula.describe` can say
it better than `func(x1, x2)` does. Settle it here, once, rather than seven
times.

## What is not in scope

**Group C — 3,196 rows across 52 repositories — is not converted.** Nothing in
those rows names a function, and calling them a curve is the invented meaning
this whole task exists to avoid. They go to the identification work with the
note's counts, and the answer there produces either a curve name or real field
names.

**Group B's two are questions, not edits.** `GameClassRepo.familyScaling` has 8
of 29 rows saying `txt`, which is not a curve; `ButtonTaskRepo.scaling` speaks a
different vocabulary entirely. Both go to
`reports/questions-for-the-developer.md`.

**The test is whether the game or the wiki names them, not whether a name can be
thought of.** The card is the contrast: `x1` and `x2` there *were* nameable
because `{{InfoCard}}` publishes them as `bonus=` and `reqtier=`, so 79 named
them. Nothing publishes the bubble's, so it stayed a curve.

## Already decided

Task A79 settled `Bubble` and moved `Scaling`. **This does not reopen either.**

## Acceptance

- **Group A's six converted**, one at a time, each with its row count from the
  note as the check that nothing was lost.
- **`StampData`'s cost curve named or left**, with the reason recorded either
  way.
- **One of `Scaling` and `formula.Bonus` remains**, and the dead one is gone
  rather than left importable.
- **`Meta.leaf` decided**, shown as a rendered changelog line for a changed
  curve — before and after.
- **Group C untouched**, and Group B's two written to the developer list.
- **`format` measured, not assumed.** The export shape changes. When checking a
  page on a branch run `wiki-changes --rebuild`: the cache is keyed on the
  format and renderer versions, both assigned at merge, so a branch that changed
  a model is otherwise served pages built before the change, silently.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`.claude/notes/curves-across-the-models.md` is the survey and the cost, written
by the task that did this once. `models/common/scaling.py` is the model,
`models/formula.py` the abstraction it duplicates, `models/world2/bubble.py` and
`repos/world2/bubble_repo.py` the worked example of the same edit.
