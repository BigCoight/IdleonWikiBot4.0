# Task A85 — the names this project gave itself, and the stamp's nine

**Task A83 found this and did not fix it.** Numbered 85 by the architect at 83's merge,
2026-09-06. Its measurements are 83's; re-take them.

Task A83's rule was *a name comes from the game or the wiki, never from what
sounds right*. Applying it turned up fields already carrying names that came
from **neither**, and nothing distinguishes them from names that did.

## The stamp is the clearest case

`StampData` unpacks thirteen comma-separated values from a stamp's first
description line. After 83 the first three are a `Scaling` — `{{stampdata}}`
publishes them as `ftype=`, `x1=`, `x2=`, which is the wiki keeping them
together and naming neither, exactly as `{{Bubble}}` does. **The other nine are
the question.**

The wiki publishes them as `i4`, `i6`, `i7`, `i8`, `i9`, `i10`, `i11`, `i12` —
the game's own column numbers — and `core/wiki/item.py` says why in its own
words:

> *"Written for the wiki's calculator rather than for a reader … nobody has
> worked out what four of them mean, so they keep the names the columns have
> rather than being given invented ones."*

But the model names five of them anyway:

| model field | wiki writes it as | where the name came from |
| --- | --- | --- |
| `upgrade_interval` | `i4` | this project |
| `start_value` | `i6` | this project |
| `material_cost_exponent` | `i7` | this project |
| `starting_cost` | `i8` | this project |
| `coin_cost_exponent` | `i9` | this project |
| `i10` | `i10` | unnamed, honestly |
| `upgrade_text` | `i11` | this project, and plainly right |
| `i12` | `i12` | unnamed, honestly |

**Six names, and no record of what any of them rests on.** One is not in doubt
— `i11` holds text and `upgrade_text` says so. The other five are claims about
what a number *does*, made in the same file that says nobody has worked out what
four of these mean. A reader cannot tell which are evidence and which are
somebody's good guess, and that is the whole of the problem.

83 left them alone: renaming was not its task, and it had no evidence either
way. It did decline to call `starting_cost` + the two exponents a second curve,
because there is no second function name among the nine and inventing one is the
thing that task existed to prevent.

## What the work is

1. **For each of the five, find the evidence or drop the name.** The routes are
   the ones this project already uses: the game's own code reading the column,
   the wiki's calculator template doing arithmetic on it, or a value that can
   only mean one thing across all 128 stamps that carry this block. A name that survives none of them
   goes back to `i7`, which is honest and is what the wiki writes anyway.
2. **Then ask the same question everywhere else.** `grep` for fields whose names
   are confident and whose columns are unnamed on the wiki. `PostOfficeUpgrade`
   is named in the same breath as `StampData` by
   `core/tools/reports/unnamed_columns.py` and has the same shape of doubt.
3. **Record the answer beside the field**, so the next reader can tell a
   measured name from an inherited one — which is the whole of what is missing.

## Why it matters

Task A79 renamed a card's `x1`/`x2` to `tier_requirement` and `bonus` on the
strength of `{{InfoCard}}` publishing them as `reqtier=` and `bonus=`. That is
the standard. Five stamp fields carry names of the same confidence with none of
the same backing, and they read identically.
