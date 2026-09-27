# Task A26 — A death frame, a changelog that stays put, and a diff that reports noise

**One bar and five known obstacles.** A is sprites and B is the changelog's
destination -- both independent. C, D and E are the diff reporting more than what
changed; run **D, then C, then E**. Each green as its own commit.

**Parts C, D and E are means, not the end.** The bar below is the end, and the
task is not done while any change line carries more than one term.

## THE BAR — this task is not done until this holds

The maintainer, 2026-08-27, and it governs every part below:

> **Every change in the logic changelog reads as one term per line**, where a
> term is **one read from the save, the cache, or a shipped table**.

The two shapes that are already right, and are the target for everything else:

```
- **Added** Companions 171 (Armadillo), additive
  `+ Companions(171 = Armadillo)`

- **Moved** CardBonus 14 (+{% Crystal Mob Spawn Chance), no longer as a
  percentage bonus; now additive
  `* (1 + CardBonus(14 = ...) / 100)  ->  + CardBonus(14 = ...)`
```

**Measured, 1.19 to 1.20:**

| Terms on one rendered change line | Lines |
| --- | ---: |
| 1 -- correct | 63 |
| 2 | 25 |
| 3 | 10 |
| 4 | 4 |
| 5 | 3 |
| **6 or more** | **7** |

**49 of 112 lines carry more than one term (43%).** The worst are two ~950
character lines carrying **22 terms each** -- whole `return` statements in
`ResearchStuff` and `DamageDealed`.

**Drive the >1 column to zero.** Report the table before and after.

### Not acceptable, and it is the maintainer's own example

```
### `ArcadeCost`
- **Added** `else if t >= 70 then round(max(0.6, 1 - StampBonus("GoldBallz") / 100)
  * (20 + (10 * save.ArcadeUpg[floor(t)] + pow(save.ArcadeUpg[floor(t)], 1.92))))`
```

One line, three reads, a whole pricing branch, and no sentence.

**A whole added branch is not one term, and listing its terms alone would lose
what was added** -- a new price tier, not three unrelated reads. So name the
branch, then its terms, one per line:

```
- **Added** a price tier for `t >= 70`, reading:
  - `StampBonus("GoldBallz")` -- capping the discount at 0.6
  - `save.ArcadeUpg[t]` -- twice, linear and to the power 1.92
```

The exact wording is yours. The bar is: **a sentence saying what happened, and
one term per line beneath it.** If a shape defeats that, say so and show it
rather than emitting a wall -- an unsolved case named is progress; an unsolved
case printed as a paragraph is what this task exists to remove.


---

# Part A — The walk takes the first frame of the death

**Status: ready, small, queueable.** The maintainer: the walking GIFs stutter
right at the end. They do, and it is the boundary Task A22's brief said to
re-check and its report did not.

## Measured against the reference tool

`D:\Projects\GIT\IdleonSprite\output\all`, the hand-tuned set that has been in
use:

| Animation | ours minus reference |
| --- | --- |
| Idle | **0 on 94** — Task A22's fix holds |
| **Walking** | **+1 on 98 of 102** |
| **Death** | **−1 on 111 of 114** |

Walk and death move together and the total is conserved, so this is a boundary,
not a grid. A collapse pose at the end of a walk loop is exactly what a stutter
looks like.

## The rule, derived from the reference rather than argued

Taking each monster's `MovingFrame` and `DeathFrame` against the reference's own
frame counts, across every monster it covers:

| | Monsters |
| --- | ---: |
| `idle == MovingFrame` **and** `idle + walk == DeathFrame − 1` | **92 of 96** |
| one further off at the death boundary | 3 |
| off at both | 1 |

So in `sprites/animate.py`:

```python
dying = max(walking, min(death_frame, total))       # now
dying = max(walking, min(death_frame - 1, total))   # what the data says
```

