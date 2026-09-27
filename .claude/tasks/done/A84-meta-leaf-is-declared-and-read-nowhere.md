# Task A84 — `Meta.leaf` is declared 27 times and read nowhere

**Task A83 found this and did not fix it.** Numbered 84 by the architect at 83's merge,
2026-09-06. Its measurements are 83's; re-take them.

`Model.is_leaf()` exists, `META_KEYS` accepts `leaf`, and **27 declarations of
`leaf = True` sit across 26 model files** -- `Component`, `Drop`, `Source`,
`Recipe`, `Behaviour`, `Dialogue`, `Colosseum`, `ChapterBonus` and nineteen
more.

**Nothing calls `is_leaf()` but its own two tests.** Measured 2026-09-06 on
`main` at `a038ed7`:

```
grep -rn 'is_leaf\|meta("leaf"' --include=*.py idleonwikibot/ tests/
```

returns four lines: the definition and its body in `models/base.py`, and
`tests/test_model_base.py` asserting that it returns False without the key and
True with it. **The test proves the accessor reads the key, and nothing proves
the key does anything**, which is how it survived 27 declarations.

## How it was found

Task A83 was asked to settle whether `Scaling` should declare it, so that a
changed curve prints as one changelog line instead of three. The answer was
taken by rendering the line both ways:

```
{{patchnote|First|approaches 60, half of it at level 100 (decay)|approaches 80, half of it at level 100 (decay)|1}}
```

**Byte-identical with `leaf` declared and without it.** The sentence comes from
`SAID` in `core/diff/subjects.py`, which task A79 added — the key does nothing.
So 83 did not declare it, and says so in its changes fragment.

## What is actually undecided

The docstring in `models/base.py` says *"never decompose me; render as one value
in diffs and JSON"*, which is two behaviours and neither happens:

- **In diffs**, `SAID` already does it for the three models that have a
  sentence -- `Drop`, `Component`, `Scaling` -- by a different route, and only
  for those three. The other 24 declare `leaf` and are decomposed anyway.
- **In JSON**, nothing is flattened at all, which is almost certainly the right
  behaviour: the exported shape is what idleon.info and the TypeScript models
  read, and `"drop": "1100000x Coins (0.5)"` in place of four fields would lose
  every one of them.

So the question is not "wire it up". It is **which of the two the key was ever
meant to mean**, and whether `SAID` has already replaced the half worth having.
If it has, the key and its 27 declarations go, and `is_leaf()` with them.

## Why it matters

A declaration that does nothing is worse than no declaration: the next worker
asked to make a model render as one line will declare `leaf`, measure nothing,
and believe it worked — which is exactly the step task A83 was one measurement
away from taking.
