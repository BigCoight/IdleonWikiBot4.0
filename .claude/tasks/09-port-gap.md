# Task 09 — The coverage loops: port what is missing, name what is unnamed

**Absorbs Task 10** (decision 94). Both are proposal loops with the same shape —
run a round, measure, let the maintainer confirm, re-measure — and both touch
`repos/`, `tools/` and `overrides/`, so they could never have run in parallel
anyway. One worker, one read-in, two counters.

**Neither loop finishes.** It stops when the evidence runs out or the maintainer
stops confirming. Report where the counters landed; do not report "done".

## The two counters, measured on 1.20a at 4.7.1

| | Now | Left |
| --- | ---: | ---: |
| Repositories ported from 3.0 | **75 of 160 (47%)** | 85 |
| Asset families identified | **36 of 305** | 269, covering 7,502 assets |
| Assets named | **4,978 of 18,311 (27.2%)** | — |
| Ragged section indices | — | 24 |
| Repository rows with no shipped name | — | 260 |

Re-measure before you start. These move under you, and the percentage can fall
while nothing is lost — 1.20a ships 375 more files than 1.19.

## Porting — the next batch is the NPC group

Decision 58 named the order and it has held through three batches (triage, items,
enemy group). **`ItemRepo` is 14 repositories away**, measured through its whole
38-repository closure, and the NPC group is what stands in the way. Then
`SourceRepo` and the seven others `ItemRepo` still waits on.

Everything about the port source, the aggregators and the item model shape is
settled — decisions 53, 56–58, 69, 72, 78–84 and 111–114. **Do not reopen them.**
`docs/still-to-port.md` is the tracker and it is generated, not hand-kept.

## Naming — a round is twenty, and a short round is correct

A family enters a round only if the bundle **builds its filename by name**
(decision 75). 54 of the 269 qualify today, so rounds run out of evidence before
they run out of families — say so rather than padding to twenty with size
matches. **127 families match some row count exactly and nearly all of it means
nothing** (decision 24).

A generated report proposes; the maintainer confirms into `overrides/`. Nothing
reaches a binding unconfirmed, and this is the half of the task that is
inference — unlike the porting half, which is provable.

**Deliberately deferred, not forgotten:** the three suspected off-by-ones
(`Spelunky[34]`, `Spelunky[37]`, `HolesInfo[52]`) keep their bindings and their
`evidence = "rule"`. The maintainer: *"leave them for now."* Do not re-derive
them as a fresh finding.

**Closed, do not reopen:** the 2,093 save-state slots are a dead end (decision
76); `scenes.mbs` and the definition-table names are done.

## Order

Porting first in a session. It is provable work that either compiles or does not,
so a session that runs short still lands something; the naming round is
open-ended and ends when evidence does.

## Verification

- The tracker regenerates and its count matches what you actually ported.
- Every new repository round-trips through the real pipeline, with row and
  problem counts reported.
- A naming round shows evidence per proposal; none rests on a bare size match.
- Both counters are re-measured and stated at the end, before and after.
- Tests, ruff, mypy clean.

## Do not

- Report either loop as finished.
- Write a binding from a report.
- Pad a round to twenty.
- Reopen a settled decision because the code looks like it wants to.

## If you need more

`context/decisions/port.md` for the porting order and the settled model
questions; `context/decisions/identification.md` for the naming rules;
`docs/still-to-port.md` and `docs/asset-families.md` for the live counts.
