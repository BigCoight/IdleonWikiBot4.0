# Task 27 — `save.TowerInfo[9 + s]` should say which slots it means

**Status: ready, queueable.** Its own task rather than another part of 26: that
one is a changelog renderer under a hard acceptance bar, this is analysis over
the rules, and loading both into one worker would put the bar at risk.

## The measurement

On 1.20a, indexed reads of the player's save:

| | Sites | Distinct |
| --- | ---: | ---: |
| Literal index — `save.X[12]` | 1,647 | 322 |
| **Computed index — `save.X[9 + s]`** | **943** | **205** |

**36% of indexed reads name no slot.** Task 15 flagged this and could only report
the count; Task 24's atlas names slots by number, so every computed index is a
slot its work cannot reach.

By shape:

| Shape | Sites | Tractable? |
| --- | ---: | --- |
| `floor(var)` | 155 | **yes** — a loop variable |
| bare `x[i]` | 65 | **yes** — a loop variable |
| `x[9 + s]` | 24 | **yes** — a loop variable with an offset |
| nested save read — `x[save.Y[2]]` | 226 | sometimes |
| other | 473 | unknown until looked at |

The first three are **244 sites** where the index is a loop variable, and a loop
has a bound.

Most computed reads by container: `Holes` 163, `OptionsListAccount` 99,
`OtherPlayers` 89, `PlayerDATABASE` 71, `Ninja` 62.

## What "resolved" means

`save.TowerInfo[9 + s]` inside `for s in range(floor(save.TowerSlots))` reads
slots **9 through 9 + n**. Say so:

```
save.TowerInfo[9 + s]        ->   save.TowerInfo[9..9+n]  (n = save.TowerSlots)
```

And where Task 24's atlas names those slots, the span can carry the names — a
span of four slots that are all known is worth naming; a span of forty is worth a
count and a range.

**A bound that is itself a save read is still progress.** `n = save.TowerSlots`
is more use than `s`, even without a number.

## Do not guess the bound

- A loop whose range is not derivable stays as it is. **Report the count**; that
  is the honest ceiling, the same as Task 24 reported its own.
- Do not assume a variable named `s` is the nearest loop's variable — check the
  scope. Decision 22's failure mode arrives here as a span that is confidently
  the wrong range.
- **Do not widen a span to make it look tidy.** `9..12` and `9..40` are different
  claims about what a rule reads.
- The nested and "other" shapes are 699 of the 943. **Look at a sample before
  deciding anything about them**, and say what you found — the classification
  above came from a regular expression and deserves checking.

## Where it lands

The rules' own rendering, so the improvement shows everywhere the logic is read —
the exported logic, the rule browser, and the changelog. Task 26 is separately
making the changelog show one term per line; a resolved span is one term, so the
two agree rather than fight.

**Do not reformat `_rules.json`'s stored text as part of this** unless the export
shape genuinely changes, in which case it is `format: true` and a bump
(decision 137). Say which you did.

## Verification

- `save.TowerInfo[9 + s]` renders as a span, with its bound named.
- The counts reconcile: computed reads, resolved, unresolved, and unresolved by
  shape.
- A span is never wider than the loop proves.
- A sample of the nested and "other" shapes is examined and reported on, not
  waved at.
- Tests, ruff, mypy clean.

## If you need more

`docs/save-slots.md` for the atlas a resolved span can draw on; Task 15's
follow-up questions for where this was first flagged; `logic/rewrite*.py` for
where the rendering happens.