**Both earlier readings were half right.** Task A18 called the two markers
different kinds of number and moved the idle boundary; Task A22 measured that the
asymmetry was not there and removed it. Neither checked the *other* boundary.
Measured, `MovingFrame` is a count of idle frames and `DeathFrame` sits one past
the first death frame — the asymmetry is real, it is just not the one Task A18
described. Say this in the docstring, which has now been wrong twice in two
different ways.

## The four that do not fit

Three are one further off at the death boundary and one is off at both. **Name
them and say whether they resolve.** Do not widen the rule to swallow them — a
rule tuned until every monster fits is how this boundary has moved twice already.
If they are genuinely different, they are override material, not evidence against
the 92.

## Verify all three, and by looking

Task A22 verified idle against the reference and shipped a walk regression. Its
own brief said *"the walk boundary moves with it, so re-check the walks too"*.
The check existed and was not run, so this brief makes it a criterion:

- **Idle, walking and death** all compared to the reference, all three counts
  reported. Idle must stay at its current zero difference.
- **Open a walking GIF and watch the loop.** The last frame of a wrong walk is
  visibly a collapse. Counts are corroboration; the eye is the test.
- Watch the death animations too — they gain a frame, and the fade is appended
  after the last real frame, so check the fade still starts from the right one.

## Acceptance

- Walking and death both reach zero difference against the reference, bar the
  four named exceptions.
- Idle is unchanged.
- A walking GIF loops without a stutter, confirmed by watching it.
- The docstring describes the boundaries as measured, with both previous
  readings noted as superseded.
- Tests, ruff, mypy clean.


---

# Part B — What `update` writes, and where

The maintainer: the improvements from the changelog tasks show in the terminal,
and the folder on disk never updates. Both halves of that are true, and the
second is worse.

## `--markdown` is off by default

A plain `changelog 1.19 1.20` writes **nothing** -- measured, zero pages touched.
The help explains why: *"so that re-reading an old comparison cannot overwrite a
patch's own report."*

**That reason expired.** It was written when pages were flat files named for the
label. Task A10's amendment moved them to
`generated/exported/<new version>/changelog/`, keyed by the capture being
reported -- so re-reading 1.19 to 1.20 now writes exactly 1.20's own page, which
is the page it should write. The guard outlived the layout it guarded, and
nobody noticed because `update` still wrote one on capture.

Make the export the default destination. Keep a way to send it elsewhere, and say
what happens on a re-run.

## And `update` must maintain `exported/latest/`

`generated/exported/latest/` is committed (decision 141) and **nothing keeps it
current** — the architect copied it in by hand on 2026-08-28 and it will go stale
at the next capture.

`update` writes `exported/<label>/`. It must then refresh `exported/latest/` from
it, so the committed folder is always the newest capture and `git diff` on it is
exactly what the patch changed.

- **Exclude `images/`.** 15,000 PNGs that delta badly; they rebuild from the
  archived pak on demand. `.gitignore` already excludes them, so writing them
  there is silent waste rather than an error.
- **A real copy. Not a junction, not a symlink.** On 2026-08-28 a junction into
  `archive/` was followed by `git worktree remove --force` and destroyed seven
  captures. Nothing in this repository links to anything ever again.
- **Replace, do not merge.** A file that existed in the last capture and not in
  this one must disappear from `latest/`, or the folder becomes a union of every
  build and the diff stops meaning anything.
- Say how long it adds to `update`. 712 files and 54 MB is not free, and if it is
  slow enough to notice, that is worth knowing before it annoys somebody.

**Check what `git status` says afterwards.** The point of the folder is that a
capture produces a reviewable diff; if it produces 712 modified files with no
content change — a timestamp, a key order, a trailing newline — then it produces
noise and the diff is worthless. Fix that here rather than discovering it on the
next patch.

## Two patch reports are missing entirely

| Capture | Changelog on disk |
| --- | --- |
| 1.18, 1.19 | **none** |
| 1.20 | 33 pages -- regenerated by a worker today, by chance |
| 1.20a | **none** |

