# Task A47 — Three loops that are not blocked

**Absorbs the unblocked halves of Task 4** (decision 94). 09's porting half is
genuinely stuck: 24 of its 29 outstanding repositories read a ragged index nobody
has named, and **the logic cannot name them** — `_rules.json` reads 16
`HolesInfo` indices, every one already in the override, and none of the unnamed
ones appears at all. Those are developer questions, not work.

**The other three loops are not waiting on anybody.** This is them.

**None of them finishes.** They stop when the evidence runs out or the maintainer
stops confirming. Report where the counters land; do not report "done".

---

## The three, and one of them is not the loop you think

| Loop | Counter today |
| --- | --- |
| asset families | **36 of 305 identified** |
| save-slot atlas | **145 names across 5 of 28 keys** |
| **tables the game ships that nothing reads** | **149 of 310** |

**Re-measure all three on 1.20c before starting.** Every report is stale:
`unread-sections.md` says 1.20a, `save-slots.md` was generated from bundle
`f189f5ea7665` (1.20b), and the board's family count disagrees with its own row
(304 against 305).

### "Any more repos we have missed" is a different question from the port

The port tracker measures against **3.0**, and that denominator is nearly
exhausted — 130 of 159, with the remainder blocked. `unread-sections.md` measures
against **the game**:

> *"161 of 310 tables are read by a repository. 149 are not. **140 of those were
> never within 3.0's reach either** — its reader could name 131 tables, so
> finishing the port finishes 3.0's coverage, not the game's."*

**So the repositories still to gain are not in 3.0 at all.** Two earlier rounds
already took this route and it paid: eleven tables nothing had read, then eleven
more, moving the game's own coverage 133 → 150 → 161. **The route is proven and
the list is ranked.**

**Plenty of the 149 is interface scaffolding no wiki would show**, and the report
says so itself. The judgement is which are worth having, and it is a person's.

---

## What each loop may and may not conclude

**Decision 22 and 24 govern all three**, and they are the whole difficulty:

- **A size coincidence is not evidence.** 127 asset families match some table's
  row count exactly and nearly all of it means nothing. `unread-sections.md`
  prints width matches and says in its own header that a width match **is a hint
  and nothing more**.
- **A minified or invented name is worse than an admitted gap**, because it looks
  like an answer.

### Families

A family enters a round only if the bundle **builds its filename by name**
(decision 75). Rounds run out of evidence before they run out of families — **say
so rather than padding to twenty with size matches.**

A family every file of which another route already names is not proposed
(decision 122); those are excluded and counted **apart from** the ones confirmed
by hand, because the two are settled by different things.

### Save slots

**A value refutes on its own; it supports only beside something the code already
said** — four real saves refute 148 proposals and **name none**.

The transcription from `idleon-efficiency` stopped at **5 of 28 keys** and the
reason is recorded: Task A24's brief framed that project as *"corroboration, never
a source"*, so the worker followed the emphasis and swept only the containers the
write inference was already looking at. **22 of the 28 keys map cleanly to an
engine attribute**, so roughly 53 names across 23 keys were reachable and were
never reached.

**Sweep the reference exhaustively, key by key.** Transcribe **by hand**, as Task
24 did and for its stated reason: reading rather than parsing is what caught
`OptLacc[230]` being read two incompatible ways in one file. Cite file and line,
keep `verdict = "proposed"`, and report the agreement rate with our own write
inference.

**What no method reaches:** `save.TowerInfo[9..17]` — `TowerInfo` has one indexed
write in the whole bundle, and the reference names no `Tower` indices either.
**Say so rather than leaving them silently blank.** A slot no method can reach is
a different fact from one nobody has got to.

### Unread tables

**Port what is worth having, and say what you left.** The two previous rounds
took eleven each; there is no target number. A table of four unnamed numeric
columns is a developer question, not a repository.

Every new repository **round-trips through the real pipeline** and reports its row
and problem counts. A column it cannot prove keeps a neutral name and reaches
`questions-for-the-developer.md`.

---

## The document the developer would read is three builds stale

`reports/questions-for-the-developer.md` opens *"All measurements are from build
`1.19`"*, and every count in it is 1.19's. The archive is at **1.20c**.

**Regenerate it as part of this task.** It is the artefact 09 is blocked on, and
sending a stale one is how a question comes back answered about the wrong build.

## Do not

- Report any loop as finished.
- Write a binding from a report. A generated report proposes; the maintainer
  confirms into `overrides/`.
- Pad a round to twenty.
- Name a slot from a save value alone.
- Reopen a settled decision because the code looks like it wants to — the port
  order, the model shapes and the naming rules are settled in
  `decisions/port.md` and `decisions/identification.md`.
- **Deliberately deferred, not forgotten:** the three suspected off-by-ones
  (`Spelunky[34]`, `Spelunky[37]`, `HolesInfo[52]`) keep their bindings and their
  `evidence = "rule"`. Do not re-derive them as a fresh finding.

## Verification

- All three counters re-measured on 1.20c, stated before and after.
- Every new repository round-trips through the real pipeline, with row and problem
  counts.
- A naming round shows evidence per proposal; none rests on a bare size match.
- The save sweep reports the agreement rate between the two routes, and names what
  neither reaches.
- `questions-for-the-developer.md` regenerated against 1.20c.
- Tests, `ruff`, `mypy --strict` clean.

## If you need more

`context/decisions/identification.md` for the naming rules, what the save
transcription is and why it stopped, and what a family must show before it is
proposed; `context/decisions/port.md` for the model shapes and the settled
questions; `context/state/port.md` for the game-versus-3.0 distinction and the two
rounds that already took this route; `reports/unread-sections.md`,
`asset-families.md` and `save-slots.md` for the live lists.
