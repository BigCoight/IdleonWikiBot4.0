# Task 11 — Logic quality: expressions, input names, honest diffs

**Absorbs Tasks 12 and 17** (decision 94), folded in here — those files are gone
and this is the whole spec. Decisions 60–65 settle the simplification forks;
decision 22 governs the naming half. Do not reopen them.

Three phases, **in this order**, because the first two are certain and the third
is open-ended: a session that runs short still lands two.

| | Applies or proposes |
| --- | --- |
| 1. Simplify the expressions | **applies** — every rewrite is provable |
| 2. The logic diff under-reports new rules | **applies** — a count in a renderer |
| 3. Name the logic inputs | **proposes only** — nothing reaches `overrides/` unconfirmed |

**The firewall between 1 and 3 is not negotiable.** Phase 1 is proof: `x = (x+1)`
is `x += 1` and a test says so. Phase 3 is inference: `t` is the atom index in one
function and something else in the next. A confidently wrong *good-looking* name
is worse than `t`, because `t` at least admits it is unidentified. A worker that
starts applying inferred names has failed the task.

## Phase 1 — the six transforms

Counts are sites over the 997-rule corpus, measured 2026-08-25, and they are the
verification target. Re-measure; say so if they have moved.

**1. Augmented assignment — 195.** `X = (X + expr)` becomes `X += expr`, likewise
`-`, `*`, `/`. Bracketed (131) and bare (64).
*Traps:* the left side must equal the right side's leading term **exactly, as
text** — `a[i] = a[i+1] + 1` is not augmented, and a prefix match will claim it
is. `-` and `/` do not commute: `X = (expr - X)` is not `X -= expr`.

**2. Redundant brackets round the whole RHS — 264.** Only when the opening
bracket's match is the final character. Walk the depth; do not regex it.
**This is the only bracket change permitted** (decision 60). A precedence-aware
stripper is out of scope: treating brackets as noise once produced 421 false diffs
that hid 13 real ones.

**3. `has-own-property` — 65 rules.** `hasOwnProperty.call(X, "K")` becomes
`"K" in X`, negated becomes `not in`. Keys are not always literals — handle a
computed key.

**But 55 of the 65 target `save.DNSM`, which is a cache, not save state**
(decision 65). Those are *memoisation guards*: "if this has not been computed yet,
compute it". Rendering them as a membership test is technically correct and tells
the reader the wrong thing, which is the failure this project cares about most.
Render the cache-miss as what it is; the wording is yours to propose and justify.
**The transform must tell the two apart** — the other 10 are genuine membership
tests and take the plain `in` form.

**4. `index-search` — 29 rules.** `indexOf(Y) == -1` becomes `Y not in X`;
`!= -1` and `>= 0` become `Y in X`; `== 0` becomes `startswith`, **for strings
only**.
*Trap:* `== 0` means "starts with" for a string and "is the first element" for an
array. If the receiver's type cannot be established, leave the site in the residue
count — that is what the count is for. An `.indexOf` compared against nothing is
not a membership test at all.

**5. `else:` plus a lone `if` becomes `elif` — 22.** Only when the `if` is the
sole statement in the `else` body.

**6. Mechanical JS-isms** (decision 64): `.length` to `len()` (284), `("" + x)` to
`str(x)` (335), `Object.keys(x)` normalised — your call, stated (31) — and `* 1`
and `+ 0` dropped with **exact** detection, not the survey's approximate probe
(~74). `pow(x, n)` is left alone at 422 sites; it already reads.

**Out of scope, settled:** `engine-cast` (61), `engine-behavior`,
`uncounted-loop`, `post-increment`, inline conditionals (62), `pow` (64).

**Where.** `logic/simplify.py` runs a positional peephole and takes most of this.
The comparison-shaped transforms may sit better at the AST node in the rewriter,
where operator and operands are both in hand — decision 46 put the notation
transforms there for that reason. Decide, and say why. Update `logic/residue.py`'s
counts as categories close: a category that reaches zero should be observably
zero, not silently absent.

## Phase 2 — the diff under-reports a new function's rules

Build `1251d9b28be3` to `25daf0ee63c5` added **73 rules**. The report said
`NEW functions (1) RoyalG` and `NEW rules (10)`, which reads as "this patch added
10 rules".

63 of the 73 belong to `RoyalG`, which is itself new. **The grouping is correct —
do not change it.** Listing 63 rules of a wholly new function would bury the 10
that appeared in code that already existed. The defect is that the report never
says how large the new function is, so the arithmetic cannot close:

