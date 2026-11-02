# Task W127 — Task 4 — The coverage loops: port what is missing, name what is unnamed

**Absorbs Task A10** (decision 94). Both are proposal loops with the same shape —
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

## Third counter: the save-slot atlas, and a transcription that stopped early

Task A24 built `overrides/save_indexes.toml` from the game's writes plus names
transcribed from `idleon-efficiency`. It transcribed **135 names into 5
containers**: `OptionsListAccount` (110), `Holes` (16), `Divinity` (5),
`Spelunk` (3), `Rift` (2).

**The reference names indices across 28 save keys.** Measured:

| Left untranscribed | Named indices |
| --- | ---: |
| `achievements` | 13 |
| `Bubba` | 6 |
| `Ninja`, `Summon` | 4 each |
| `DungUpg`, `FarmRank`, `CauldronP2W` | 3 each |
| `prayers`, `Breeding`, `Territory`, `Meals`, `Gaming`, `FarmUpg`, `Sailing`, `stamps` | 2 each |
| `players`, `bribes`, `Dream`, `TotemInfo`, `CookMaster`, `statues`, `Sushi`, `Refinery` | 1 each |

**Roughly 53 names across 23 keys.** `Breeding` is among them, which the
maintainer asked about and was told had nothing.

### Why it stopped at five, so this round does not repeat it

**Not a technical limit.** Measured against the game's own serialiser table,
**22 of the 28 keys map cleanly to an engine attribute**; only `achievements`,
`prayers`, `stamps`, `players`, `bribes` and `statues` do not. So 17 keys that
resolve perfectly were never reached.

The cause was Task A24's brief, which framed that project as *"corroboration,
never a source"* and spent two paragraphs on it before one line saying harvest
the atlas. Task A24's analysis ran over containers with many **writes** --
`OptionsListAccount` alone has 471 written indices -- and the 17 missing keys
have few or none, so they never came up. The worker followed the emphasis it was
given.

**This round sweeps the reference exhaustively**, key by key, and does not stop
at the containers the write inference happens to be looking at. The two routes
are independent, which is the whole reason agreement between them means
anything.

For the six unmapped keys, say what they are before assuming they are missing:
they are lowercase where the mapped ones are not, which suggests a different
serialisation, not an absent one.

Transcribe the rest **by hand**, as Task A24 did and for its stated reason:
reading it rather than parsing it is what caught `OptLacc[230]` being read two
incompatible ways in one of their files. Cite file and line for each, keep
`verdict = "proposed"`, and report the agreement rate with our own write
inference as Task A24 did.

**The engine-name to save-key mapping is already built** — `capture` writes it
from the game's own serialiser, and `Tower` is `TowerInfo`. Use it rather than
guessing which container a save key belongs to.

### What this will not reach

`save.TowerInfo[9..17]`, which prompted this: `TowerInfo` has **one** indexed
write in the whole bundle, at index 66, so the write inference cannot see slots
9-17 — and the reference does not name `Tower` indices either. Those nine slots
are unidentified by every source available, and the developer has no
documentation.

**Say so in the report rather than leaving them silently blank.** A slot no
method can reach is a different fact from a slot nobody has got to yet, and only
one of them is worth anybody's time.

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