They were moved to `generated/exported/changelog/` by Task A10 phase 0, then
dropped when its amendment changed the layout again. A move followed by a
re-move, with nothing checking the files arrived.

Under the old `.gitignore` these pages were *"the only part of a patch's record
that git holds"*. That changed deliberately -- they are output now -- but output
that nothing regenerates is just lost.

**Backfill them.** Both pairs were checked and regenerate cleanly:

```
1.18 -> 1.19      works
1.20 -> 1.20a     works
```

## Verification

- A plain `changelog old new` writes its pages to the export, and says where.
- `update` refreshes `exported/latest/` from the capture it just wrote, without
  `images/`, by copying rather than linking, and the resulting `git status` is a
  reviewable diff rather than 712 files touched for nothing.
- `1.19` and `1.20a` have changelog pages; `1.20`'s is unchanged or better.
- Re-running a comparison is safe and its behaviour is stated.
- The four sections still reconcile with the terminal output -- what is printed
  and what is written are the same report.

---

# Part C — The fallback fires on the two easiest rules

`KillPerKill` still opens with *"the change could not be isolated to a term, so
the rule is shown whole."* It could be. The wrapping from Task A22 renders it
perfectly legibly -- two marked lines of 40 characters -- and then the sentence
above claims defeat on a change the page has just shown clearly.

## Which rules actually need the fallback

All ten shown whole on 1.19 to 1.20:

| Rule | adds | removals | distinct adds |
| --- | ---: | ---: | ---: |
| `ArbitraryCode.KillPerKill` | 2 | 0 | **1** -- the same term twice |
| `Summoning.RooCatchFishQTY` | 1 | 0 | **1** -- a single added term |
| `Spelunk.ShopUpgBonus` | 38 | 21 | 29 |
| the other seven | 2-8 | 1-6 | all distinct |

The seven are genuinely restructured and the fallback is right for them. The two
at the top are the simplest cases there are, and they are the ones falling back.

**This was the architect's misjudgement, not the last worker's.** Task A22's brief
said *"if it is one rule, the wrapping is the whole fix"*; the worker measured 1
of 10 and did exactly that. The count was the wrong question -- *which* cases
matters, and these are the two a reader most expects a sentence for.

## The rule to add

**A term added identically in more than one place is still one term change.**

`KillPerKill` inserts `* (1 + RoyalG("StatueBon", 2, 0) / 100)` into both branches
of a ternary -- the same product written twice, which is how this game writes a
conditional bonus, so the shape will recur. Report it once, and say where:

```
- **Added** RoyalG("StatueBon", 2, 0) as a percentage bonus, in both branches
```

**Check `RooCatchFishQTY` too.** One added term and nothing removed should
already be the easiest case in the corpus; find out why it falls back and say
whether the same rule covers it.

## Keep the fallback honest

- The seven restructured rules **must still fall back**. A rule tuned until
  nothing falls back is a rule that will one day summarise a rewrite as a tweak.
- When it does fall back, the sentence stays -- it is true for those.
- Report the split: how many rules read as terms, how many shown whole. If the
  whole-shown count does not drop by exactly the rules this fixes, something else
  changed and that is worth knowing.

## Verification

- `KillPerKill` reads as a term change naming both branches, and no longer claims
  it could not be isolated.
- `RooCatchFishQTY` either reads as a term change or its reason is stated.
- The seven restructured rules are unchanged, still shown whole.
- The counts are printed and reconcile.

---

# Part D — The whole-rule diff never learned to mask renames. **Do this before C.**

From `DamageDealed.md`, four changed lines that are one compiler temporary
changing its name:

```diff
-     for o in range(floor(save.FoodSlotsOwned)):
-         if "Blank" != save.EquipmentOrder[2][o] and ...
+     for _ in range(floor(save.FoodSlotsOwned)):
+         if "Blank" != save.EquipmentOrder[2][_] and ...
```

`o` became `_`. The game did nothing.

