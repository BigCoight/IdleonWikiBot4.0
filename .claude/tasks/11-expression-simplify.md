# Task 11 — Logic quality: expressions, input names, honest diffs

**Absorbs Task 12 and Task 17 (decision 94).** All three read the same logic
context -- the same standards, the same decisions, the same state files -- and a
worker pays that ~9,500-token read-in once per spawn. Task 17 was an S: an hour
of work behind a full read-in, which is mostly overhead. So they run as one task,
in this order:

| | Was | What it is | Applies or proposes |
| --- | --- | --- | --- |
| 1 | Task 11 | Simplify the expressions | **applies** — every rewrite is provable |
| 2 | Task 17 | The logic diff under-reports a new function's rules | **applies** — a count in a renderer |
| 3 | Task 12 | Name the logic inputs | **proposes only** — nothing reaches `overrides/` unconfirmed |

**The firewall between 1 and 3 is not negotiable.** Task 12's own brief argued it
should be separate precisely because it is inference where Task 11 is proof:
*"`x = (x + 1)` is `x += 1`, and a test says so... `t` is the atom index in
`AtomCollider.AtomBonuses` and something else entirely in the next function."*
Decision 22 still governs. Merging them saves a read-in; it does not merge their
standards, and a worker that starts applying inferred names has failed the task.

**Do 2 before 3.** The diff fix is an hour and touches one renderer; the naming
loop is open-ended and may not finish in one session. Landing the cheap certain
thing first means a session that runs out still delivers two of three.

Read all three briefs. Steps 1 and 2 are unchanged from what those briefs say;
this file is the one that governs order and scope.

## The original Task 11 brief follows

**Status: ready.** the maintainer answered the four open questions on 2026-08-25; they are
decisions 60–64 in `.claude/context/decisions_log.md`. Do not reopen them.

Follows Task 06, which cleaned up the *statements*. This one cleans up what is
left inside them.

## Problem

The maintainer, 2026-08-25, on the post-Task-06 output:

> Things like `!Object.prototype.hasOwnProperty.call(save.DNSM, "AtomBonCalc1")`
> can be simplified right, since its just a property accessor, and
> `save.DNSM.AtomBonCalc2 = (save.DNSM.AtomBonCalc2 + 1)` can become a `+=` and
> the brackets do not matter.

Both are in the current `AtomCollider.AtomBonuses`, which is otherwise now
readable — the loops, aliases and yoda comparisons are gone.

## Measured 2026-08-25, on the current output

Task 06 already ships a residue inventory in `_residue.json`: 264 of 997 rules
flagged across six categories. Two of those six are in scope here.

| Residue category | Rules | In scope? |
| --- | ---: | --- |
| `engine-cast` — `__cast(...)` | 134 | **No** — decision 61 |
| `engine-behavior` — `.getBehavior(`, `PixelHelperActor` | 132 | No |
| `uncounted-loop` | 128 | No |
| `post-increment` | 122 | No |
| **`has-own-property`** | **65** | **Yes** |
| **`index-search` — `.indexOf(`** | **29** | **Yes** |

Plus expression noise the residue detector does not track:

| Pattern | Rules | Sites | In scope? |
| --- | ---: | ---: | --- |
| Inline `if X then Y else Z` | 350 | 789 | **No** — decision 62 |
| `pow(x, n)` | 189 | 422 | **No** — decision 64 |
| `("" + x)` string concatenation | 85 | 335 | Yes |
| `.length` | 125 | 284 | Yes |
| **Brackets wrapping the whole RHS** | **116** | **264** | **Yes** |
| **`x = (x + 1)` → `x += 1`** | **95** | **195** | **Yes** |
| Arithmetic identities `* 1`, `+ 0` | 50 | ~74 | Yes |
| `Object.keys(x)` | 9 | 31 | Yes |
| **`else:` + lone `if` → `elif`** | **19** | **22** | **Yes** |

Every figure is exact except the arithmetic identities — that probe also matches
`* 1.5`, so the real count is lower and the detection you write must be exact.

## What to build

### 1. Augmented assignment — 195 sites

`X = (X + expr)` becomes `X += expr`, and likewise `-`, `*`, `/`. Both the
bracketed form (131 sites) and the bare `X = X + expr` (64) occur.

The left side must match the right side's leading term **exactly**, as text —
`save.DNSM.AtomBonCalc2` and `save.DNSM.AtomBonCalc2` — and not merely start with
it. `a[i] = a[i+1] + 1` is not an augmented assignment and a sloppy prefix match
will say it is.

Subtraction and division do not commute: `X = (expr - X)` is **not** `X -= expr`.
Only rewrite when the repeated term is the *first* operand.

### 2. Redundant brackets round the whole RHS — 264 sites

`x = (a * b)` becomes `x = a * b`, and only when the opening bracket's match is
the final character of the right-hand side. Walk the depth; do not regex it.

