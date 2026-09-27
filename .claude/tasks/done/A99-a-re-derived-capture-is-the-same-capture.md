# Task A99 — A re-derived capture is the same capture

**Absorbs Task A96 and Task A97** (decision 94). Both briefs stay at
`.claude/tasks/done/` and their measurements are carried here; **read them
both.**

Task A88 made every surface re-derive on demand, and every one of those surfaces
now rests on a promise nobody has checked: **that re-deriving a bundle twice
gives the same answer.** It does not, in two independent ways, and one test
covers both.

**Everything below was measured 2026-09-06. Re-take it.**

## Fault one — the text is not deterministic

Re-deriving 1.20d three times, identical code over the identical archived
bundle:

| run | `rules.json` | bytes |
| --- | --- | ---: |
| first | `37a9ca3d67e0d1f6` | 887,995 |
| second | `37a9ca3d67e0d1f6` | 887,995 |
| third | **`921f8584781e85df`** | 887,995 |

Same byte count. **One rule of 1,497 differs** — `DungAction.SwitchActivated` —
and two hoisted temporaries of equal length swap which value they take:

```
run A   ..._value  = ... == 25          run B   ..._value  = ... == 14
        ..._value2 = ... == 14                  ..._value2 = ... == 25
```

`921f8584…` is also what the main checkout's cache has held for weeks, written
by different code. **The same code produces both outputs.**

The suspect is located: `core/logic/simplify_hoists.py`, `_repeated_reads` ends
`sorted(found, key=len, reverse=True)` — **not a total order.** Two units of the
same length keep arrival order, and these two are the same length.

### Measured a second time, independently, on 1.21

Task A102 hit the same rule while measuring its own `renderer` flag, on a
different build and a different command (`logic --version 1.21 --all`), and
wrote it up at `.claude/tasks/done/a-rule-that-is-not-the-same-twice.md`. It is
**`DungAction` again** — one rule of 1,499 — and it reaches `_rules.json`, which
`archive capture` files verbatim and the logic diff compares. **A rule that
differs from itself reports as the game changing it.**

That second measurement also names the fix in the same terms this brief does,
and rules out two wrong ones:

> *"Seeding is not the fix here and neither is `PYTHONHASHSEED`, which reaches
> every other caller: **the tie wants a rule.** Ordering the candidates — by
> length then by text, say — makes the choice a pure function of the rule, and
> the pick stops depending on which of two equal names the set happened to
> yield first."*

Two independent measurements agreeing on the rule and on the remedy is as much
evidence as this is going to get before the fix.

## Fault two — an entry can be written by two runs at once

`core/app/runner.py` holds one run at a time and **that lock is the app's
alone**. A `changelog` typed in a terminal neither takes it nor is seen by it.
Observed: a terminal `--rebuild` removed the entry, the app found none, started
its own, and **both processes extracted, exported and deciphered into the same
directory.**

Nothing detects the result. `_complete` sees four artefacts, `_stale` sees a
stamp with the right counters, and a mixed entry is served as though one run
made it. A torn read is possible too.

**Task A88 made this the ordinary case** — run it in a terminal, watch the app —
rather than something only two terminals could do.

## Why the test matters more than either fix

Task A48 made the **GIFs** deterministic — 590 files, traced to one unseeded
`randrange` — and that was treated as a GIF problem. **It was a pipeline
problem.** The same class of defect then appeared in rule rendering, and nothing
was watching, because no part of this project states:

> derivation is a pure function of (bundle, pak, code version)

There is no test for it, so 48's lesson held in one file and was lost
everywhere else. **The two faults below are what that missing invariant let
through; they are not the point.** A worker who fixes both and leaves no
standing check has done the visible half and left the next instance to be found
the same way — by a reader noticing a number that looked wrong.

It also hides well, which is why a person checking will not catch the next one.
One derivation is about **144 seconds**, so verification gets sampled rather
than measured: runs one and two agreed here and run three did not. A
one-in-three defect is invisible behind a two-run check, and a mixed cache entry
passes `_complete` and `_stale` because it has four artefacts and the right
counters.

## Why they are one task

They are the same guarantee from two directions, and **one test proves or
disproves both**: re-derive one bundle twice and compare the bytes — serially,
then with a second run racing it. A worker fixing the sort would be chasing
ghosts if the race were still live underneath; a worker fixing the race would
call it done on output that still differs run to run.

They are also both invisible in exactly the same way. The archive stores
deciphered logic as **text**, and a changelog counts differences in that text.
Either fault reports a rule as changed when the game did not change it — **the
distortion re-derivation exists to remove, arriving from inside re-derivation.**

## What the two briefs already propose

Neither is a blank page; both were left with a first step.

- **Fault one:** make the sort a total order (`key=(len(one), one)`) and
  re-derive 1.20d twice. If they then agree, the ordering was the only
  non-determinism reaching the text. **This is a renderer change** and needs a
  `renderer:` bump, which puts every archived capture behind and makes the next
  comparison re-derive both sides once.
- **Fault two:** build into `<hash>.building-<pid>` and rename into place when
  whole. A rename within one filesystem is cheap even at 124 MB, no reader sees
  a half-written entry, and a run that dies leaves something obviously not an
  entry rather than a plausible one. `_remove_entry` already exists to clear
  what the rename replaces. **An exclusive lock is the other option and is
  worse**: the second run would have to wait five minutes or refuse, and
  refusing is what the page is trying not to do.

## Acceptance

- **A standing test that derivation is a pure function of its inputs**, marked
  `slow` so the fast run skips it, as `archive` and `slow` are already used for
  exactly this. **This is the deliverable.** Two derivations of one bundle,
  byte-compared, run by the suite rather than by a person once — see below.
- **One bundle re-derived twice is byte-identical**, run serially — and not
  three times to be lucky; say how many runs you did.
- **The same, with a second run racing it.** This is the test the merge exists
  for.
- **`DungAction.SwitchActivated` comes out the same every time**, shown.
- **Whether the sort was the only non-determinism reaching the text**, answered
  from measurement rather than assumed. If it was not, say what else is.
- **A partly-written entry is never served.** Show a killed run leaving
  something no reader mistakes for an entry.
- **`renderer:` measured and declared** if the rendered text moves — it almost
  certainly does, and that is expected, not a problem to avoid.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`.claude/tasks/done/A96-one-rule-in-1497-is-not-reproducible.md` has the three
hashes, the differing rule and the reasoning about which structures in
`simplify_hoists` could and could not be the source.
`.claude/tasks/done/A97-two-runs-can-build-one-cache-entry-at-once.md` has the
observation and why a lock is the worse fix. `core/store/rederive.py` holds
`_run_pipeline`, `_complete`, `_stale` and `_remove_entry`.