```
NEW functions (1)
    RoyalG  (63 rules)
NEW rules (10)  -- in functions that already existed
```

`diff/logic.py`'s renderer. Check whether `REMOVED functions` carries the same
shape rather than assuming it does.

## Phase 3 — name the logic inputs (proposals only)

Measured: **1,802 input names across 902 rules, every one of them one or two
characters.** `t` in 902 rules, `i` in 826, `s` in 71. Nothing is named, so there
is no partial credit to build on and no convention to match.

**Names are per-function, never global.** `t` in two rules is two different
parameters that happen to share a minified name; a global binding would be wrong
900 times over. Key everything by rule or function.

Evidence, strongest first — a proposal states which it rests on:

1. **Indexing a named section.** `save.Atoms[floor(t)]` says `t` indexes `Atoms`.
   `overrides/section_indexes.toml` and `tools/index_atlas.py` already do most of
   this work.
2. **Comparison against known constants** — enum values, or literals matching a
   table's keys.
3. **Call sites** — who calls the function, and with what. `logic/dispatch.py`
   already locates them.
4. **The rule's own name and its siblings.** `AtomBubbleUpgCost(i, t)` sits beside
   `AtomMaxLv`; a family often shares a parameter meaning.

Shape is the established override pattern, unchanged: a tool writes ranked
proposals with their evidence to `docs/logic-inputs.md`; the maintainer confirms
into `overrides/logic_inputs.toml`; better annotations give the next round better
evidence. **A generated report never writes a binding.** Twenty proposals a round,
and a short round is the correct outcome when the evidence runs out. An input with
no evidence keeps its minified name — that is the honest state, and the count of
unnamed inputs is a reported number.

## Also: `logic --version` reads the installed game, not the version named

`cli/logic.py` builds `Decipherer(args.version, bundle)`; with no `--bundle` that
is `None`, which falls back to `load_bundle()` — **the installed game**.
`--version` only picks which sections supply the annotator's names, not which
bundle is parsed. `logic/markdown.py`'s `Decipherer(version)` has the same hole.

So after a patch, `logic --version 1.20` parses the *new* build into
`generated/exported/1.20/logic/`. Silent contamination, decision 90's shape. The
pipeline itself is safe — `store/update.py` and `store/rederive.py` both pass a
bundle explicitly — so only the manual command is exposed, and its default is the
unsafe one.

**Fix:** refuse when `--version` names anything but the installed build, unless
`--bundle` is given or a re-derive is asked for, and say which bundle was read
either way.

## Verification

Task 06's method, unchanged:

- **Golden corpus over the real 997 rules** — record, apply, review the diff by
  hand before accepting a new baseline. Only this catches a transform that changes
  meaning.
- A rule matching no pattern passes through **byte-identical**.
- Negative tests for every named trap: `a[i] = a[i+1] + 1` is not augmented;
  `X = (expr - X)` is not `-=`; an array's `.indexOf(Y) == 0` is not `startswith`.
- Phase 2: a new function's rules are counted and **not** also listed under
  `NEW rules`; the numbers reconcile; the real corpus reproduces 63 and 10.
- Residue counts before and after, per category, in the report.
- `logic-diff` between old and new output reports **no game changes**. If it does,
  that finding is worth more than this task.

## Do not

- Touch `extract/evaluate.py`.
- Remove a bracket whose removal needs precedence reasoning.
- Widen a transform to catch one awkward rule — leave it in the residue count and
  say so.
- Entrench the `save.` prefix on DNSM (wrong across 2,242 sites) or widen this
  task to fix it. It is on the developer question list.

## Acceptance

- `AtomCollider.AtomBonuses` reads with `save.DNSM.AtomBonCalc2 += 1`, the
  redundant brackets gone, and the `AtomBonCalc1` guard rendered as a cache-miss
  rather than as a membership test.
- `has-own-property` and `index-search` at zero, or the remainder explained per
  rule.
- The logic diff's numbers add up without the reader doing arithmetic.
- Phase 3 produces proposals only; `overrides/logic_inputs.toml` gains nothing
  unconfirmed.
- Tests, ruff, mypy clean.

## If you need more

Decisions 22, 46, 60–65 in `context/decisions/logic.md` — the settled forks and
the DNSM correction. `context/state/logic.md` — what Task 06 built and measured.