**This is the only bracket change permitted** (decision 60). A general
precedence-aware stripper is explicitly out of scope: `(a+b)*c` and `a+b*c` are
different sums, and treating brackets as noise once produced 421 false diffs that
hid 13 real ones. If a bracket's removal requires knowing an operator's
precedence, it is not this task's bracket.

### 3. `has-own-property` — 65 rules

```
Object.prototype.hasOwnProperty.call(X, "K")   ->  "K" in X
!Object.prototype.hasOwnProperty.call(X, "K")  ->  "K" not in X
```

The key is not always a literal: `hasOwnProperty.call(save.OtherPlayers, ("" + save.DummyList[1]))`
occurs, and after transform 6 that inner argument is `str(save.DummyList[1])`.
Handle a computed key, do not assume a string constant.

**But `"K" in X` is the wrong rendering for most of them.** the maintainer, 2026-08-25:
`DNSM` is not save data, it is where the developer caches calculated values so
they are not recomputed every game loop (decision 65). Measured: **55 of the 65
guards target `save.DNSM` specifically**. So

```
if !hasOwnProperty(save.DNSM, "AtomBonCalc1"):
    save.DNSM.AtomBonCalc1 = 0
    ...
```

is not a property test. It is *"if this has not been computed yet, compute it"* --
the lazy-initialise half of a memoisation. Rendering it as `"AtomBonCalc1" not in
save.DNSM` is technically correct and tells the reader the wrong thing, which is
the failure this project cares about most.

Render the cache-miss as what it is. The exact wording is yours to propose --
`if AtomBonCalc1 has not been computed:` reads well and `if AtomBonCalc1 not
cached:` is shorter -- but say what you chose and why. The 10 guards that are
**not** DNSM are genuine membership tests and take the plain `in` form, so the
transform has to tell the two apart rather than applying one blindly.

Related and not yours to fix here: the `save.` prefix on DNSM is itself wrong,
across 2,242 sites. That is a larger correction and it is on the developer
question list under "which containers are save state" -- do not widen this task
to cover it, but do not entrench it either.

### 4. `index-search` — 29 rules

```
X.indexOf(Y) == -1  ->  Y not in X
X.indexOf(Y) != -1  ->  Y in X
X.indexOf(Y) >= 0   ->  Y in X
X.indexOf(Y) == 0   ->  X.startswith(Y)    -- strings only
```

**The trap:** `== 0` means "starts with" for a string and "is the first element"
for an array. They are different claims and the output must not conflate them.
If the receiver's type cannot be established, leave the site alone and let it stay
in the residue count — that is what the count is for.

An `.indexOf` that is not compared against anything is not a membership test at
all. Leave it.

### 5. `else:` + lone `if` → `elif` — 22 sites

Task 06 produces `elif` in most places but leaves `else:` followed by a single
nested `if` in 22. Only collapse when the `if` is the *only* statement in the
`else` body.

### 6. Mechanical JS-isms — decision 64

- `x.length` → `len(x)` (284)
- `("" + x)` → `str(x)` (335)
- `Object.keys(x)` → normalised, your call which form, stated in the report (31)
- `* 1`, `+ 0` and friends dropped — **exact detection**, not the survey's
  approximate probe (~74)

`pow(x, n)` is left alone at 422 sites. It is already readable.

## Where this goes

`logic/simplify.py` exists, built by Task 06, and runs a positional peephole over
the rewriter's rendered output. Most of this belongs there.

The comparison-shaped transforms — `has-own-property`, `index-search` — may sit
better in the rewriter at the AST node, where the operator and its operands are
both in hand, which is where decision 46 put the notation transforms for the same
reason. Decide, and say why.

Update `logic/residue.py`'s counts as categories close. A category that goes to
zero should be observably zero, not silently absent.

## Verification

Task 06 established the method and it applies unchanged:

- **Golden corpus over the real 997 rules.** Record the current output, apply the
  pass, review the diff by hand before accepting it as the new baseline. This is
  the only thing that catches a transform that changes meaning.
- A rule with no matching pattern passes through **byte-identical**.
- Unit tests per transform, named as statements about behaviour.
- Explicit negative tests for the traps above: `a[i] = a[i+1] + 1` is not
  augmented; `X = (expr - X)` is not `-=`; an array `.indexOf(Y) == 0` is not
  `startswith`.
- The residue counts before and after, per category, in the report.
- `logic-diff` between old and new output reports **no game changes** — Task 06's
  normalisation should already absorb this, and if it does not, that is a finding
  worth more than this task.

## Do not

- Do not touch `extract/evaluate.py`.
- Do not remove a bracket whose removal needs precedence reasoning.
- Do not widen a transform to catch one awkward rule. Leave it in the residue
  count and say so.

## Acceptance

- `AtomCollider.AtomBonuses` shows `"AtomBonCalc1" not in save.DNSM` and
  `save.DNSM.AtomBonCalc2 += 1`, with the redundant brackets gone.
- `has-own-property` and `index-search` are at zero, or the remainder is
  explained per rule.
- Tests, ruff, mypy clean.
