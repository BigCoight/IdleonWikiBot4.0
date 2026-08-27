# Task 29 — One rule's temporaries leak into the next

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