**Decision 150 already solved this for the term matcher** -- *"the term matcher
now masks minified names the way the rule-level comparison already did; 75 term
edits become 67, and the eight that go are exactly the renames."* Task A22 built
the whole-rule path afterwards and it never got the same treatment. One path
learned; the other did not.

Measured across the ten rules shown whole:

| | Changed `+` lines |
| --- | ---: |
| Total | 71 |
| **Matched by a `-` line differing only in minified names** | **23 (32%)** |
| `Spelunk.ShopUpgBonus` | 19 of its 38 |
| `DamageDealed.Max` | 4 of its 7 |

**Reuse decision 150's masking rather than writing a second one.** Two maskers
that disagree is a worse bug than one path missing it, and it would be invisible
until a rename fell between them.

## This changes which rules Part C is about

A rule whose diff is mostly renames may not need the fallback at all once they
are masked: `DamageDealed.Max` has 4 of 7, and `ShopUpgBonus` half of its 38. So
**do Part D first**, then measure Part C's split on the masked diff. Counting
before masking counts noise.

Report both numbers -- rules shown whole before masking and after. If the count
does not fall, the masking is not reaching this path and that is the finding.

## Verification

- The `o` to `_` example renders as no change at all.
- The whole-shown count is reported before and after masking.
- Masking comes from decision 150's existing implementation, not a second copy.
- A real change that happens to sit on a line with a rename is still shown.

---

# Part E — A line 80% identical to its neighbour is printed twice in full

From `DamageDealed.md`, one factor appended inside a `max(...)`:

```diff
-  * max(1, (1 + Companions(12 = Ancient Golem)) * ... * (1 + 0.5 * Companions(168 = Crystal Glunko)))
+  * max(1, (1 + Companions(12 = Ancient Golem)) * ... * (1 + 0.5 * Companions(168 = Crystal Glunko)) * (1 + Companions(170 = Magician Grub)))
```

Two ~200-character lines, and `* (1 + Companions(170 = Magician Grub))` is the
whole change.

**Measured: 47 changed-line pairs across the logic changelog are more than 80%
identical.** Both are printed whole.

Task A22 wrapped one mathematical object per line, which fixed the top level. This
factor is *inside* `max(1, ...)`, so the wrapping never reached it. Its report
says recursion into brackets *"was measured and made KillPerKill worse, so it was
dropped"* -- which was the right call for a blanket rule.

**So make it conditional, not blanket.** Recurse only where it pays: a line still
long after top-level wrapping, whose counterpart is nearly identical. Where
KillPerKill got worse, leave it. State the condition you chose and the count it
affects.

An alternative worth weighing rather than assuming: keep the line whole and mark
the differing run inside it. That may read better than a deeply wrapped nest, and
it is less code. Try both on this example and say which you would rather read.

## Warning from the measurement

A naive "exactly one inserted run" test finds **1** of these, not 47 -- `difflib`
splits an insertion into pieces when the surrounding text repeats, which it does
constantly in a chain of `* (1 + ...)` factors. Do not size this with character
diffing alone, and do not let a run-count decide what is shown.

## Verification

- The `Magician Grub` example shows the added factor and not two 200-character
  lines.
- The count of near-identical pairs printed whole is reported before and after.
- `KillPerKill` does not regress -- it is the case that made blanket recursion
  worse, so it is the one to check.

---

# C, D and E are one family

All three are the diff reporting more than what changed: **23 of 71 lines are
renames** (D), **2 of 10 fallbacks are avoidable** (C), **47 line pairs are
near-identical** (E). Fixing D changes C's numbers, and fixing E changes what a
reader sees in the rules both leave behind. Do **D, then C, then E**, and report
the whole-shown count at each step -- three numbers that should each fall.

## If you need more

`sprites/animate.py`'s module docstring, and Task A22's brief in
`.claude/tasks/done/` for what was measured last time and what it missed.
For Part B: decision 115 and Task A10's phase 0 for how the changelog moved, and
`cli/changelog.py` for the flag.
