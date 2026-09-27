# Task A06 — Simplify the logic output

**Status: DONE 2026-08-25.** Left `logic/simplify.py`, `logic/residue.py` and a
residue inventory of 264 rules, which Task A11 works from.

**Originally:** unblocked. The four open questions were answered on 2026-08-24;
they are
decisions 38–41 in `.claude/context/decisions_log.md`. Do not reopen them.

**Mechanism settled 2026-08-24** (decisions 46–49), after a second question round
raised while dispatching:

- **Notation transforms live in the rewriter (AST); statement-level transforms
  live in a new `logic/simplify.py`** that runs a *positional* peephole over the
  rewriter's rendered output. Comparison flips are safest at the AST node, where
  the operator and the literal side are both in hand; the statement passes need a
  statement and its neighbours, and the container alias needs positional state a
  name→value map cannot carry (decision 46).
- **The comma-expression-as-condition corruption is fixed here** — hoist the
  leading assignments out before the `if`, keep the last element as the condition
  (decision 47).
- **Residue goes in a sidecar `_residue.json`; `_rules.json` keeps its flat
  `{name: body}` shape** so the archive and `logic-diff` loaders stay untouched
  (decision 48).
- **This task lands before Task A03**, which later moves the finished
  `logic/diff.py` (decision 49).

## Problem

The maintainer: *"some lines are still engine garbage like this"*

```
for (i = save.DNSM.AtomBonCalc1 = 0; 9 > i):
    s = i++
```

and: *"The first math in some of the files is also is a bunch of intermediate
maths to get a final value. It's not much easier than the original right now."*

Both complaints are about the same 27% of the corpus.

## What is actually wrong — measured, not assumed

Surveyed across all of `exported/1.19/logic/_rules.json` on 2026-08-24.

**997 rules**, not the 994 quoted elsewhere in these documents. Of those:

| | Rules | Share |
| --- | ---: | ---: |
| Single-line — already readable | 726 | 72.8% |
| Multi-statement — the problem | 271 | 27.2% |

The single-line rules are fine and mostly want nothing but decision 39's operator
changes. Everything the maintainer is complaining about is in the 271. The longest rule is 234
lines. **27 of 56 files open with a multi-statement rule**, which is why the maintainer said
"the first math in some of the files" — the ugliest rule is disproportionately the
first thing on the page.

Patterns, counted over all 997:

| Pattern | Rules | Occurrences |
| --- | ---: | ---: |
| Yoda comparison — `9 > i`, `0 == t`, `50 < x` | 467 | 1,827 |
| Container alias — `e = save.DNSM` … `e.Field = s` | 115 / 124 | 350 / 307 |
| `for (cond):` header with no loop variable | 164 | 266 |
| Post-increment `y++` | 159 | 352 |
| Loop-counter idiom `s = i++` | 124 | 191 |
| Chained assignment `i = save.DNSM.AtomBonCalc1 = 0` | 119 | 177 |
| Short-circuit as a statement — `cond && (…)` | 112 | 206 |
| `-1 != …indexOf(…)` | 30 | 36 |

Note that yoda comparisons reach far beyond the 271 — `Minehead.Button_uHave` is a
*single line* with 61 pattern hits. Decision 39 improves the majority of the
corpus, including rules nobody thought were broken.

### Why the existing inliner does not catch the intermediates

`logic/rewrite.py:_collect_inlinable` already exists to substitute temporaries
away, and it is not broken — it is asking a stricter question than these rules can
answer. Line 147:

```python
if len(values) != 1 or len(variable) > 2:
    continue
```

The temporary must be assigned **exactly once in the whole rule**. In a procedural
rule `s` and `e` are reassigned constantly, so nothing qualifies and every
intermediate survives. That single condition is the whole reason the maintainer's second
complaint exists.

The fix is to ask a *local* question instead of a global one. Measured: **829
temporaries are assigned and then consumed on the very next line**, across 191
rules, and **750 of those 829 (90.5%) are a lone intermediate rather than a
chain** — only 38 cases run 2–3 deep.

That number is the design. A peephole over adjacent statements collapses most of
the noise and needs no dataflow analysis. Do not build an SSA pass for 38 cases
until the peephole is in and measured.

## What to build

### 1. Statement-level cleanup (decision 38)

