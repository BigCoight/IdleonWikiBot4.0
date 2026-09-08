# Render an assignment used as an expression with its parentheses

**A rule in the shipped corpus prints a line that is not valid and does not say
what the game does.** `ArbitraryCode.AddChatMessage` prints this six times:

```python
if null == r = temp = e = 0:
    r = 0
```

The source is Haxe's default-argument idiom, which the minifier folds into the
call that needs it:

```js
t = bb.get().scenes.h[48].getID(),
null == (r = _ = e = 0) && (r = 0), null == _ && (_ = 0), null == e && (e = 0),
s = c.createFadeOut(1, e << 16 | _ << 8 | r)
```

Two things go wrong, and they are separate:

1. **The parentheses around an assignment used as an expression are dropped.**
   `null == (r = _ = e = 0)` is printed as `null == r = temp = e = 0`, which
   reads as a comparison against `r` followed by three assignments. The project's
   first principle is that a plausible-looking value is worse than an error; this
   is not even plausible.
2. **A hoisted name leaks into the middle of it.** `_` is printed as `temp`, so
   the line names a variable the reader cannot find anywhere else in the rule.

**The whole idiom is dead and could fold away entirely.** `r = _ = e = 0` is
never `null`, so the guard never fires; the three lines exist only to default a
colour that is always black. `null == (x = 0) && (x = 0)` simplifies to `x = 0`,
and the six lines become nothing.

## What it is worth

**Measured 2026-09-08 on 1.21 (`47a60ba994e6`).** Six lines in one rule of the
1,678 -- and **271 lines across 40 functions** of the 683 side-effect functions
decision 257 keeps out. That second number is why this is written down rather
than left: it is one of the two reasons that boundary is where it is, and a
statement renderer worth reopening the question with has to fix this first. The
other shape it produces is `if "Scripticus" == s = r[e++]:`.

## Where

`core/logic/rewrite_expressions.py` renders the comparison;
`core/logic/simplify_scaffolding.py` is where a fold of the dead guard would go.
`ArbitraryCode.AddChatMessage` is the one rule in the corpus that shows it, so
it is the regression test.
