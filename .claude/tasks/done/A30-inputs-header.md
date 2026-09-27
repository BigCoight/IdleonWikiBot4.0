# Task A30 — The `inputs:` header lists what the rule reads

**Raised from a question, not dispatched as a task.** The maintainer, reading
`Breeding.ShinyBonusS`, asked why `t` appears both as a declared input and as a
loop variable. Written up afterwards so the change has a record; the work is in
`main` and the reasoning is in `.claude/context/decisions/logic.md`.

## What was wrong

`t` is both because the game is. The bundle writes

```js
for(t = e++, DNSM.PetszzBrDNq = t, s = 0, t = CustomLists.PetStats[…].length; s < t;)
```

— the compiler reusing the enclosing function's own parameter slot as scratch.
The rendering was faithful. The **header** was not: it advertised `t` as an
argument the rule takes, and `s` too, which never appears anywhere in the rule.

Decision 59 added that header to explain the free variables in a body, since the
rewriter strips the dispatch wrapper. A name that never appears in the body
explains nothing.

## Measured on 1.20a, 1,947 declared inputs across 975 rules

| | |
| --- | ---: |
| never appear in their rule at all | **1,303 (67%)** |
| read and never written — a genuine input | 561 |
| written before ever being read — the slot recycled | 50 |
| read as the input, then reused | 33 |

Of the reuse, **41 letters are visibly written** on the page and **15 are
visibly both**; the peephole folds the other 27 away, so they never reach a
reader.

## What it does now

| rule | header |
| --- | --- |
| `AtomCollider.AtomBonuses` | `inputs: t` — `i` never appears |
| `Breeding.ShinyBonusS` | `inputs: i` — `t` is scratch, `s` unused |
| `DungeonCalc.RNGdropID` | `inputs: t (read, then reused as a counter)` |
| `Summoning.GrimoireUpgTotal` | no line at all |

594 names listed, from 1,947. 493 rules of 975 print no line.

## What it carried with it

Two things found while doing it, both fixed here:

- **A defect this worker released in 4.28.8.** Task A29 part B wrote its span
  note with four spaces before the `#`, which breaks decision 163's asserted
  property that joining a wrapped line's pieces with one space rebuilds it word
  for word. The guarding test reads a gitignored generated artefact, which was
  stale, so the suite passed against the previous output. One space restores it.
- **The suite's shared decipherer was pinned to `"1.19"`**, annotating today's
  bundle against the previous build's tables — the mismatch `cli/logic.py`
  refuses at the command line. It surfaced as 17 tests skipping with *"game
  bundle not available"* while the bundle loaded fine. All 17 pass against the
  archive's newest capture and none asserts a 1.19 value.

## Done means

- The header lists only what the rule reads; a rule reading none prints no line.
- A reused input is listed and flagged; a recycled slot is dropped silently.
- `_rules.json`'s shape is untouched — the flag is presentation-layer.
- 1,698 tests pass with none skipped.
