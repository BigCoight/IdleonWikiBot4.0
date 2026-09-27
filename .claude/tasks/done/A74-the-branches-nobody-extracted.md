# Task A74 — The branches nobody extracted

The logic corpus holds 1,069 rules and the bundle tests **313 branch names it
does not have**. **215 of those are missed by a single structural cause**: the
extractor walks only the direct children of a function body, so a chained
`else if` — nested inside the `if` before it — is invisible to it. This is not a
naming gap or a rendering gap. The branches were never extracted.

**Everything below was measured on 1.20d, 2026-09-03, from
`archive/bundles/84cff975ded2.js.gz` against `archive/84cff975ded2/rules.json`.
Re-take it.**

## The worked example that found it

The maintainer asked where the game keeps three class-unlock tasks. They are
branches of `_customBlock_ActionBlock`, which is called with **22 distinct
literal names** — and the corpus holds **one**:

```
AddDPSDummyDmg · AutoUseAllEggies · CompleteSpelunkTut · CondenseChest2B
GiveAllEZaccessFR · GiveAtoms · GiveBreedEXP · GiveCookRibbon
GiveIdleSkillingReward · InitItemDefinitions · KillArcaneMobs
KillGraveyardMobs · KillReindeer · KillWormholeMobs · MakeOutpost_RG
ReSync_Skill_Type_N1 · RecalcChipBonuses · RiftTaskProgress · ShimmerTrial
SwapPremStats · WormholeMob · anyBasicAttack
```

`InitItemDefinitions` is the one we have. `KillGraveyardMobs`, `KillReindeer`
and `KillArcaneMobs` are the three master classes' abilities; `MakeOutpost_RG` is
the fourth master class's. **None of them is in the corpus**, so none is
rendered, checked, diffed or named.

## The measurement, corrected twice

**The first two numbers I produced were both wrong, in the same way.** A raw
count of every `_customBlock_X("name")` gives **3,849** missing branches, of
which `addImgInst` alone is 2,312 — its argument is an image name. Restricting to
functions the corpus already holds branches for gives **512**, which is still
wrong: **a literal passed to a dispatcher is not thereby a branch key.** Sampled,
**332 of 400** of those 512 never appear as `"name" == param` anywhere.

The honest measure counts only names that **are** a string-equality branch test,
in either order, anywhere in the bundle:

| | |
| --- | ---: |
| distinct names used as a branch test | **1,373** |
| in the corpus | 1,060 |
| **not in the corpus** | **313** |

## And one cause explains 215 of the 313

`dispatch.py:44 branches_of` walks `definition.body.named_children` — **the
direct children of the function body only.** A chained `else if` is not a direct
child: it is the *alternative* of the `if` before it, nested one level deeper for
every link in the chain.

**Every branch written as `else if` is missed. All 215 of them.**

| | |
| --- | ---: |
| missing, written as `else if` at least once | **215** |
| missing, plain `if` only — a second cause | **98** |

Sampled the other way: **400 of 400 branches the corpus *does* hold are plain
`if`.** The extractor has never once seen a chained branch.

That is why `ActionBlock` has exactly one. `InitItemDefinitions` is the first
`if` in its chain and the other 21 hang off it — including
`else if("KillReindeer"==e)` and `else if("KillWormholeMobs"==e)`, which is
visible in the bundle.

**The remaining 98 are plain `if` and need their own explanation** — `Bonus`,
`Cards`, `Experience`, `FIGHTING`, `ChoppinSpeed`, `Event_EndedSentence` among
them. Do not assume one cause covers both groups.

## What to build

**Phase 1 — confirm the cause, and find the second one.** The `else if` account
above is the architect's and covers 215 of 313. **Confirm it against the parse
tree rather than against this brief**, then explain the other 98 — they are plain
`if` and something else defeats them.

**Phase 2 — extract them**, into the same corpus, rendered by the same renderer,
reachable by the same browser. A branch that arrives is a branch the existing
checks can then find fault with.

**Phase 3 — say what changed.** Up to 313 new rules in a corpus of 1,069 is a
large movement. `distortion`, `against_bare_values` and `rules_against_the_game` all run
over it, and **Task A51 measured that 98 of 1,069 rules were checked by nothing.**
Re-take that number afterwards; it will move, and in which direction is a
finding.

## What this is not

**It is not Task A70's `Fact`.** That machinery reads *a constant the game ships
nowhere else* out of a `_customBlock_`, and its own docstring is explicit that it
**is not a way to read the whole of the game's logic** — 236 such functions hold
two million characters, and the largest are procedures no repository wants. Facts
stay narrow. This task is about branches the corpus should already have had.

Where a newly-extracted branch turns out to hold a constant a repository wants,
**that is a `Fact`, and Task A70 built the way to take it** —
`Fact(name, block, about, read)`, with `block_body` finding a `_customBlock_`
definition and `read_facts` keeping what failed apart from what did not. **Task
70 is still in flight at the time of writing** and its branch also touches
`repos/talent/` and `models/talent/`; check whether it has landed, and do not
work in `../wt-70`.

**One thing to take from `facts.py` regardless.** `block_body` picks a
definition by *"the longest wins"*, because a function's name appears at every
call site as well as at its definition. If `branches_of` is ever handed the
wrong definition, it finds no branches and reports none — worth ruling out while
you are in there.

## Already decided

Decisions 22 and 94 stand. A branch is extracted or it is not — **there is
nothing to infer here**, which is what makes this a different kind of task from
the naming work. If a branch cannot be extracted, that is reported with the
reason, not approximated.

## Acceptance

- **The `else if` cause is confirmed or refuted by measurement**, not by reading
  the code and agreeing with this brief. Say how many of the 313 it accounts for.
- **The 98 plain-`if` misses have their own stated cause**, or are listed with
  what defeated them.
- **313 re-measured after extraction**, split into the 215 chained and the 98
  plain, with what remains and why.
- **`ActionBlock`'s 22 are in the corpus**, including the four `Kill*` and
  `MakeOutpost_RG`, and render.
- **`ArbitraryCode` reaches 70 of 70**, or the shortfall is named.
- **`Holes2`'s two gaps are separated** — branches held but never called, and
  branches called but not held — with a count for each.
- **Task A51's "checked by nothing" figure is re-taken** against the larger
  corpus and the movement explained.
- `renderer:` and `format:` measured, not judged. The corpus growing by half is
  a comparison-visible change.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`core/logic/dispatch.py:44` for `branches_of` and `:91` for `find_branch`;
`core/extract/facts.py` (Task A70, unmerged) for the narrow case and its own
statement of what it refuses to be; `context/state/logic.md` for Task A51's 98 of
1,069; `core/tools/checks/` for what runs over the corpus once it grows.
