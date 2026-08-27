# Task 29 — Two things Task 27 left wrong in the rewriter

Part A is a cross-rule state leak Task 27 found, measured and deliberately did
not fix. Part B is something Task 27 built that is wrong in every place it
fires. Both are `logic/rewrite*.py`. **Do B first** -- it is smaller, and it is
currently printing a false statement.

---

# Part A — One rule's temporaries leak into the next

**Found by Task 27, diagnosed and measured, deliberately not fixed.** The full
workings are in `.claude/context/state/logic.md` under *Known and not fixed*;
this is the spec.

`Rewriter.rewrite` clears the inline map with the assignment that fills it:

```python
self._inlined = self._collect_inlinable(node) if self.inline else {}
```

`_collect_inlinable` renders each candidate value through `_node`, and `_node`
substitutes whatever `_inlined` holds — which, on the right-hand side of that
assignment, is still the previous rule's map. One rule's temporaries are spliced
into the next rule's collected values, and it compounds.

Measured on 1.20a, each function in a fresh `Decipherer`: **19 of the 57 logic
functions change what a later rule renders as.** Two rules show it on the page —
`playerfitsinshape.circle` reads `save.OtherPlayers[me.getHeight(e[r].getXCenter())]`,
half of it from `createPolygon.MbsWireframe`.

## Why it is not a one-line fix

Both candidates were built and measured by Task 27, then reverted.

| | measured |
| --- | --- |
| clear `_inlined` before collecting | corpus becomes order-independent (0 rules differ between two iteration orders, span counts agree at 324); **4 rules render worse**, gaining a dead `<expr> = <expr>` line |
| also drop an assignment whose target is inlined | those 4 come out clean, 24 rules change in all; but returning `""` from `_n_assignment_expression` corrupts **expression** position — `Divinity.BlesssBonus` ends a line on a bare `or`, `FarmingStuffs.BeanTradeQTY` loses `h = t[u++]` while the next line still reads `h` |

The second is right as a *statement* and wrong as an *expression*. That is the
seam decision 46 draws, so it is a design call: an inlined name in assignment-target
position is a dead statement, and the renderer has to know which position it is in.

## Done means

- The corpus is order-independent: deciphering the 57 functions in any order
  gives byte-identical rules and identical per-run counts.
- No rule gains an `<expr> = <expr>` line or a dangling operator. Golden corpus
  over all 1,070, reviewed by hand.
- `logic-diff` old vs new reports no game changes.
- The rules it does change are listed, with what each now says and why that is
  the truer reading. Some of them are `[i++]` becoming `[s]`, which is a
  correctness fix in its own right — `i++` twice on one line increments twice.

---

# Part B — A span inside a loop body says the wrong thing

Task 27 part A resolved a computed index to the span of slots a loop touches.
It attached the span to the **read** instead of to the **loop**:

```
for s in range(9):
    if save.TowerInfo[9..17] > 50:
        cache.DNSM.AtomBonCalc1 += max(0, save.TowerInfo[9..17] - 50)
```

At one iteration that reads **one** slot. The line says it reads nine.

**The same rule shows the correct shape two loops down**, untouched because its
index needed no resolving:

```
for s in range(len(save.Meals[0])):
    if save.Meals[0][s] >= 30:
```

That reads perfectly. The index stayed.

## Measured

**15 lines render a span. All 15 are inside a loop body.** That is not a
coincidence to work around -- a span is *derived* from a loop, so the only place
it can appear is the one place it is wrong.

## A span is a statement about the loop, not the read

Put it where it is true. The loop header is the natural home:

```
for s in range(9):                 # save.TowerInfo[9..17]
    if save.TowerInfo[9 + s] > 50:
```

Or resolve the index into something self-describing and drop the span entirely.
**Your call, but say which and why** -- and note that if a rule reads a span
outside any loop, that form is correct and must be left alone. Check whether any
exist rather than assuming the 15 are all of them.

## Do not

- Keep the span on the read "because it is more informative". It is more
  informative and it is false, which is the trade this project never makes.
- Lose the span altogether. It was worth deriving; it just belongs one line up.

## Done means

- No line inside a loop body renders a span where one slot is read.
- The `AtomBonuses` example reads as truly as its `save.Meals[0][s]` neighbour.
- The count of spans, and where they now appear, is reported.


---