Keep the statement structure. A rule that is a procedure still reads as one. Do
**not** fold rules into a single expression, and do **not** append a derived
"result" line — a derived value that cannot honestly be derived is exactly the
plausible-looking answer the first principle forbids.

Transforms, roughly in order of what they buy:

- **Adjacent-intermediate collapse.** `s = <expr>` immediately followed by a
  single use of `s` becomes one statement. This is the 829.
- **Loop idiom.** `for (i = 0; 9 > i):` / `s = i++` becomes `for s in range(9):`.
  Where the bound is an expression rather than a literal, `for s in
  range(save.Meals[0].length):`.
- **Container alias.** `e = save.DNSM` … `e.AtomBonCalc1 = s` collapses to
  `save.DNSM.AtomBonCalc1 = s`. The alias exists only because the minifier made
  it.
- **Chained assignment.** `i = save.DNSM.AtomBonCalc1 = 0` becomes two statements,
  and the loop-counter half usually disappears into the loop idiom above.
- **Short-circuit as a statement.** `50 < save.TowerInfo[9 + s] && (…)` becomes
  `if save.TowerInfo[9 + s] > 50:`.

### 2. Notation (decision 39)

Python-like pseudocode. `and`/`or` rather than `&&`/`||`. Comparisons written the
way a person says them, so `9 > i` becomes `i < 9` and `0 == t` becomes `t == 0`.
`-1 != x.indexOf("Tutorial")` becomes `"Tutorial" in x`. The renderer already
writes `if (…):` with a colon, so this finishes a direction it had started.

Flipping a comparison is not a cosmetic edit — `a < b` and `b > a` are the same
claim but `a <= b` and `b >= a` are easy to get wrong under a hurried
transformation. Pin the boundary cases with tests.

### 3. Residue reporting (decision 41)

A rule that still contains a recognised engine-garbage pattern after the pass is
flagged in its markdown and counted in the run's summary. Report the total the way
the extraction report already reports problems. Do not fail the build on it: a new
game pattern is nobody's fault and patch day is the worst time to be blocked.

The rule browser in Task A07 is where this list gets looked at, so make the flag
machine-readable in `_rules.json`, not only visible in the markdown.

### 4. Diff normalisation (decision 40)

This reformat touches 467 rules. Without protection the next `logic-diff` reports
almost everything as changed — which is the exact failure this project has already
been bitten by, when 510 of 994 rules "changed" and 13 really had.

The maintainer chose the durable fix over staging the reformat behind a capture: **the logic
diff normalises both sides before comparing**, so formatting can never again
masquerade as a game change.

**Sequencing.** This lands in `logic/diff.py`, which Task A03 moves to `diff/logic.py`.
Either do Task A06 first and let Task A03 move the finished module, or do Task A03
first and write into its new home. Confirm with the maintainer which, and do not do both at
once.

## Verification

There is no reference output to check against, so the burden is on the tests.

- A golden corpus over the real 997 rules: record the current output, apply the
  pass, and review the diff by hand before accepting it as the new baseline. This
  is the only thing that will catch a transform that changes meaning.
- Unit tests for each transform, named as statements about behaviour, in the style
  `test_loop_counter_becomes_a_range`, not `test_transform_3`.
- Boundary tests for the comparison flip, including `<=` and `>=`.
- A test that a rule with no recognised pattern passes through **byte-identical**.
  That is what stops the pass quietly reformatting the 726 rules that were already
  fine.
- The residue count is asserted, so a regression shows up as a number.

Report the before and after counts for every pattern in the table above.

## Do not

- Do not touch `extract/evaluate.py`. It is out of scope for the same reason it is
  out of scope in Task A04.
- Do not use regular expressions against JavaScript. Work on the AST, as the rest
  of the pipeline does. Regex over text this project generated itself — the
  rendered output — is fine, and is the right tool for the residue detector.
- Do not widen a transform to make one awkward rule fit. Leave it in the residue
  count and say so.

## Acceptance

- The `AtomCollider.AtomBonuses` rule the maintainer quoted reads as pseudocode, with the loop
  idiom, the alias and the chained assignment all gone.
- The 726 single-line rules change only where decision 39 applies.
- `logic-diff` between the old and new output reports no game changes.
- Residue is counted, reported, and present in `_rules.json`.
- Tests, ruff, mypy clean.
