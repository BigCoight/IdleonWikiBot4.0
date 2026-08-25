# Task 17 — The logic diff under-reports a new function's rules

**Status: ABSORBED INTO TASK 11, 2026-08-26 (decision 94).** Not cancelled --
the work is real and still has to happen. What changed is that it stopped needing
its own spawn.

An S task behind a full logic read-in is mostly overhead. The work is unchanged
and it runs second in Task 11, before the open-ended naming loop, so a session
that runs short still lands it.

The rest of this brief is the specification, and Task 11 executes it verbatim.


**Status: ready. Small.** Found on 2026-08-26 while checking the four diffs
against the first real patch since they were built.

## What happens

Build `1251d9b28be3` → `25daf0ee63c5` added **73 rules**. The report said:

```
NEW functions (1)
    RoyalG

NEW rules (10)
```

A reader takes that as "this patch added 10 rules". It added 73.

## It is not a bug, and that is why it needs fixing carefully

Measured: 63 of the 73 belong to `RoyalG`, which is itself new; the other 10
appeared in functions that already existed.

So the diff is doing something deliberate and right — listing 63 rules when the
whole function is new would bury the 10 that appeared in code that was already
there. **Do not change that grouping.** The defect is only that the report never
says how large the new function is, so the two numbers cannot be reconciled and
the smaller one reads as the total.

## The fix

Give a new function its rule count, so the arithmetic closes:

```
NEW functions (1)
    RoyalG  (63 rules)

NEW rules (10)  -- in functions that already existed
```

Both halves matter. The count makes 63 + 10 = 73 visible; the qualifier on
`NEW rules` stops the smaller number being read as everything.

Do the same for `REMOVED functions` if it carries the same shape — a removed
function's rules are presumably folded the same way, and the same undercount
would apply in reverse. Check rather than assume.

## Where

`diff/logic.py`'s renderer. `diff/__init__.py`'s `Comparison` protocol asks only
for `render()`, so nothing else is affected.

## Verification

- A test with a new function carrying several rules, asserting the count appears
  and that its rules are not also listed individually under `NEW rules`.
- A test that the numbers reconcile: new-function rules plus `NEW rules` equals
  the total added.
- The real corpus reproduces 63 and 10 against the archived 1.19 rules and the
  current build.

## Acceptance

- The report's numbers add up without the reader doing arithmetic the report
  could have done.
- Grouping is unchanged — a new function's rules are still not listed one by one.
- Tests, ruff, mypy clean.
