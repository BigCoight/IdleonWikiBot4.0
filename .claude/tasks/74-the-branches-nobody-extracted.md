# Task 74 — The branches nobody extracted

The logic corpus holds 1,069 rules and the game calls **512 branches it does not
have**, across **47 of the 55 dispatching functions** we already decipher. This
is not a naming gap or a rendering gap. The branches were never extracted.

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

## The measurement, and the noise around it

A raw count of every `_customBlock_X("name")` gives **3,849** branches "missing"
and is mostly rubbish: `addImgInst` alone accounts for 2,312 and its first
argument is an image name, `DropSomething`'s is an item id, `PlaySound`'s is a
sound. **A function whose first argument is a literal is not thereby a
dispatcher.**

Restricting to functions the corpus **already** holds branches for — which proves
they dispatch — gives the real figure:

| | |
| --- | ---: |
| dispatchers we decipher and that are called with a literal | **55** |
| **branches called but never deciphered** | **512** |
| functions missing at least one | **47** |

| miss | called | have | function |
| ---: | ---: | ---: | --- |
| 79 | 88 | 9 | `Dreamstuff` |
| 51 | 56 | 5 | `SkillStats` |
| **46** | **70** | **24** | **`ArbitraryCode`** |
| 33 | 134 | 102 | `Holes` |
| 31 | 34 | 3 | `ArcaneType` |
| 24 | 41 | 41 | `Holes2` |
| 21 | 22 | 1 | `ActionBlock` |
| 20 | 36 | 16 | `RiftStuff` |
| 19 | 39 | 20 | `WorkbenchStuff` |
| 18 | 86 | 68 | `Summoning` |

**`ArbitraryCode` missing 46 of 70** is the one that should worry a reader: it is
the dispatcher this project has deciphered since the beginning.

**`Holes2` is a different shape and worth its own answer.** 41 deciphered, 41
called, and **24 of the called ones are not among the 41** — so it has branches
we hold that nothing calls with a literal, *and* branches called that we do not
hold. Two gaps in one function, and only one of them is this task's.

## What to build

**Phase 1 — why they were missed.** `logic/dispatch.py:44 branches_of` finds a
function's branches. Something about these 512 defeats it. **Find the cause
before writing a fix**: one reason that explains 400 of them is worth more than
47 special cases, and a fix aimed at the symptom will quietly miss the next
build's.

**Phase 2 — extract them**, into the same corpus, rendered by the same renderer,
reachable by the same browser. A branch that arrives is a branch the existing
checks can then find fault with.

**Phase 3 — say what changed.** 512 new rules is a large movement in a corpus of
1,069. `distortion`, `against_bare_values` and `rules_against_the_game` all run
over it, and **Task 51 measured that 98 of 1,069 rules were checked by nothing.**
Re-take that number afterwards; it will move, and in which direction is a
finding.

## What this is not

**It is not Task 70's `Fact`.** That machinery reads *a constant the game ships
nowhere else* out of a `_customBlock_`, and its own docstring is explicit that it
**is not a way to read the whole of the game's logic** — 236 such functions hold
two million characters, and the largest are procedures no repository wants. Facts
stay narrow. This task is about branches the corpus should already have had.

Where a newly-extracted branch turns out to hold a constant a repository wants,
**that is a `Fact`, and Task 70 built the way to take it.** Task 70 is unmerged
at the time of writing; check before depending on it.

## Already decided

Decisions 22 and 94 stand. A branch is extracted or it is not — **there is
nothing to infer here**, which is what makes this a different kind of task from
the naming work. If a branch cannot be extracted, that is reported with the
reason, not approximated.

## Acceptance

- **The cause is stated before the fix**, and the fix is aimed at it. Say how
  many of the 512 each cause accounts for.
- **512 re-measured after extraction**, with what remains and why.
- **`ActionBlock`'s 22 are in the corpus**, including the four `Kill*` and
  `MakeOutpost_RG`, and render.
- **`ArbitraryCode` reaches 70 of 70**, or the shortfall is named.
- **`Holes2`'s two gaps are separated** — branches held but never called, and
  branches called but not held — with a count for each.
- **Task 51's "checked by nothing" figure is re-taken** against the larger
  corpus and the movement explained.
- `renderer:` and `format:` measured, not judged. The corpus growing by half is
  a comparison-visible change.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`core/logic/dispatch.py:44` for `branches_of` and `:91` for `find_branch`;
`core/extract/facts.py` (Task 70, unmerged) for the narrow case and its own
statement of what it refuses to be; `context/state/logic.md` for Task 51's 98 of
1,069; `core/tools/checks/` for what runs over the corpus once it grows.
